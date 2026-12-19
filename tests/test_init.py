"""Tests for setup, unload and diagnostics."""

from __future__ import annotations

import json

from homeassistant.config_entries import ConfigEntryState
from homeassistant.core import HomeAssistant
from pytest_homeassistant_custom_component.common import MockConfigEntry
from pytest_homeassistant_custom_component.test_util.aiohttp import AiohttpClientMocker
from pytest_homeassistant_custom_component.typing import ClientSessionGenerator

from custom_components.mroom.const import API_URL, CARD_URL
from custom_components.mroom.diagnostics import async_get_config_entry_diagnostics


async def test_setup_unload(
    hass: HomeAssistant, setup_integration: MockConfigEntry
) -> None:
    """The entry loads and unloads."""
    assert setup_integration.state is ConfigEntryState.LOADED
    assert await hass.config_entries.async_unload(setup_integration.entry_id)
    assert setup_integration.state is ConfigEntryState.NOT_LOADED


async def test_setup_retry(
    hass: HomeAssistant,
    config_entry: MockConfigEntry,
    aioclient_mock: AiohttpClientMocker,
) -> None:
    """A failing first update retries later."""
    aioclient_mock.get(API_URL, text="<html>")
    config_entry.add_to_hass(hass)
    await hass.config_entries.async_setup(config_entry.entry_id)
    assert config_entry.state is ConfigEntryState.SETUP_RETRY


async def test_setup_timeout(
    hass: HomeAssistant,
    config_entry: MockConfigEntry,
    aioclient_mock: AiohttpClientMocker,
) -> None:
    """A timeout retries later."""
    aioclient_mock.get(API_URL, exc=TimeoutError())
    config_entry.add_to_hass(hass)
    await hass.config_entries.async_setup(config_entry.entry_id)
    assert config_entry.state is ConfigEntryState.SETUP_RETRY


async def test_diagnostics(
    hass: HomeAssistant, setup_integration: MockConfigEntry
) -> None:
    """Diagnostics leave out which shops were chosen."""
    result = await async_get_config_entry_diagnostics(hass, setup_integration)
    text = json.dumps(result, ensure_ascii=False)
    for secret in ("Riihimäki", "Hyvinkää", "Keskuskatu", "60.7", "24.7", '"72"', "97"):
        assert secret not in text
    assert result["chosen_shops"] == 2
    assert result["shops"][0]["queue_state"] == "open"
    assert result["has_shortest"] is True


async def test_card_is_served(
    hass: HomeAssistant,
    setup_integration: MockConfigEntry,
    hass_client: ClientSessionGenerator,
) -> None:
    """The bundled dashboard card is served."""
    client = await hass_client()
    response = await client.get(CARD_URL)
    assert response.status == 200
    assert "mroom-card" in await response.text()
