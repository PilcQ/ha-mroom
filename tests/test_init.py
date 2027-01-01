"""Tests for setup, unload and diagnostics."""

from __future__ import annotations

import asyncio
import json

from freezegun.api import FrozenDateTimeFactory
from homeassistant.config_entries import ConfigEntryState
from homeassistant.const import STATE_UNAVAILABLE
from homeassistant.core import CoreState, HomeAssistant
import pytest
from pytest_homeassistant_custom_component.common import (
    MockConfigEntry,
    async_fire_time_changed,
)
from pytest_homeassistant_custom_component.test_util.aiohttp import AiohttpClientMocker
from pytest_homeassistant_custom_component.typing import ClientSessionGenerator

from custom_components.mroom.const import API_URL, CARD_URL
from custom_components.mroom.diagnostics import async_get_config_entry_diagnostics

from .conftest import MIDDAY, load_fixture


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


class SilentServer:
    """A server that accepts the request but does not answer."""

    def __init__(self, freezer: FrozenDateTimeFactory, seconds: float) -> None:
        """Let this many seconds pass without an answer."""
        self._freezer = freezer
        self._seconds = seconds
        self.given_up = False

    async def __call__(self, *args: object) -> None:
        """Move the clock and see if the integration stops waiting."""
        self._freezer.tick(self._seconds)
        try:
            for _ in range(10):
                await asyncio.sleep(0)
        except asyncio.CancelledError:
            self.given_up = True
            raise


@pytest.mark.parametrize(
    ("state", "seconds"),
    [
        (CoreState.not_running, 10.5),
        (CoreState.starting, 10.5),
        (CoreState.running, 20.5),
    ],
)
async def test_silent_server_at_setup(
    hass: HomeAssistant,
    config_entry: MockConfigEntry,
    aioclient_mock: AiohttpClientMocker,
    freezer: FrozenDateTimeFactory,
    state: CoreState,
    seconds: float,
) -> None:
    """A server that never answers is given up on, sooner during startup."""
    server = SilentServer(freezer, seconds)
    aioclient_mock.get(API_URL, side_effect=server)
    hass.set_state(state)
    config_entry.add_to_hass(hass)
    await hass.config_entries.async_setup(config_entry.entry_id)
    assert server.given_up
    assert config_entry.state is ConfigEntryState.SETUP_RETRY


async def test_silent_server_then_recovery(
    hass: HomeAssistant,
    setup_integration: MockConfigEntry,
    aioclient_mock: AiohttpClientMocker,
    freezer: FrozenDateTimeFactory,
) -> None:
    """Sensors turn unavailable while the server hangs and come back by themselves."""
    sensor = "sensor.m_room_riihimaki_keskuskatu_wait_time"
    server = SilentServer(freezer, 20.5)
    aioclient_mock.clear_requests()
    aioclient_mock.get(API_URL, side_effect=server)
    freezer.tick(61)
    async_fire_time_changed(hass)
    await hass.async_block_till_done(wait_background_tasks=True)
    assert server.given_up
    assert hass.states.get(sensor).state == STATE_UNAVAILABLE

    aioclient_mock.clear_requests()
    aioclient_mock.get(API_URL, text=json.dumps(load_fixture(MIDDAY)))
    freezer.tick(61)
    async_fire_time_changed(hass)
    await hass.async_block_till_done(wait_background_tasks=True)
    assert hass.states.get(sensor).state == "137"
