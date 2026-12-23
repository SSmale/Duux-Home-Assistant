"""Unit tests for custom_components.duux.diagnostics."""

from unittest.mock import MagicMock

import pytest
from homeassistant.helpers.update_coordinator import UpdateFailed

from custom_components.duux import const, diagnostics


async def test_diagnostics_redacts_sensitive_fields(fake_hass, devices_fixture):
    entry = MagicMock()
    entry.entry_id = "entry_1"
    entry.options = {}
    api = MagicMock()
    api.get_devices.return_value = devices_fixture
    fake_hass.data[const.DOMAIN] = {"entry_1": {"api": api, "devices": devices_fixture}}

    result = await diagnostics.async_get_config_entry_diagnostics(fake_hass, entry)

    assert len(result["devices"]) == len(devices_fixture)
    for device in result["devices"]:
        assert device["deviceId"] == "**REDACTED**"
    # No custom mapping saved: every device reports as default.
    assert all(not m["is_custom"] for m in result["mode_mappings"].values())
    # No device id (the MAC) may appear anywhere in the output.
    text = repr(result)
    for device in devices_fixture:
        assert device["deviceId"] not in text


async def test_diagnostics_reports_custom_mapping(fake_hass, devices_fixture):
    device_id = devices_fixture[0]["deviceId"]
    entry = MagicMock()
    entry.entry_id = "entry_1"
    entry.options = {const.CONF_MODE_MAPPING: {device_id: {"1": "boost"}}}
    api = MagicMock()
    api.get_devices.return_value = devices_fixture
    fake_hass.data[const.DOMAIN] = {"entry_1": {"api": api, "devices": devices_fixture}}

    result = await diagnostics.async_get_config_entry_diagnostics(fake_hass, entry)

    assert result["mode_mappings"]["device_1"] == {
        "is_custom": True,
        "mapping": {"1": "boost"},
    }


async def test_diagnostics_wraps_api_errors(fake_hass):
    entry = MagicMock()
    entry.entry_id = "entry_1"
    entry.options = {}
    api = MagicMock()
    api.get_devices.side_effect = RuntimeError("boom")
    fake_hass.data[const.DOMAIN] = {"entry_1": {"api": api, "devices": []}}

    with pytest.raises(UpdateFailed):
        await diagnostics.async_get_config_entry_diagnostics(fake_hass, entry)
