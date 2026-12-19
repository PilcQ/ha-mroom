"""Tests for the visit button and the last visit date."""

from __future__ import annotations

from homeassistant.core import HomeAssistant, State
from pytest_homeassistant_custom_component.common import (
    MockConfigEntry,
    mock_restore_cache,
)
from pytest_homeassistant_custom_component.test_util.aiohttp import AiohttpClientMocker

BUTTON = "button.m_room_i_visited_the_barber"
DATE = "date.m_room_last_visit"


async def test_button_sets_today(
    hass: HomeAssistant, setup_integration: MockConfigEntry
) -> None:
    """Pressing the button records today."""
    assert hass.states.get(DATE).state == "unknown"
    await hass.services.async_call(
        "button", "press", {"entity_id": BUTTON}, blocking=True
    )
    assert hass.states.get(DATE).state == "2026-12-19"

    await hass.services.async_call(
        "date", "set_value", {"entity_id": DATE, "date": "2026-11-01"}, blocking=True
    )
    assert hass.states.get(DATE).state == "2026-11-01"


async def test_restore(
    hass: HomeAssistant, config_entry: MockConfigEntry, mock_api: AiohttpClientMocker
) -> None:
    """The date survives a restart."""
    mock_restore_cache(hass, [State(DATE, "2026-11-14")])
    config_entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()
    assert hass.states.get(DATE).state == "2026-11-14"


async def test_restore_bad(
    hass: HomeAssistant, config_entry: MockConfigEntry, mock_api: AiohttpClientMocker
) -> None:
    """A broken saved value gives unknown."""
    mock_restore_cache(hass, [State(DATE, "unavailable")])
    config_entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()
    assert hass.states.get(DATE).state == "unknown"
