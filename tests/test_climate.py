"""Unit tests for custom_components.duux.climate."""

import pytest
from homeassistant.components.climate.const import (
    PRESET_BOOST,
    SWING_OFF,
    SWING_ON,
    HVACMode,
)
from homeassistant.const import UnitOfTemperature

from custom_components.duux import const
from custom_components.duux.climate import (
    DuuxClimateAutoDiscovery,
    DuuxEdgeClimate,
    DuuxEdgeTwoClimate,
    DuuxNorthClimate,
    DuuxThreesixtyClimate,
    DuuxThreesixtyTwoClimate,
    async_setup_entry,
)


def attach_hass(entity, hass):
    entity.hass = hass
    return entity


# ---------------------------------------------------------------------------
# DuuxEdgeTwoClimate (low/high/boost)
# ---------------------------------------------------------------------------


def test_edge_two_climate_properties(device_by_stid, make_coordinator, mock_api):
    device = device_by_stid(50)
    coordinator = make_coordinator(device["latestData"]["fullData"])
    entity = DuuxEdgeTwoClimate(coordinator, mock_api, device)

    assert entity.native_target_temperature == 21
    assert entity._attr_native_temperature_unit == UnitOfTemperature.CELSIUS
    assert entity.native_current_temperature == 19
    assert entity.hvac_mode == HVACMode.HEAT
    assert entity.preset_mode == entity.PRESET_HIGH  # heatin == 2
    assert entity.preset_modes == [
        entity.PRESET_LOW,
        entity.PRESET_HIGH,
        entity.PRESET_BOOST,
    ]
    assert entity.unique_id == f"duux_{device['id']}"


async def test_edge_two_climate_set_temperature(
    device_by_stid, make_coordinator, mock_api, make_hass
):
    device = device_by_stid(50)
    coordinator = make_coordinator(device["latestData"]["fullData"])
    entity = attach_hass(DuuxEdgeTwoClimate(coordinator, mock_api, device), make_hass())

    await entity.async_set_temperature(temperature=25)

    mock_api.set_temperature.assert_called_once_with(device["deviceId"], 25)
    assert entity.native_target_temperature == 25


async def test_edge_two_climate_set_hvac_mode_off_calls_set_power_false(
    device_by_stid, make_coordinator, mock_api, make_hass
):
    device = device_by_stid(50)
    coordinator = make_coordinator(device["latestData"]["fullData"])
    entity = attach_hass(DuuxEdgeTwoClimate(coordinator, mock_api, device), make_hass())

    await entity.async_set_hvac_mode(HVACMode.OFF)

    mock_api.set_power.assert_called_once_with(device["deviceId"], False)
    assert entity.hvac_mode == HVACMode.OFF


async def test_edge_two_climate_set_hvac_mode_heat_calls_set_power_true(
    device_by_stid, make_coordinator, mock_api, make_hass
):
    device = device_by_stid(50)
    data = dict(device["latestData"]["fullData"])
    data["power"] = 0
    coordinator = make_coordinator(data)
    entity = attach_hass(DuuxEdgeTwoClimate(coordinator, mock_api, device), make_hass())

    await entity.async_set_hvac_mode(HVACMode.HEAT)

    mock_api.set_power.assert_called_once_with(device["deviceId"], True)
    assert entity.hvac_mode == HVACMode.HEAT


async def test_edge_two_climate_set_preset_mode_boost(
    device_by_stid, make_coordinator, mock_api, make_hass
):
    device = device_by_stid(50)
    coordinator = make_coordinator(device["latestData"]["fullData"])
    entity = attach_hass(DuuxEdgeTwoClimate(coordinator, mock_api, device), make_hass())

    await entity.async_set_preset_mode(PRESET_BOOST)

    mock_api.set_mode.assert_called_once_with(device["deviceId"], "3")
    assert entity.preset_mode == PRESET_BOOST


async def test_edge_two_climate_set_preset_mode_low_sends_1(
    device_by_stid, make_coordinator, mock_api, make_hass
):
    """PRESET_LOW must map to mode string '1', not a mutated value."""
    device = device_by_stid(50)
    coordinator = make_coordinator(device["latestData"]["fullData"])
    entity = attach_hass(DuuxEdgeTwoClimate(coordinator, mock_api, device), make_hass())

    await entity.async_set_preset_mode(entity.PRESET_LOW)

    mock_api.set_mode.assert_called_once_with(device["deviceId"], "1")
    assert entity.preset_mode == entity.PRESET_LOW


async def test_edge_two_climate_set_preset_mode_updates_coordinator_state(
    device_by_stid, make_coordinator, mock_api, make_hass
):
    device = device_by_stid(50)
    coordinator = make_coordinator(device["latestData"]["fullData"])
    entity = attach_hass(DuuxEdgeTwoClimate(coordinator, mock_api, device), make_hass())

    await entity.async_set_preset_mode(entity.PRESET_HIGH)

    assert coordinator.data["heatin"] == 2
    assert entity.preset_mode == entity.PRESET_HIGH


# ---------------------------------------------------------------------------
# DuuxEdgeClimate (low/high only -- no boost preset)
# ---------------------------------------------------------------------------


def test_edge_climate_has_no_boost_preset(device_by_stid, make_coordinator, mock_api):
    device = device_by_stid(51)
    coordinator = make_coordinator(device["latestData"]["fullData"])
    entity = DuuxEdgeClimate(coordinator, mock_api, device)

    assert entity.preset_modes == [entity.PRESET_LOW, entity.PRESET_HIGH]
    assert entity.preset_mode == entity.PRESET_LOW  # heatin == 1
    assert entity.hvac_mode == HVACMode.OFF  # power == 0 in fixture


# ---------------------------------------------------------------------------
# Threesixty climates -- presets discovered from "availableModes" trait data
# ---------------------------------------------------------------------------


def test_threesixty_climate_discovers_presets_from_fixture(
    device_by_stid, make_coordinator, mock_api
):
    device = device_by_stid(49)
    coordinator = make_coordinator(device["latestData"]["fullData"])
    entity = DuuxThreesixtyClimate(coordinator, mock_api, device)

    # _normalize_mode_name maps value "2"->ECO, "1"->COMFORT, "0"->BOOST
    assert set(entity.preset_modes) == {"eco", "comfort", "boost"}
    assert entity.preset_mode == "eco"  # mode == "2" in fixture
    assert entity.min_temp == 5
    assert entity.max_temp == 30


async def test_threesixty_climate_set_preset_mode_sends_discovered_command(
    device_by_stid, make_coordinator, mock_api, make_hass
):
    device = device_by_stid(49)
    coordinator = make_coordinator(device["latestData"]["fullData"])
    entity = attach_hass(
        DuuxThreesixtyClimate(coordinator, mock_api, device), make_hass()
    )

    await entity.async_set_preset_mode("boost")

    mock_api.send_command.assert_called_once_with(
        device["deviceId"], "tune set heating 0"
    )
    assert entity.preset_mode == "boost"


def test_threesixty_two_climate_also_discovers_presets(
    device_by_stid, make_coordinator, mock_api
):
    device = device_by_stid(31)
    coordinator = make_coordinator(device["latestData"]["fullData"])
    entity = DuuxThreesixtyTwoClimate(coordinator, mock_api, device)

    assert entity.preset_mode == "comfort"  # mode == "1" in fixture
    assert entity.min_temp == 18
    assert entity.max_temp == 30


# ---------------------------------------------------------------------------
# DuuxClimateAutoDiscovery -- degenerate case (no availableModes anywhere)
# ---------------------------------------------------------------------------


def test_autodiscovery_with_no_modes_data_is_empty(make_coordinator, mock_api):
    device = {"id": 1, "deviceId": "AA:BB", "displayName": "Mystery Heater"}
    coordinator = make_coordinator({"power": 1, "sp": 20, "temp": 18})
    entity = DuuxClimateAutoDiscovery(coordinator, mock_api, device)

    assert entity.preset_modes == []
    assert entity.preset_mode is None


# ---------------------------------------------------------------------------
# available / availability
# ---------------------------------------------------------------------------


def test_available_false_when_coordinator_update_failed(
    device_by_stid, make_coordinator, mock_api
):
    device = device_by_stid(50)
    coordinator = make_coordinator(device["latestData"]["fullData"])
    coordinator.last_update_success = False
    entity = DuuxEdgeTwoClimate(coordinator, mock_api, device)

    assert entity.available is False


def test_available_false_when_device_reports_offline(
    device_by_stid, make_coordinator, mock_api
):
    device = device_by_stid(50)
    data = dict(device["latestData"]["fullData"])
    data["online"] = False
    coordinator = make_coordinator(data)
    entity = DuuxEdgeTwoClimate(coordinator, mock_api, device)

    assert entity.available is False


# ---------------------------------------------------------------------------
# Platform dispatch (async_setup_entry)
# ---------------------------------------------------------------------------


async def test_async_setup_entry_dispatches_correct_entity_classes(
    fake_hass, devices_fixture, make_coordinator
):
    coordinators = {
        d["deviceId"]: make_coordinator(d["latestData"]["fullData"])
        for d in devices_fixture
    }
    entry = type("Entry", (), {"entry_id": "entry_1", "options": {}})()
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

    classes_by_unique_id = {e.unique_id: type(e).__name__ for e in entities}

    assert classes_by_unique_id["duux_100001"] == "DuuxEdgeTwoClimate"
    assert classes_by_unique_id["duux_100002"] == "DuuxEdgeClimate"
    assert classes_by_unique_id["duux_100003"] == "DuuxThreesixtyClimate"
    assert classes_by_unique_id["duux_100004"] == "DuuxThreesixtyTwoClimate"
    assert classes_by_unique_id["duux_100013"] == "DuuxNorthClimate"
    # Non-heater/thermostat/AC devices (humidifiers, fans) must not get a
    # climate entity at all.
    climate_device_ids = {
        "duux_100001",
        "duux_100002",
        "duux_100003",
        "duux_100004",
        "duux_100013",
    }
    assert set(classes_by_unique_id) == climate_device_ids


async def test_async_setup_entry_falls_back_to_autodiscovery_for_unknown_stid(
    fake_hass, make_coordinator
):
    device = {
        "id": 555,
        "deviceId": "AA:UNKNOWN",
        "displayName": "New Heater",
        "sensorTypeId": 9999,
        "sensorType": {
            "type": const.DUUX_DTID_HEATER[0],
            "name": "Mystery Heater",
            "googleDeviceType": "action.devices.types.HEATER",
        },
    }
    coordinators = {device["deviceId"]: make_coordinator({})}

    entry = type("Entry", (), {"entry_id": "entry_1", "options": {}})()
    fake_hass.data[const.DOMAIN] = {
        "entry_1": {
            "api": object(),
            "coordinators": coordinators,
            "devices": [device],
        }
    }

    added = []
    await async_setup_entry(fake_hass, entry, added.append)

    assert len(added[0]) == 1
    assert isinstance(added[0][0], DuuxClimateAutoDiscovery)


# ---------------------------------------------------------------------------
# DuuxNorthClimate (AC: Cool/Dry/Fan-only, fan_mode, swing_mode)
# ---------------------------------------------------------------------------


def test_north_climate_properties(device_by_stid, make_coordinator, mock_api):
    device = device_by_stid(42)
    coordinator = make_coordinator(device["latestData"]["fullData"])
    entity = DuuxNorthClimate(coordinator, mock_api, device)

    assert entity.native_target_temperature == 22
    assert entity.native_current_temperature == 24
    assert entity.min_temp == 16
    assert entity.max_temp == 31
    assert entity.hvac_mode == HVACMode.COOL  # power=1, mode=1
    assert entity.hvac_modes == [
        HVACMode.OFF,
        HVACMode.COOL,
        HVACMode.DRY,
        HVACMode.FAN_ONLY,
    ]
    assert entity.fan_mode == "medium"  # fan=2
    assert entity.fan_modes == ["low", "medium", "high"]
    assert entity.swing_mode == SWING_OFF  # tilt=0
    assert entity.swing_modes == [SWING_OFF, SWING_ON]
    assert entity.unique_id == f"duux_{device['id']}"


def test_north_climate_hvac_mode_off_when_powered_off(
    device_by_stid, make_coordinator, mock_api
):
    device = device_by_stid(42)
    coordinator = make_coordinator({**device["latestData"]["fullData"], "power": 0})
    entity = DuuxNorthClimate(coordinator, mock_api, device)

    assert entity.hvac_mode == HVACMode.OFF


def test_north_climate_hvac_mode_unrecognised_code_falls_back_to_cool(
    device_by_stid, make_coordinator, mock_api
):
    device = device_by_stid(42)
    coordinator = make_coordinator(
        {**device["latestData"]["fullData"], "power": 1, "mode": 2}
    )
    entity = DuuxNorthClimate(coordinator, mock_api, device)

    assert entity.hvac_mode == HVACMode.COOL


async def test_north_climate_set_hvac_mode_off_calls_set_power_false(
    device_by_stid, make_coordinator, mock_api, make_hass
):
    device = device_by_stid(42)
    coordinator = make_coordinator(device["latestData"]["fullData"])
    entity = attach_hass(DuuxNorthClimate(coordinator, mock_api, device), make_hass())

    await entity.async_set_hvac_mode(HVACMode.OFF)

    mock_api.set_power.assert_called_once_with(device["deviceId"], False)
    assert entity.hvac_mode == HVACMode.OFF


async def test_north_climate_set_hvac_mode_turns_on_and_sets_mode(
    device_by_stid, make_coordinator, mock_api, make_hass
):
    device = device_by_stid(42)
    coordinator = make_coordinator({**device["latestData"]["fullData"], "power": 0})
    entity = attach_hass(DuuxNorthClimate(coordinator, mock_api, device), make_hass())

    await entity.async_set_hvac_mode(HVACMode.DRY)

    mock_api.set_power.assert_called_once_with(device["deviceId"], True)
    mock_api.set_north_mode.assert_called_once_with(device["deviceId"], 3)
    assert entity.hvac_mode == HVACMode.DRY


async def test_north_climate_set_fan_mode(
    device_by_stid, make_coordinator, mock_api, make_hass
):
    device = device_by_stid(42)
    coordinator = make_coordinator(device["latestData"]["fullData"])
    entity = attach_hass(DuuxNorthClimate(coordinator, mock_api, device), make_hass())

    await entity.async_set_fan_mode("high")

    mock_api.set_north_fan_speed.assert_called_once_with(device["deviceId"], 3)
    assert entity.fan_mode == "high"


async def test_north_climate_set_swing_mode_on_reuses_set_tilt(
    device_by_stid, make_coordinator, mock_api, make_hass
):
    device = device_by_stid(42)
    coordinator = make_coordinator(device["latestData"]["fullData"])
    entity = attach_hass(DuuxNorthClimate(coordinator, mock_api, device), make_hass())

    await entity.async_set_swing_mode(SWING_ON)

    # Reuses the existing set_tilt() (added for the Ultimate Fan), not a
    # North-specific method.
    mock_api.set_tilt.assert_called_once_with(device["deviceId"], 1)
    assert entity.swing_mode == SWING_ON


async def test_north_climate_set_temperature(
    device_by_stid, make_coordinator, mock_api, make_hass
):
    device = device_by_stid(42)
    coordinator = make_coordinator(device["latestData"]["fullData"])
    entity = attach_hass(DuuxNorthClimate(coordinator, mock_api, device), make_hass())

    await entity.async_set_temperature(temperature=27)

    mock_api.set_temperature.assert_called_once_with(device["deviceId"], 27)
    assert entity.native_target_temperature == 27


# ---------------------------------------------------------------------------
# User-defined heat level mapping
# ---------------------------------------------------------------------------


def test_edge_two_default_mapping_is_unchanged_without_option(
    device_by_stid, make_coordinator, mock_api
):
    device = device_by_stid(50)
    coordinator = make_coordinator(device["latestData"]["fullData"])  # heatin == 2
    entity = DuuxEdgeTwoClimate(coordinator, mock_api, device)

    assert entity.preset_mode == "comfort"
    assert entity.preset_modes == ["eco", "comfort", "boost"]
    assert entity.extra_state_attributes["mode_mapping"]["is_custom"] is False


async def test_edge_two_custom_mapping_changes_preset_and_command(
    device_by_stid, make_coordinator, mock_api, make_hass
):
    device = device_by_stid(50)
    coordinator = make_coordinator(device["latestData"]["fullData"])  # heatin == 2
    mapping = {"1": "boost", "2": "eco", "3": None}
    entity = attach_hass(
        DuuxEdgeTwoClimate(coordinator, mock_api, device, mapping), make_hass()
    )

    assert entity.preset_mode == "eco"
    assert entity.preset_modes == ["eco", "boost"]
    assert entity.extra_state_attributes["mode_mapping"]["is_custom"] is True

    await entity.async_set_preset_mode("boost")

    mock_api.set_mode.assert_called_once_with(device["deviceId"], "1")
    assert entity.preset_mode == "boost"


async def test_set_preset_mode_rejects_unmapped_preset(
    device_by_stid, make_coordinator, mock_api, make_hass
):
    device = device_by_stid(50)
    coordinator = make_coordinator(device["latestData"]["fullData"])
    entity = attach_hass(
        DuuxEdgeTwoClimate(coordinator, mock_api, device, {"1": "eco"}), make_hass()
    )

    with pytest.raises(ValueError):
        await entity.async_set_preset_mode("boost")


def test_preset_mode_none_when_heat_level_missing(
    device_by_stid, make_coordinator, mock_api
):
    device = device_by_stid(50)
    coordinator = make_coordinator({"power": 1})
    entity = DuuxEdgeTwoClimate(coordinator, mock_api, device)

    assert entity.preset_mode is None


def test_north_climate_hides_mode_mapping_attributes(
    device_by_stid, make_coordinator, mock_api
):
    device = device_by_stid(42)
    coordinator = make_coordinator(device["latestData"]["fullData"])
    entity = DuuxNorthClimate(coordinator, mock_api, device)

    assert not entity.extra_state_attributes
