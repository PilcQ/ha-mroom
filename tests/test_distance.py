"""Tests for the distance to each shop."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntryState
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.util.unit_system import US_CUSTOMARY_SYSTEM
import pytest
from pytest_homeassistant_custom_component.common import MockConfigEntry
from pytest_homeassistant_custom_component.test_util.aiohttp import AiohttpClientMocker

from custom_components.mroom.const import CONF_DISTANCE_FROM

RIIHIMAKI = "sensor.m_room_riihimaki_keskuskatu_distance"
HYVINKAA = "sensor.m_room_hyvinkaa_uudenmaankatu_distance"


@pytest.fixture(autouse=True)
def home_in_riihimaki(hass: HomeAssistant) -> None:
    """Put home about 300 m from the Riihimäki shop."""
    hass.config.latitude = 60.7376
    hass.config.longitude = 24.7790


async def _setup(hass: HomeAssistant, entry: MockConfigEntry) -> None:
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()


async def test_distance_from_home(
    hass: HomeAssistant, setup_integration: MockConfigEntry
) -> None:
    """Distance is measured from home by default, in kilometres."""
    state = hass.states.get(RIIHIMAKI)
    assert state.attributes["unit_of_measurement"] == "km"
    assert state.attributes["measured_from"] == "zone.home"
    assert 0.1 < float(state.state) < 0.6
    assert 12 < float(hass.states.get(HYVINKAA).state) < 14


async def test_distance_follows_unit_system(
    hass: HomeAssistant,
    config_entry: MockConfigEntry,
    mock_api: AiohttpClientMocker,
) -> None:
    """Imperial users see miles."""
    hass.config.units = US_CUSTOMARY_SYSTEM
    await _setup(hass, config_entry)
    state = hass.states.get(HYVINKAA)
    assert state.attributes["unit_of_measurement"] == "mi"
    assert 7.5 < float(state.state) < 8.7


async def test_distance_from_person(
    hass: HomeAssistant,
    config_entry: MockConfigEntry,
    mock_api: AiohttpClientMocker,
) -> None:
    """A chosen person is followed as they move; home is used without a location."""
    entry = MockConfigEntry(
        domain=config_entry.domain,
        title=config_entry.title,
        data=dict(config_entry.data),
        options={CONF_DISTANCE_FROM: "person.jukka"},
    )
    hass.states.async_set("person.jukka", "unknown")
    await _setup(hass, entry)

    # No location yet: fall back to home.
    state = hass.states.get(HYVINKAA)
    assert state.attributes["measured_from"] == "zone.home"
    assert 12 < float(state.state) < 14

    # Standing next to the Hyvinkää shop.
    hass.states.async_set(
        "person.jukka",
        "not_home",
        {"latitude": 60.6290, "longitude": 24.8560},
    )
    await hass.async_block_till_done()
    state = hass.states.get(HYVINKAA)
    assert state.attributes["measured_from"] == "person.jukka"
    assert float(state.state) < 0.2

    # At a zone without own coordinates: the zone's location is used.
    hass.states.async_set("zone.work", "0", {"latitude": 60.7385, "longitude": 24.7734})
    hass.states.async_set("person.jukka", "work")
    await hass.async_block_till_done()
    state = hass.states.get(RIIHIMAKI)
    assert state.attributes["measured_from"] == "person.jukka"
    assert float(state.state) < 0.1

    # Location lost again: back to home.
    hass.states.async_set("person.jukka", "unavailable")
    await hass.async_block_till_done()
    assert hass.states.get(RIIHIMAKI).attributes["measured_from"] == "zone.home"


async def test_options_flow(
    hass: HomeAssistant, setup_integration: MockConfigEntry
) -> None:
    """The options flow changes where the distance is measured from."""
    entry = setup_integration
    hass.states.async_set(
        "person.jukka", "not_home", {"latitude": 60.6290, "longitude": 24.8560}
    )
    result = await hass.config_entries.options.async_init(entry.entry_id)
    assert result["type"] is FlowResultType.FORM
    result = await hass.config_entries.options.async_configure(
        result["flow_id"], {CONF_DISTANCE_FROM: "person.jukka"}
    )
    await hass.async_block_till_done()
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert entry.options[CONF_DISTANCE_FROM] == "person.jukka"
    assert entry.state is ConfigEntryState.LOADED
    state = hass.states.get(HYVINKAA)
    assert state.attributes["measured_from"] == "person.jukka"
    assert float(state.state) < 0.2
