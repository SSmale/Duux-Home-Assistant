"""The short device list in README.md must match the per-device sections."""

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("device_list", ROOT / "scripts" / "device_list.py")
device_list = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(device_list)


def test_readme_device_list_is_current():
    text = (ROOT / "README.md").read_text()
    assert device_list.render(text) == text, "run scripts/device_list.py"


def test_build_list_groups_devices_by_category():
    text = "\n## Supported Devices\n\n### Fans\n\n#### Duux A\n\n### All Devices\n\n#### Duux Z\n\n## Next\n"
    assert device_list.build_list(text) == "- Fans\n  - A"
