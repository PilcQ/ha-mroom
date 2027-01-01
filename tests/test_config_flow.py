"""Tests for the config flow."""

from __future__ import annotations

import json

from homeassistant.config_entries import SOURCE_USER
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.helpers import device_registry as dr, entity_registry as er
from pytest_homeassistant_custom_component.common import MockConfigEntry
from pytest_homeassistant_custom_component.test_util.aiohttp import AiohttpClientMocker

from custom_components.mroom.const import API_URL, CONF_SHOPS, DOMAIN

from .conftest import MIDDAY, load_fixture


async def test_user_flow(hass: HomeAssistant, mock_api: AiohttpClientMocker) -> None:
    """Choosing shops creates the entry."""
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": SOURCE_USER}
    )
    assert result["type"] is FlowResultType.FORM
    options = result["data_schema"].schema[CONF_SHOPS].config["options"]
    # M Room's test shop (city "M Company") is left out.
    assert [option["label"] for option in options] == [
        "Hyvinkää, Uudenmaankatu",
        "Riihimäki, Keskuskatu",
        "Tampere, Hervanta",
    ]

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_SHOPS: []}
    )
    assert result["errors"] == {CONF_SHOPS: "no_shops"}

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_SHOPS: ["72", "97"]}
    )
    await hass.async_block_till_done()
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["data"] == {
        CONF_SHOPS: {"72": "Riihimäki, Keskuskatu", "97": "Hyvinkää, Uudenmaankatu"}
    }


async def test_user_flow_cannot_connect(
    hass: HomeAssistant, aioclient_mock: AiohttpClientMocker
) -> None:
    """A failing API aborts the flow."""
    aioclient_mock.get(API_URL, status=500)
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": SOURCE_USER}
    )
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "cannot_connect"


async def test_user_flow_unknown(
    hass: HomeAssistant, aioclient_mock: AiohttpClientMocker
) -> None:
    """An unexpected error aborts the flow."""
    aioclient_mock.get(API_URL, exc=ValueError("boom"))
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": SOURCE_USER}
    )
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "unknown"


async def test_single_instance(
    hass: HomeAssistant, setup_integration: MockConfigEntry
) -> None:
    """Only one entry is allowed."""
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": SOURCE_USER}
    )
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "single_instance_allowed"


async def test_reconfigure(
    hass: HomeAssistant,
    setup_integration: MockConfigEntry,
    entity_registry: er.EntityRegistry,
    device_registry: dr.DeviceRegistry,
) -> None:
    """Changing shops keeps kept entities and removes the others."""
    entry = setup_integration
    kept = entity_registry.async_get_entity_id("sensor", DOMAIN, "97_wait_time")
    assert entity_registry.async_get_entity_id("sensor", DOMAIN, "72_wait_time")

    result = await entry.start_reconfigure_flow(hass)
    assert result["type"] is FlowResultType.FORM
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_SHOPS: ["97", "9"]}
    )
    await hass.async_block_till_done()
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "reconfigure_successful"
    assert entry.data[CONF_SHOPS] == {
        "97": "Hyvinkää, Uudenmaankatu",
        "9": "Tampere, Hervanta",
    }
    assert entity_registry.async_get_entity_id("sensor", DOMAIN, "97_wait_time") == kept
    assert entity_registry.async_get_entity_id("sensor", DOMAIN, "9_wait_time")
    identifiers = {
        identifier
        for device in dr.async_entries_for_config_entry(device_registry, entry.entry_id)
        for _, identifier in device.identifiers
    }
    assert identifiers == {entry.entry_id, "97", "9"}
    assert entity_registry.async_get_entity_id("sensor", DOMAIN, "72_wait_time") is None
    assert hass.states.get("sensor.m_room_tampere_hervanta_wait_time")


async def test_reconfigure_keeps_a_shop_missing_from_the_response(
    hass: HomeAssistant,
    setup_integration: MockConfigEntry,
    aioclient_mock: AiohttpClientMocker,
) -> None:
    """A chosen shop that the API leaves out does not block the form."""
    entry = setup_integration
    aioclient_mock.clear_requests()
    shops = [shop for shop in load_fixture(MIDDAY) if int(shop["id"]) != 72]
    aioclient_mock.get(API_URL, text=json.dumps(shops))
    result = await entry.start_reconfigure_flow(hass)
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_SHOPS: ["72", "97"]}
    )
    await hass.async_block_till_done()
    assert result["reason"] == "reconfigure_successful"
    assert entry.data[CONF_SHOPS] == {
        "72": "Riihimäki, Keskuskatu",
        "97": "Hyvinkää, Uudenmaankatu",
    }
