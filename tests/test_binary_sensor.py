"""Unit tests for custom_components.duux.binary_sensor."""

from unittest.mock import MagicMock

from custom_components.duux import DuuxDataUpdateCoordinator, const
from custom_components.duux.binary_sensor import (
    DuuxConnectivitySensor,
    DuuxErrorSensor,
    async_setup_entry,
)
from custom_components.duux.duux_api import DuuxAPI

# ---------------------------------------------------------------------------
# DuuxErrorSensor (binary "problem" sensor)
# ---------------------------------------------------------------------------


def test_error_binary_sensor_off_when_ok(device_by_stid, make_coordinator, mock_api):
    device = device_by_stid(61)
    coordinator = make_coordinator(device["latestData"]["fullData"])  # err == 0 (OK)
    entity = DuuxErrorSensor(coordinator, mock_api, device)

    assert entity.is_on is False
    assert entity.extra_state_attributes == {"error_code": 0}


def test_error_binary_sensor_on_when_error_present(make_coordinator, mock_api):
    device = {"id": 1, "deviceId": "AA:BB", "displayName": "Heater"}
    coordinator = make_coordinator({"err": 4})  # Ice_Detected
    entity = DuuxErrorSensor(coordinator, mock_api, device)

    assert entity.is_on is True


def test_error_binary_sensor_off_when_err_missing(make_coordinator, mock_api):
    device = {"id": 1, "deviceId": "AA:BB", "displayName": "Heater"}
    coordinator = make_coordinator({})
    entity = DuuxErrorSensor(coordinator, mock_api, device)

    assert entity.is_on is False


def test_error_binary_sensor_off_when_err_is_null(make_coordinator, mock_api):
    """JSON null on the err key means no error — sensor must be off."""
    device = {"id": 1, "deviceId": "AA:BB", "displayName": "Heater"}
    coordinator = make_coordinator({"err": None})
    entity = DuuxErrorSensor(coordinator, mock_api, device)

    assert entity.is_on is False


# ---------------------------------------------------------------------------
# DuuxConnectivitySensor -- reads the envelope fields merged into coordinator.data
# ---------------------------------------------------------------------------

DEVICE = {"id": 1, "deviceId": "AA:BB", "displayName": "Heater", "online": True}


def test_connectivity_sensor_reflects_online_flag(make_coordinator, mock_api):
    coordinator = make_coordinator(
        {
            "online": True,
            "connectionType": "mqtt",
            "connectionUpdateDate": "2026-01-01T00:00:00Z",
        }
    )
    entity = DuuxConnectivitySensor(coordinator, mock_api, DEVICE)

    assert entity.is_on is True
    assert entity.extra_state_attributes == {
        "last_seen": "2026-01-01T00:00:00Z",
        "connection_type": "mqtt",
    }


def test_connectivity_sensor_updates_after_poll(make_coordinator, mock_api):
    """The device going offline after setup must show up on the next poll."""
    coordinator = make_coordinator({"online": True, "connectionType": "mqtt"})
    entity = DuuxConnectivitySensor(coordinator, mock_api, DEVICE)
    entity.async_write_ha_state = lambda: None

    coordinator.data = {
        "online": False,
        "connectionType": "tcp",
        "connectionUpdateDate": "2026-01-02T00:00:00Z",
    }
    entity._handle_coordinator_update()

    assert entity.is_on is False
    assert entity.extra_state_attributes == {
        "last_seen": "2026-01-02T00:00:00Z",
        "connection_type": "tcp",
    }


async def test_connectivity_sensor_changes_between_two_polls(fake_hass):
    """Two real polls: only the API response changes, and the sensor follows."""

    def response(online, connection_type, updated):
        envelope = {
            **DEVICE,
            "online": online,
            "connectionType": connection_type,
            "connectionUpdateDate": updated,
            "latestData": {"fullData": {"power": 1}},
        }
        return MagicMock(json=MagicMock(return_value={"data": [envelope]}))

    api = DuuxAPI("x@example.com", "y")
    api.session = MagicMock()
    api.session.get.side_effect = [
        response(True, "mqtt", "2026-01-01T00:00:00Z"),
        response(False, "tcp", "2026-01-02T00:00:00Z"),
    ]
    coordinator = DuuxDataUpdateCoordinator(
        fake_hass,
        api=api,
        device_id=DEVICE["deviceId"],
        device_name=DEVICE["displayName"],
        config_entry=MagicMock(),
    )

    coordinator.data = await coordinator._async_update_data()
    entity = DuuxConnectivitySensor(coordinator, api, DEVICE)
    entity.async_write_ha_state = MagicMock()

    assert entity.is_on is True
    assert entity.extra_state_attributes == {
        "last_seen": "2026-01-01T00:00:00Z",
        "connection_type": "mqtt",
    }

    coordinator.data = await coordinator._async_update_data()
    entity._handle_coordinator_update()

    assert entity.is_on is False
    assert entity.extra_state_attributes == {
        "last_seen": "2026-01-02T00:00:00Z",
        "connection_type": "tcp",
    }
    entity.async_write_ha_state.assert_called_once()


def test_connectivity_sensor_off_when_online_key_missing(make_coordinator, mock_api):
    entity = DuuxConnectivitySensor(make_coordinator({}), mock_api, DEVICE)

    assert entity.is_on is False


# ---------------------------------------------------------------------------
# Platform dispatch -- every device gets exactly these two binary sensors
# ---------------------------------------------------------------------------


async def test_async_setup_entry_adds_error_and_connectivity_for_every_device(
    fake_hass, devices_fixture, make_coordinator
):
    coordinators = {
        d["deviceId"]: make_coordinator(d["latestData"]["fullData"])
        for d in devices_fixture
    }
    entry = type("Entry", (), {"entry_id": "entry_1"})()
    fake_hass.data[const.DOMAIN] = {
        "entry_1": {
            "api": object(),
            "coordinators": coordinators,
            "devices": devices_fixture,
        }
    }

    added = []
    await async_setup_entry(fake_hass, entry, added.append)
    entities = added[0]

    assert len(entities) == len(devices_fixture) * 2

    by_device = {}
    for entity in entities:
        by_device.setdefault(entity._device_mac, []).append(type(entity).__name__)

    for device in devices_fixture:
        assert sorted(by_device[device["deviceId"]]) == sorted(
            ["DuuxErrorSensor", "DuuxConnectivitySensor"]
        )
