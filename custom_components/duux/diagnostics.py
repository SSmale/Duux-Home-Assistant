"""Support for Duux diagnostics."""

from typing import Any

from homeassistant.components.diagnostics.util import async_redact_data
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import UpdateFailed

from .const import CONF_MODE_MAPPING, DOMAIN, default_mode_mapping

TO_REDACT = ["deviceId", "sensor"]


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: ConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for all Duux devices."""
    api = hass.data[DOMAIN][entry.entry_id]["api"]
    devices = hass.data[DOMAIN][entry.entry_id].get("devices", [])

    try:
        raw_data = await hass.async_add_executor_job(api.get_devices)
    except Exception as err:
        raise UpdateFailed(f"Error communicating with API: {err}") from err

    saved_mappings = entry.options.get(CONF_MODE_MAPPING, {})
    mode_mapping_info = {}
    # Key by position, never by deviceId (the MAC), so nothing identifying leaks.
    for index, device in enumerate(devices, start=1):
        device_id = device.get("deviceId")
        if device_id is None:
            continue
        custom = device_id in saved_mappings
        mode_mapping_info[f"device_{index}"] = {
            "is_custom": custom,
            "mapping": saved_mappings[device_id]
            if custom
            else default_mode_mapping(device.get("sensorTypeId")),
        }

    return {
        "devices": async_redact_data(raw_data, TO_REDACT),
        "mode_mappings": mode_mapping_info,
    }
