"""End-to-end tests: the real DuuxAPI, coordinator and entities against mock-server/.

Needs the Go toolchain; skipped without it. The mock server is built once and
started on a free port for each test, so a test can stop it to simulate an outage.
"""

import os
import shutil
import socket
import subprocess
import time
from unittest.mock import MagicMock, patch

import pytest
import requests
from homeassistant.helpers.update_coordinator import UpdateFailed

from custom_components.duux import DuuxDataUpdateCoordinator, const
from custom_components.duux.binary_sensor import DuuxConnectivitySensor
from custom_components.duux.duux_api import DuuxAPI
from custom_components.duux.fan import DuuxWhisperFlexFan

MOCK_DIR = os.path.abspath(
    os.path.join(os.path.dirname(const.__file__), "..", "..", "mock-server")
)
WHISPER_FLEX_STID = 36

pytestmark = pytest.mark.skipif(shutil.which("go") is None, reason="Go not installed")


@pytest.fixture(scope="module")
def mock_binary(tmp_path_factory):
    out = tmp_path_factory.mktemp("mock") / "mock-server"
    subprocess.run(["go", "build", "-o", str(out), "."], cwd=MOCK_DIR, check=True)
    return str(out)


class MockServer:
    def __init__(self, binary):
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            self.port = s.getsockname()[1]
        self.binary = binary
        self.url = f"http://127.0.0.1:{self.port}"
        self.proc = None

    def start(self):
        env = {**os.environ, "PORT": str(self.port)}
        self.proc = subprocess.Popen(
            [self.binary],
            cwd=MOCK_DIR,
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        for _ in range(100):
            try:
                requests.get(f"{self.url}/smarthome/sensors", timeout=0.2)
            except requests.RequestException:
                time.sleep(0.05)
            else:
                return
        raise RuntimeError("mock server did not start")

    def stop(self):
        if self.proc:
            self.proc.terminate()
            self.proc.wait()
            self.proc = None

    def set_connection(self, mac, **fields):
        r = requests.post(f"{self.url}/mock/{mac}/connection", json=fields, timeout=2)
        r.raise_for_status()

    def devices(self):
        return requests.get(f"{self.url}/smarthome/sensors", timeout=2).json()["data"]


@pytest.fixture
def server(mock_binary):
    srv = MockServer(mock_binary)
    srv.start()
    with patch("custom_components.duux.duux_api.API_BASE_URL", srv.url):
        yield srv
    srv.stop()


@pytest.fixture
def api(server):
    api = DuuxAPI("x@example.com", "y")
    assert api.login()
    return api


def find(server, stid):
    return next(d for d in server.devices() if d["sensorTypeId"] == stid)


def coordinator_for(hass, api, device):
    return DuuxDataUpdateCoordinator(
        hass,
        api=api,
        device_id=device["deviceId"],
        device_name=device["displayName"],
        config_entry=MagicMock(),
    )


# --- PR #172: fan presets send "tune set mode", not "tune set heating" --------


async def test_fan_preset_sets_mode_not_heating(server, api, fake_hass):
    device = find(server, WHISPER_FLEX_STID)
    coordinator = coordinator_for(fake_hass, api, device)
    coordinator.data = await coordinator._async_update_data()
    entity = DuuxWhisperFlexFan(coordinator, api, device)
    entity.hass = fake_hass
    entity.async_write_ha_state = MagicMock()
    before = find(server, WHISPER_FLEX_STID)["latestData"]["fullData"]

    await entity.async_set_preset_mode("night")

    after = find(server, WHISPER_FLEX_STID)["latestData"]["fullData"]
    assert after["mode"] == 2
    assert after.get("heatin") == before.get("heatin")  # heater key untouched
    assert entity.preset_mode == "night"
    # And a fresh poll agrees with the optimistic state.
    assert (await coordinator._async_update_data())["mode"] == 2


# --- PR #173: Connected sensor follows each poll ------------------------------


async def test_connected_sensor_follows_polls(server, api, fake_hass):
    device = find(server, WHISPER_FLEX_STID)
    coordinator = coordinator_for(fake_hass, api, device)
    coordinator.data = await coordinator._async_update_data()
    entity = DuuxConnectivitySensor(coordinator, api, device)
    entity.async_write_ha_state = MagicMock()

    assert entity.is_on is True
    assert entity.extra_state_attributes["connection_type"] == device["connectionType"]

    server.set_connection(
        device["deviceId"],
        online=False,
        connectionType="tcp",
        connectionUpdateDate="2030-01-02T03:04:05Z",
    )
    coordinator.data = await coordinator._async_update_data()
    entity._handle_coordinator_update()

    assert entity.is_on is False
    assert entity.extra_state_attributes == {
        "last_seen": "2030-01-02T03:04:05Z",
        "connection_type": "tcp",
    }
    entity.async_write_ha_state.assert_called_once()


# --- PR #174: outage -> unavailable, recovery, unreachable at setup ----------


async def test_outage_makes_update_fail_and_recovers(server, api, fake_hass):
    device = find(server, WHISPER_FLEX_STID)
    coordinator = coordinator_for(fake_hass, api, device)
    coordinator.data = await coordinator._async_update_data()

    server.stop()
    with pytest.raises(UpdateFailed):
        await coordinator._async_update_data()

    server.start()  # same port: Duux is back
    data = await coordinator._async_update_data()
    assert data["online"] is True


async def test_outage_marks_fan_unavailable(server, api, fake_hass):
    device = find(server, WHISPER_FLEX_STID)
    coordinator = coordinator_for(fake_hass, api, device)
    coordinator.data = await coordinator._async_update_data()
    entity = DuuxWhisperFlexFan(coordinator, api, device)
    assert entity.available is True

    server.stop()
    await coordinator.async_refresh()

    assert coordinator.last_update_success is False
    assert entity.available is False


def test_get_devices_raises_when_unreachable(server, api):
    server.stop()
    with pytest.raises(requests.RequestException):
        api.get_devices()


def test_command_fails_cleanly_during_outage(server, api):
    mac = find(server, WHISPER_FLEX_STID)["deviceId"]
    server.stop()
    assert api.set_fan_mode(mac, 1) is False
