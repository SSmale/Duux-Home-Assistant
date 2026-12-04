"""Support for Duux climate devices."""

import logging
from typing import Any, Iterator

from homeassistant.components.climate import ClimateEntity
from homeassistant.components.climate.const import (
    ClimateEntityFeature,
    HVACMode,
    PRESET_BOOST,
    PRESET_COMFORT,
    PRESET_ECO,
    FAN_LOW,
    FAN_MEDIUM,
    FAN_HIGH,
    SWING_OFF,
    SWING_ON,
)
from homeassistant.const import ATTR_TEMPERATURE, UnitOfTemperature
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity


from .const import (
    DUUX_CLIMATE_TYPES,
    DUUX_DTID_THERMOSTAT,
    DUUX_DTID_HEATER,
    DUUX_DTID_AIR_CONDITIONER,
    DOMAIN,
    DUUX_STID_THREESIXTY_2023,
    DUUX_STID_EDGEHEATER_V2,
    DUUX_STID_EDGEHEATER_2000,
    DUUX_STID_EDGEHEATER_2023_V1,
    DUUX_STID_THREESIXTY_TWO,
    AVAILABLE_PRESETS,
    CONF_MODE_MAPPING,
    DEFAULT_MODE_MAPPING,
    DUUX_STID_NORTH,
)

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Duux climate entities."""
    data = hass.data[DOMAIN][entry.entry_id]
    api = data["api"]
    coordinators = data["coordinators"]
    devices = data["devices"]
    mode_mapping_options = entry.options.get(CONF_MODE_MAPPING, {})

    entities = []
    for device in devices:
        sensor_type = device.get("sensorType") or {}
        device_type_id = sensor_type.get("type")
        google_type = sensor_type.get("googleDeviceType") or ""
        last_word = (
            google_type.split(".")[-1] if google_type else ""
        )  # "HEATER" OR "THERMOSTAT"
        sensor_type_id = device.get("sensorTypeId")
        device_id = device["deviceId"]
        coordinator = coordinators.get(device_id)

        # Skip devices that have no coordinator (were filtered out in __init__)
        if coordinator is None:
            continue

        model = sensor_type.get("name", "Unknown")

        if device_type_id not in [
            *DUUX_DTID_HEATER,
            *DUUX_DTID_THERMOSTAT,
            *DUUX_DTID_AIR_CONDITIONER,
        ]:
            if last_word in DUUX_CLIMATE_TYPES:
                _LOGGER.warning(
                    "Your device has not been officially catagorised as supporting the climate platform."
                )
                _LOGGER.warning(
                    f"It is classified as type {last_word}, so attempting to set up as a climate device.",
                )
                _LOGGER.warning(
                    "Please report this to the integration developer so they can update the supported device list.",
                )
                _LOGGER.warning(
                    f"Required details: Device Name: {model}, Device Type ID: {device_type_id}, Sensor Type ID: {sensor_type_id}, Google Device Type: {google_type}",
                )

            else:
                continue

        device_mode_mapping = mode_mapping_options.get(device_id, DEFAULT_MODE_MAPPING)
        # Create the appropriate climate entity based on heater type
        if sensor_type_id == DUUX_STID_THREESIXTY_2023:
            entities.append(
                DuuxThreesixtyClimate(coordinator, api, device, device_mode_mapping)
            )
        elif sensor_type_id == DUUX_STID_EDGEHEATER_V2:
            entities.append(
                DuuxEdgeTwoClimate(coordinator, api, device, device_mode_mapping)
            )
        elif sensor_type_id in [
            DUUX_STID_EDGEHEATER_2023_V1,
            DUUX_STID_EDGEHEATER_2000,
        ]:
            entities.append(
                DuuxEdgeClimate(coordinator, api, device, device_mode_mapping)
            )
        elif sensor_type_id == DUUX_STID_THREESIXTY_TWO:
            entities.append(
                DuuxThreesixtyTwoClimate(coordinator, api, device, device_mode_mapping)
            )
        elif sensor_type_id == DUUX_STID_NORTH:
            entities.append(DuuxNorthClimate(coordinator, api, device))
        else:
            # Fallback to generic entity for unknown types
            entities.append(
                DuuxClimateAutoDiscovery(coordinator, api, device, device_mode_mapping)
            )
            _LOGGER.warning(
                f"Unknown heater type {sensor_type_id}, using generic entity"
            )

    async_add_entities(entities)


class DuuxClimate(CoordinatorEntity, ClimateEntity):
    """Representation of a Duux climate device."""

    def __init__(self, coordinator, api, device, device_mode_mapping):
        """Initialize the climate device."""
        super().__init__(coordinator)
        self._api = api
        self._device = device
        self._device_id = device["id"]
        self._device_mac = device["deviceId"]  # MAC address
        self._attr_unique_id = f"duux_{self._device_id}"
        self._attr_name = device.get("displayName") or device.get("name")
        self._attr_has_entity_name = True
        self._device_mode_mapping = device_mode_mapping
        self._attr_preset_modes = AVAILABLE_PRESETS

        # Default temperature range (can be overridden by subclasses)
        self._attr_min_temp = 18
        self._attr_max_temp = 30
        self._attr_target_temperature_step = 1

        self._attr_temperature_unit = UnitOfTemperature.CELSIUS
        self._attr_hvac_modes = [HVACMode.OFF, HVACMode.HEAT]
        self._attr_supported_features = (
            ClimateEntityFeature.TARGET_TEMPERATURE
            | ClimateEntityFeature.PRESET_MODE
            | ClimateEntityFeature.TURN_OFF
            | ClimateEntityFeature.TURN_ON
        )

    @property
    def device_info(self):
        """Return device information."""
        return {
            "identifiers": {(DOMAIN, str(self._device_id))},
            "name": self._attr_name,
            "manufacturer": self._device.get("manufacturer", "Duux"),
            "model": self._device.get("sensorType", {}).get("name", "Unknown"),
        }

    @property
    def current_temperature(self):
        """Return the current temperature."""
        return (self.coordinator.data or {}).get("temp")

    @property
    def target_temperature(self):
        """Return the temperature we try to reach."""
        return (self.coordinator.data or {}).get("sp")

    @property
    def hvac_mode(self):
        """Return current operation."""
        power = (self.coordinator.data or {}).get("power", 0)
        return HVACMode.HEAT if power == 1 else HVACMode.OFF

    @property
    def preset_modes(self):
        """Return available preset modes."""
        # Base implementation - override in subclasses
        return []

    def _get_mode_mapping(self) -> dict:
        """Get the mode mapping for this device, with integer keys."""
        return {int(k): v for k, v in self._device_mode_mapping.items()}

    def _get_reverse_mode_mapping(self) -> dict:
        """Get reverse mapping (preset -> mode index)."""
        return {v: k for k, v in self._get_mode_mapping().items()}

    @property
    def preset_mode(self) -> str | None:
        """Return the current preset mode."""
        current_mode_index = (self.coordinator.data or {}).get("heatin")
        if current_mode_index is None:
            return None
        return self._get_mode_mapping().get(current_mode_index)

    async def async_set_preset_mode(self, preset_mode: str) -> None:
        """Set new preset mode."""
        if preset_mode not in AVAILABLE_PRESETS:
            raise ValueError(f"Invalid preset mode: {preset_mode}")

        mode_index = self._get_reverse_mode_mapping().get(preset_mode)
        if mode_index is None:
            raise ValueError(f"No mode index found for preset: {preset_mode}")

        await self.hass.async_add_executor_job(
            self._api.set_mode, self._device_mac, mode_index
        )
        new_data = dict(self.coordinator.data)
        new_data["heatin"] = mode_index
        self.coordinator.async_set_updated_data(new_data)

    @property
    def extra_state_attributes(self) -> dict:
        """Return entity specific state attributes."""
        attrs = dict(super().extra_state_attributes or {})
        mode_mapping = self._get_mode_mapping()
        attrs[CONF_MODE_MAPPING] = {
            "is_custom": self._device_mode_mapping is not DEFAULT_MODE_MAPPING,
            "mapping": {f"mode_{k}": v for k, v in mode_mapping.items()},
        }
        attrs["raw_heatin_index"] = (self.coordinator.data or {}).get("heatin")
        return attrs

    async def async_set_temperature(self, **kwargs):
        """Set new target temperature."""
        if (temperature := kwargs.get(ATTR_TEMPERATURE)) is None:
            return

        await self.hass.async_add_executor_job(
            self._api.set_temperature, self._device_mac, temperature
        )
        new_data = dict(self.coordinator.data)
        new_data["sp"] = temperature
        self.coordinator.async_set_updated_data(new_data)

    async def async_set_hvac_mode(self, hvac_mode):
        """Set new HVAC mode."""
        power_on = hvac_mode == HVACMode.HEAT
        await self.hass.async_add_executor_job(
            self._api.set_power, self._device_mac, power_on
        )
        new_data = dict(self.coordinator.data)
        new_data["power"] = 1 if power_on else 0
        self.coordinator.async_set_updated_data(new_data)

    @property
    def should_poll(self):
        """No need to poll, coordinator handles it."""
        return False

    @property
    def available(self):
        """Return if entity is available."""
        return self.coordinator.last_update_success and (
                self.coordinator.data or {}
        ).get("online", True)

    async def async_added_to_hass(self):
        """When entity is added to hass."""
        self.async_on_remove(
            self.coordinator.async_add_listener(self.async_write_ha_state)
        )

    async def async_update(self):
        """Update the entity."""
        await self.coordinator.async_request_refresh()


class DuuxNorthClimate(DuuxClimate):
    """Duux North AC (device_type_id=28, sensor_type_id=42).

    Mode mapping:
      - mode 1 -> Cool
      - mode 3 -> Dry
      - mode 4 -> Fan-only

    The app requires powering the unit on before a mode can be selected.

    Fan speed (Low/Medium/High) and Louver Swing (Off/On) are exposed
    as the climate entity's native fan_mode/swing_mode, not separate
    select/switch entities - raw "fan" values 1/2/3 map directly to
    Low/Medium/High. "tilt" (not "swing", which stays unused/null on this
    device) is a plain on/off toggle, reusing the existing set_tilt()
    added for the Ultimate Fan's angle control, just with its 0/1
    values. Night-mode is still a separate switch entity.
    """

    _MODE_TO_HVAC = {
        1: HVACMode.COOL,
        3: HVACMode.DRY,
        4: HVACMode.FAN_ONLY,
    }
    _HVAC_TO_MODE = {v: k for k, v in _MODE_TO_HVAC.items()}

    FAN_LOW = FAN_LOW
    FAN_MEDIUM = FAN_MEDIUM
    FAN_HIGH = FAN_HIGH
    _FAN_RAW_TO_MODE = {1: FAN_LOW, 2: FAN_MEDIUM, 3: FAN_HIGH}
    _FAN_MODE_TO_RAW = {v: k for k, v in _FAN_RAW_TO_MODE.items()}

    SWING_OFF = SWING_OFF
    SWING_ON = SWING_ON

    def __init__(self, coordinator, api, device):
        """Initialize the North climate device."""
        # North has no heating presets, so the user mode mapping does not apply.
        super().__init__(coordinator, api, device, DEFAULT_MODE_MAPPING)
        # The Traits schema says 18-30; the real app shows 16-31 instead.
        self._attr_min_temp = 16
        self._attr_max_temp = 31
        self._attr_target_temperature_step = 1
        self._attr_supported_features = (
                ClimateEntityFeature.TARGET_TEMPERATURE
                | ClimateEntityFeature.FAN_MODE
                | ClimateEntityFeature.SWING_MODE
                | ClimateEntityFeature.TURN_OFF
                | ClimateEntityFeature.TURN_ON
        )
        # Override base class's HEAT based modes: no heating function,
        # use Cool/Dry/Fan-only instead.
        self._attr_hvac_modes = [
            HVACMode.OFF,
            HVACMode.COOL,
            HVACMode.DRY,
            HVACMode.FAN_ONLY,
        ]
        self._attr_fan_modes = [self.FAN_LOW, self.FAN_MEDIUM, self.FAN_HIGH]
        self._attr_swing_modes = [self.SWING_OFF, self.SWING_ON]

    @property
    def hvac_mode(self):
        """Return current operation based on power + the confirmed mode mapping."""
        data = self.coordinator.data or {}
        if data.get("power", 0) != 1:
            return HVACMode.OFF
        mode = data.get("mode")
        # Unrecognised codes fall back to Cool
        return self._MODE_TO_HVAC.get(mode, HVACMode.COOL)

    async def async_set_hvac_mode(self, hvac_mode):
        """Turn off, or turn on + set mode together (mirrors the app's flow)."""
        if hvac_mode == HVACMode.OFF:
            await self.hass.async_add_executor_job(
                self._api.set_power, self._device_mac, False
            )
            newData = self.coordinator.data
            newData["power"] = 0
            self.coordinator.async_set_updated_data(newData)
            return

        await self.hass.async_add_executor_job(
            self._api.set_power, self._device_mac, True
        )
        mode_value = self._HVAC_TO_MODE.get(hvac_mode)
        if mode_value is not None:
            await self.hass.async_add_executor_job(
                self._api.set_north_mode, self._device_mac, mode_value
            )
        newData = self.coordinator.data
        newData["power"] = 1
        if mode_value is not None:
            newData["mode"] = mode_value
        self.coordinator.async_set_updated_data(newData)

    @property
    def fan_mode(self):
        """Return current fan speed (Low/Medium/High)."""
        fan = (self.coordinator.data or {}).get("fan")
        return self._FAN_RAW_TO_MODE.get(fan)

    async def async_set_fan_mode(self, fan_mode):
        """Set fan speed."""
        raw = self._FAN_MODE_TO_RAW.get(fan_mode, 1)
        await self.hass.async_add_executor_job(
            self._api.set_north_fan_speed, self._device_mac, raw
        )
        newData = self.coordinator.data
        newData["fan"] = raw
        self.coordinator.async_set_updated_data(newData)

    @property
    def swing_mode(self):
        """Return current louver swing state."""
        return self.SWING_ON if (self.coordinator.data or {}).get("tilt") == 1 else self.SWING_OFF

    async def async_set_swing_mode(self, swing_mode):
        """Turn louver swing on/off."""
        value = 1 if swing_mode == self.SWING_ON else 0
        await self.hass.async_add_executor_job(
            self._api.set_tilt, self._device_mac, value
        )
        newData = self.coordinator.data
        newData["tilt"] = value
        self.coordinator.async_set_updated_data(newData)


class DuuxClimateAutoDiscovery(DuuxClimate):
    """Duux climate autodiscovery."""

    def __init__(self, coordinator, api, device, device_mode_mapping):
        """Initialize the climate device."""
        super().__init__(coordinator, api, device, device_mode_mapping)
        self._presets = self.presets_discovery()

    def presets_discovery(self):
        """Discover available presets."""

        # Guard against coordinator.data being None during initialization
        modes: Any = (self.coordinator.data or {}).get("availableModes")
        if modes is None:
            modes = next(
                DuuxClimateAutoDiscovery._deep_find(self._device, "availableModes"),
                None,
            )

        if isinstance(modes, list):
            modes = next(
                (
                    candidate
                    for candidate in modes
                    if isinstance(candidate, dict) and candidate.get("settings")
                ),
                None,
            )

        if not isinstance(modes, dict):
            _LOGGER.debug("No available modes found")
            return []

        settings = modes.get("settings")
        if not isinstance(settings, list):
            _LOGGER.debug("No settings found in available modes")
            return []

        command_prefix = (
            modes.get("command_key") or modes.get("commandKey") or modes.get("key")
        )

        presets = []
        for setting in settings:
            if not isinstance(setting, dict):
                continue

            name = (
                setting.get("setting_name")
                or setting.get("settingName")
                or setting.get("name")
            )

            value = (
                setting.get("setting_value")
                or setting.get("settingValue")
                or setting.get("value")
            )

            name = self._normalize_mode_name(name, value)

            command = setting.get("command")
            if command is None and command_prefix and value is not None:
                command = f"{command_prefix} {value}"
            elif command is None:
                command = value

            if name and command is not None:
                normalized_command = str(command)
                normalized_value = None if value is None else str(value)
                presets.append(
                    {
                        "name": str(name),
                        "command": normalized_command,
                        "value": normalized_value,
                    }
                )

        _LOGGER.debug("Discovered presets: %s", presets)

        return presets

    def _normalize_mode_name(self, name, value: Any) -> Any:
        """Return normalized mode value."""
        return name

    @property
    def preset_mode(self):
        """Return current preset mode."""
        mode = (self.coordinator.data or {}).get("mode")
        for preset in self._presets:
            if preset["value"] == str(mode):
                return preset["name"]
        return None

    @property
    def preset_modes(self):
        """Return available preset modes."""
        # Base implementation - override in subclasses if needed
        return [preset["name"] for preset in self._presets]

    async def async_set_preset_mode(self, preset_mode):
        """Set preset mode."""
        preset = next(
            (p for p in self._presets if p["name"] == preset_mode), None
        )
        if preset is None:
            _LOGGER.warning(
                "%s: unknown preset mode '%s'", self._attr_name, preset_mode
            )
            return

        await self.hass.async_add_executor_job(
            self._api.send_command, self._device_mac, f"tune set {preset['command']}"
        )
        newData = dict(self.coordinator.data)
        newData["mode"] = preset["value"]
        self.coordinator.async_set_updated_data(newData)

    @staticmethod
    def _deep_find(obj: Any, key: str) -> Iterator[Any]:
        """Yield every value for `key` inside a nested dict/list structure."""
        if isinstance(obj, dict):
            if key in obj:
                yield obj[key]
            for value in obj.values():
                yield from DuuxClimateAutoDiscovery._deep_find(value, key)
        elif isinstance(obj, list):
            for item in obj:
                yield from DuuxClimateAutoDiscovery._deep_find(item, key)


class DuuxThreesixtyBase(DuuxClimateAutoDiscovery):
    """Shared base for Threesixty devices."""

    PRESET_LOW = PRESET_ECO
    PRESET_HIGH = PRESET_BOOST
    PRESET_MID = PRESET_COMFORT

    def __init__(self, coordinator, api, device, device_mode_mapping):
        """Initialize the Threesixty climate device."""
        super().__init__(coordinator, api, device, device_mode_mapping)
        # Temperature range for Threesixty
        self._attr_min_temp = 18
        self._attr_max_temp = 30

    def _normalize_mode_name(self, name, value: Any) -> Any:
        """Change the name for the HA presets for Threesixty models."""
        if value is not None:
            if value == "2":
                return PRESET_ECO
            if value == "1":
                return PRESET_COMFORT
            if value == "0":
                return PRESET_BOOST
        return name


class DuuxThreesixtyClimate(DuuxThreesixtyBase):
    """Duux Threesixty 2023 heater."""


class DuuxThreesixtyTwoClimate(DuuxThreesixtyBase):
    """Duux Threesixty Two 2022 heater."""


class DuuxEdgeTwoClimate(DuuxClimate):
    """Duux Edge heater v2."""

    PRESET_LOW = PRESET_ECO
    PRESET_BOOST = PRESET_BOOST
    PRESET_HIGH = PRESET_COMFORT

    def __init__(self, coordinator, api, device, device_mode_mapping):
        """Initialize the Edge climate device."""
        super().__init__(coordinator, api, device, device_mode_mapping)
        # Temperature range for Edge heater
        self._attr_min_temp = 5
        self._attr_max_temp = 36

    @property
    def preset_modes(self):
        """Return available preset modes."""
        return [self.PRESET_LOW, self.PRESET_HIGH, self.PRESET_BOOST]


class DuuxEdgeClimate(DuuxClimate):
    """Duux Edge heater 2023 (v1)."""

    PRESET_LOW = PRESET_ECO
    PRESET_HIGH = PRESET_COMFORT

    def __init__(self, coordinator, api, device, device_mode_mapping):
        """Initialize the Edge climate device."""
        super().__init__(coordinator, api, device, device_mode_mapping)
        # Temperature range for Edge heater
        self._attr_min_temp = 5
        self._attr_max_temp = 36

    @property
    def preset_modes(self):
        """Return available preset modes."""
        return [self.PRESET_LOW, self.PRESET_HIGH]
