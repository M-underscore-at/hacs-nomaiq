"""The AY028MHU1 must not present humidity controls it doesn't have."""

import asyncio
from types import SimpleNamespace

from custom_components.nomaiq import humidifier, switch


def _setup(module):
    device = SimpleNamespace(
        serial_number="test",
        name="Ultrasonic Humidifier",
        device_model_number="AY028MHU1",
        oem_model_number="ultra-humidifier-dhp",
        properties_full={"power_switch": {"base_type": "boolean", "read_only": False}},
    )
    coordinator = SimpleNamespace(data=[device], mac_addresses={})
    added = []
    asyncio.run(
        module.async_setup_entry(
            None,
            SimpleNamespace(runtime_data=coordinator),
            lambda entities, **kwargs: added.extend(entities),
        )
    )
    return added


def test_no_humidifier_entity():
    assert _setup(humidifier) == []


def test_exactly_one_power_switch():
    added = _setup(switch)
    assert [type(entity).__name__ for entity in added] == ["NomaIQHumidifierPowerSwitch"]
