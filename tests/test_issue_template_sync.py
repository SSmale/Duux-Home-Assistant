"""Keep the "device not supported" repair link and the GitHub issue template in sync.

The repair in ``custom_components/duux/__init__.py`` opens
``issues/new?template=device_not_supported.yaml`` and prefills fields by query
parameter. Those parameters must match the field ``id``s in the template, or the
form opens unfilled.
"""

import re
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import yaml

ROOT = Path(__file__).resolve().parent.parent
INIT = ROOT / "custom_components" / "duux" / "__init__.py"
TEMPLATE_DIR = ROOT / ".github" / "ISSUE_TEMPLATE"

# GitHub's own query parameters, not template fields.
GITHUB_PARAMS = {"template", "title"}


def _learn_more_url() -> str:
    match = re.search(r'learn_more_url=f?"([^"]*issues/new[^"]*)"', INIT.read_text())
    assert match, "learn_more_url not found in custom_components/duux/__init__.py"
    return match.group(1)


def _prefilled_params() -> set[str]:
    return set(parse_qs(urlparse(_learn_more_url()).query)) - GITHUB_PARAMS


def _template_name() -> str:
    return parse_qs(urlparse(_learn_more_url()).query)["template"][0]


def _template_field_ids() -> set[str]:
    template = yaml.safe_load((TEMPLATE_DIR / _template_name()).read_text())
    return {item["id"] for item in template["body"] if "id" in item}


def test_template_file_exists():
    assert (TEMPLATE_DIR / _template_name()).is_file()


def test_every_prefilled_param_is_a_template_field():
    missing = _prefilled_params() - _template_field_ids()
    assert not missing, f"repair link params not in the issue template: {missing}"


def test_every_template_field_is_prefilled_except_free_text():
    # help_test is a checkbox the reporter fills in themselves.
    unfilled = _template_field_ids() - _prefilled_params() - {"help_test"}
    assert not unfilled, (
        f"issue template fields the repair link never fills: {unfilled}"
    )
