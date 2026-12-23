# CLAUDE.md

A Home Assistant custom integration (`custom_components/duux`) for Duux devices, using Duux's cloud API.

## Run and test

```bash
python3.14 -m venv .venv && . .venv/bin/activate
pip install -r tests/requirements.txt
pytest -q
```

Lint and format with ruff (config in `pyproject.toml`, also run by pre-commit and the Lint CI job):

```bash
ruff check --fix . && ruff format .
```

**`pytest -q` and `ruff check .` must pass.** CI runs it with coverage on Python 3.14, and also runs HACS, hassfest and commit lint.

## Rules

- This repository is public. Never commit credentials, tokens, device IDs, MAC addresses or other personal data, including in fixtures.
- Never push to `master`; only a human merges.
- Commit messages are [Conventional Commits](https://www.conventionalcommits.org). semantic-release reads them to choose the version (`release.config.js`), so don't bump `manifest.json` or edit `CHANGELOG.md` by hand.
- Pushing to `master`, `beta`, `alpha` or `pre-*` publishes a release (a prerelease for the last three). Only `master`/`main` commit `CHANGELOG.md` and `manifest.json` back; prereleases stamp the version into `duux.zip` only.
- Fork pull requests are retargeted to a `pre-<PR number>` branch (`.github/workflows/redirect-fork-pr.yml`).
- Leave `[skip ci]` on release commits and keep it out of squash-merge messages: see `docs/adr/0001-keep-skip-ci-on-release-commits.md`.

## Where to look

- `README.md`: supported devices, setup, troubleshooting
- `tests/README.md`: test design, fakes, fixtures and version pins
- `CONTRIBUTING.md`: contribution process and code style (its manual version bump step is out of date)
- `mock-server/README.md`: fake Duux cloud (Go, Docker) for testing without a device; `DUUX_API_BASE_URL` points the integration at it
- `docs/adr/`: recorded decisions
- The GitHub wiki: debugging, sensor data and adding a device
