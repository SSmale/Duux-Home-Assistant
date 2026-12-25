# Duux mock server

A fake Duux cloud for testing the integration without a real device. It serves the
devices in `fixtures/devices.json` (one per supported product, plus the original Bora)
and applies the integration's `tune set <key> <value>` commands to them in memory.
Restarting resets the state. It is Go, standard library only, and only used for development.

Endpoints: `POST /auth/v4/login` (any credentials; replies `{"token": ...}`),
`GET /smarthome/sensors`, `POST /sensor/{deviceId}/commands`.
Test hook (not in the real API): `POST /mock/{deviceId}/connection` with `{"online": false, "connectionType": "tcp", "connectionUpdateDate": "..."}` (all optional) changes the device's connectivity.

## Start

```bash
cd mock-server
docker compose up --build        # or: go run .   (PORT and FIXTURES env vars override :3000 and the fixtures path)
```

## Point Home Assistant at it

Set `DUUX_API_BASE_URL` in the environment of the Home Assistant process, then restart it.
It is read once at start-up and replaces `https://v5.api.cloudgarden.nl`. Unset, nothing changes.

```bash
DUUX_API_BASE_URL=http://localhost:3000 hass -c config
```

For Home Assistant in Docker, add `-e DUUX_API_BASE_URL=http://host.docker.internal:3000`
(or the host's address). The compose file publishes the port on 127.0.0.1 only; use `go run .` or edit the port mapping if Home Assistant runs on another machine. Then add the Duux integration with any email and password.
Check it works: switch a device off in Home Assistant, then `curl localhost:3000/smarthome/sensors`
shows `"power": 0` for it.

## Fixtures

Built from the integration's own `fixtures/devices.json` (synthetic: ids `AA:00:00:00:00:NN`,
no real devices, emails or tokens). Duux does not publish its data, so values (temperatures,
humidity, timers, ...) are invented but follow the fields each platform reads. The original Bora
(`sensorTypeId` 52) and the Edge heater 2000 (`sensorTypeId` 33) are added here only; their fields are guesses (Bora: copied from the Bora 2024; Edge 2000: from the other Edge heaters).
Keep any new fixture free of personal data: this repository is public.

## Tests

`go test ./...`
