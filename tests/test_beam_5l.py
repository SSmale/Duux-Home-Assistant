"""Discovery and controls for the full-size Duux Beam."""

from types import SimpleNamespace

from homeassistant.components.humidifier import HumidifierDeviceClass
from homeassistant.components.humidifier.const import HumidifierEntityFeature

from custom_components.duux import const, humidifier, sensor


async def test_beam_5l_discovery_and_controls(fake_hass, make_coordinator, mock_api):
    """The 5L Beam has distinct IDs and does not advertise mode control."""
    device = {
        "id": 123,
        "deviceId": "test-beam",
        "name": "Beam",
        "sensorTypeId": 34,
        "sensorType": {"type": 24, "name": "DUUX Beam"},
    }
    data = {"power": 1, "sp": 55, "hum": 46, "temp": 20, "online": True}
    entry = SimpleNamespace(entry_id="test", options={})
    fake_hass.data[const.DOMAIN] = {
        entry.entry_id: {
            "api": mock_api,
            "coordinators": {device["deviceId"]: make_coordinator(data)},
            "devices": [device],
        }
    }

    controls, sensors = [], []
    await humidifier.async_setup_entry(fake_hass, entry, controls.extend)
    await sensor.async_setup_entry(fake_hass, entry, sensors.extend)

    (beam,) = controls
    assert isinstance(beam, humidifier.DuuxBeamHumidifier)
    assert beam.device_class == HumidifierDeviceClass.HUMIDIFIER
    assert HumidifierEntityFeature.MODES not in beam.supported_features
    assert (beam.min_humidity, beam.max_humidity) == (40, 80)
    assert beam.is_on
    assert beam.current_humidity == 46
    assert beam.target_humidity == 55
    (humidity,) = [s for s in sensors if isinstance(s, sensor.DuuxHumiditySensor)]
    (temp,) = [s for s in sensors if isinstance(s, sensor.DuuxTempSensor)]
    assert humidity.native_value == 46
    assert temp.native_value == 20
    mock_api.set_power.assert_not_called()
    mock_api.set_humidity.assert_not_called()

    beam.hass = fake_hass
    await beam.async_set_humidity(50)
    mock_api.set_humidity.assert_called_once_with("test-beam", 50)
    await beam.async_turn_off()
    mock_api.set_power.assert_called_with("test-beam", False)
    await beam.async_turn_on()
    mock_api.set_power.assert_called_with("test-beam", True)
