"""Fixtures for M Room tests."""

from __future__ import annotations

import asyncio
import json
from pathlib import Path
from typing import Any
from unittest.mock import patch

from homeassistant.core import HomeAssistant
import pytest
from pytest_homeassistant_custom_component.common import MockConfigEntry
from pytest_homeassistant_custom_component.test_util.aiohttp import (
    AiohttpClientMocker,
    AiohttpClientMockResponse,
)

from custom_components.mroom import api
from custom_components.mroom.const import API_URL, CONF_SHOPS, DOMAIN

FIXTURES = Path(__file__).parent / "fixtures"
MIDDAY = "pobs_2026-12-19_1200.json"
CLOSING = "pobs_2026-12-19_1640.json"
SHOPS = {"72": "Riihimäki, Keskuskatu", "97": "Hyvinkää, Uudenmaankatu"}


def load_fixture(name: str) -> list[dict[str, Any]]:
    """Load a JSON fixture."""
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations: None) -> None:
    """Enable custom integrations."""


@pytest.fixture(autouse=True)
def frozen_time(freezer) -> None:
    """Run tests on Saturday 19 December 2026 at noon in Helsinki."""
    freezer.move_to("2026-12-19 10:00:00+00:00")


@pytest.fixture(autouse=True)
async def helsinki_time_zone(hass: HomeAssistant) -> None:
    """Use the Finnish time zone."""
    await hass.config.async_set_time_zone("Europe/Helsinki")


@pytest.fixture(autouse=True)
def no_decoding_in_event_loop(monkeypatch: pytest.MonkeyPatch) -> None:
    """Fail if a response is decoded in the event loop."""

    async def fail(*args: Any, **kwargs: Any) -> None:
        raise AssertionError("Read bytes and decode them in the executor")

    monkeypatch.setattr(AiohttpClientMockResponse, "text", fail)
    monkeypatch.setattr(AiohttpClientMockResponse, "json", fail)


@pytest.fixture(autouse=True)
def parsers_off_event_loop():
    """Fail if a parser runs in the event loop."""
    parsers = ["parse_shops"]
    originals = {name: getattr(api, name) for name in parsers}

    def guard(name):
        def wrapper(*args, **kwargs):
            try:
                asyncio.get_running_loop()
            except RuntimeError:
                return originals[name](*args, **kwargs)
            raise AssertionError(f"{name} ran in the event loop")

        return wrapper

    with patch.multiple(api, **{name: guard(name) for name in parsers}):
        yield


@pytest.fixture
def mock_api(aioclient_mock: AiohttpClientMocker) -> AiohttpClientMocker:
    """Answer with the midday sample."""
    aioclient_mock.get(API_URL, text=json.dumps(load_fixture(MIDDAY)))
    return aioclient_mock


@pytest.fixture
def config_entry() -> MockConfigEntry:
    """Return a config entry following Riihimäki and Hyvinkää."""
    return MockConfigEntry(
        domain=DOMAIN, title="M Room", data={CONF_SHOPS: dict(SHOPS)}
    )


@pytest.fixture
async def setup_integration(
    hass: HomeAssistant, config_entry: MockConfigEntry, mock_api: AiohttpClientMocker
) -> MockConfigEntry:
    """Set up the integration."""
    config_entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()
    return config_entry
