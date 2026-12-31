# custom_components/duux/const.py
"""Constants for the Duux integration."""

import os
from enum import Enum

from homeassistant.components.climate.const import (
    PRESET_BOOST,
    PRESET_COMFORT,
    PRESET_ECO,
)

DOMAIN = "duux"
CONF_EMAIL = "email"
CONF_PASSWORD = "password"
ATTRIBUTION = "Data provided by Duux"

# API URLs
# Development only: DUUX_API_BASE_URL points the integration at mock-server/.
API_BASE_URL = os.environ.get("DUUX_API_BASE_URL") or "https://v5.api.cloudgarden.nl"
API_LOGIN = "/auth/v4/login"
API_SENSORS = "/smarthome/sensors"
API_COMMANDS = "/sensor/{deviceMac}/commands"

# Sensor Type IDs
DUUX_STID_THREESIXTY_TWO = 31
DUUX_STID_THREESIXTY_2023 = 49
DUUX_STID_EDGEHEATER_V2 = 50
DUUX_STID_EDGEHEATER_2000 = 33
DUUX_STID_EDGEHEATER_2023_V1 = 51
DUUX_STID_BORA_2024 = 62
DUUX_STID_BORA = 52  # Original (pre-2024) Duux Bora
DUUX_STID_BEAM = 34
DUUX_STID_BEAM_MINI = 35
DUUX_STID_WHISPER_FLEX_2 = 67
DUUX_STID_WHISPER_FLEX = 36
DUUX_STID_WHISPER_FLEX_ULTIMATE = 40
DUUX_STID_WHISPER_FLEX_ELIVATE = 70
DUUX_STID_WHISPER_FLEX_GEN2 = 71
DUUX_STID_BRIGHT_2 = 61
DUUX_STID_NEO = 47
DUUX_STID_NORTH = 42

# Device Type IDs
DUUX_DTID_THERMOSTAT = [50]
DUUX_DTID_HEATER = [51, 52, 21, 23]
DUUX_DTID_HUMIDIFIER = [56, 24, 25, 32, 53]  # 53 = original Duux Bora (sensorTypeId 52)
DUUX_DTID_FAN = [26, 58, 27, 59, 60]
DUUX_DTID_AIR_PURIFIER = [55]
DUUX_DTID_AIR_CONDITIONER = [28]

DUUX_DTID_OTHER_HEATER = []

DUUX_CLIMATE_TYPES = ["THERMOSTAT", "HEATER"]
DUUX_HUMIDIFIER_TYPES = ["HUMIDIFIER"]
DUUX_FAN_TYPES = ["FAN", "AIRPURIFIER"]
DUUX_AIR_PURIFIER_TYPES = ["AIRPURIFIER"]

DUUX_SUPPORTED_TYPES = (
    DUUX_CLIMATE_TYPES
    + DUUX_HUMIDIFIER_TYPES
    + DUUX_FAN_TYPES
    + DUUX_AIR_PURIFIER_TYPES
)


_ERRID_UNAVAILABLE = object()


# Error codes
class DUUX_ERRID(Enum):
    Unavailable = _ERRID_UNAVAILABLE
    OK = 0
    Ice_Detected = 4
    Water_Tank_Full = 8
    Unknown_Error = 9999999

    @classmethod
    def _missing_(cls, value):
        if value is None:
            return cls.OK
        return cls.Unknown_Error


# Mode mapping options
CONF_MODE_MAPPING = "mode_mapping"

# Default mode mappings (mode index -> preset name).
# Indices 0-2 are the standard modes; index 3 is reserved for outlier devices.
DEFAULT_MODE_MAPPING = {0: PRESET_ECO, 1: PRESET_COMFORT, 2: PRESET_BOOST}

# Edge heaters report their heat level from 1, not 0. These keep the mapping
# their entities always had, so users who set no option see no change.
EDGE_V2_MODE_MAPPING = {1: PRESET_ECO, 2: PRESET_COMFORT, 3: PRESET_BOOST}
EDGE_V1_MODE_MAPPING = {1: PRESET_ECO, 2: PRESET_COMFORT}

# Sensor types whose climate entity reads its preset from the "heatin" level.
MODE_MAPPING_STIDS = (
    DUUX_STID_EDGEHEATER_V2,
    DUUX_STID_EDGEHEATER_2023_V1,
    DUUX_STID_EDGEHEATER_2000,
)

AVAILABLE_PRESETS = [None, PRESET_ECO, PRESET_COMFORT, PRESET_BOOST]


def default_mode_mapping(sensor_type_id):
    """Return the built-in mode mapping for a sensor type."""
    if sensor_type_id == DUUX_STID_EDGEHEATER_V2:
        return EDGE_V2_MODE_MAPPING
    if sensor_type_id in (DUUX_STID_EDGEHEATER_2023_V1, DUUX_STID_EDGEHEATER_2000):
        return EDGE_V1_MODE_MAPPING
    return DEFAULT_MODE_MAPPING
