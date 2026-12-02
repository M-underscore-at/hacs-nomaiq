"""AY028MHU1 humidifier mappings, checked against a real device capture."""

import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from custom_components.nomaiq.device import is_dehumidifier, is_humidifier
from custom_components.nomaiq.select import HUMIDIFIER_SELECTS

FIXTURE = json.loads(
    (Path(__file__).parent / "fixtures" / "ay028mhu1_properties.json").read_text()
)
SELECTS = {name: (base_type, label, values) for name, base_type, label, values in HUMIDIFIER_SELECTS}


def test_capture_is_recognised_as_humidifier():
    device = SimpleNamespace(
        device_model_number=FIXTURE["model_number"],
        oem_model_number=FIXTURE["oem_model"],
    )
    assert is_humidifier(device)
    assert not is_dehumidifier(device)


@pytest.mark.parametrize("name", list(SELECTS))
def test_select_property_is_writable_and_typed_like_the_device(name):
    base_type, _, _ = SELECTS[name]
    prop = FIXTURE["properties"][name]
    assert prop["base_type"] == base_type
    assert not prop["read_only"]


@pytest.mark.parametrize("name", list(SELECTS))
def test_option_values_are_unique(name):
    values = list(SELECTS[name][2].values())
    assert len(values) == len(set(values))


def test_timer_matches_captured_app_states():
    options = SELECTS["timer_setting"][2]
    assert options == {"Off": 0, "2 hours": 1, "4 hours": 2, "8 hours": 4}
    assert set(options.values()) == {int(raw) for raw in FIXTURE["timer_captures"]}


def test_mist_output_and_temperature_values():
    assert SELECTS["vapour_setting"][2] == {"Low": 1, "Medium": 3, "High": 7}
    assert SELECTS["mist_setting"][2] == {"Cool": 1, "Warm": 2}
