"""Tests for the sensors and binary sensors."""

from __future__ import annotations

import json

from freezegun.api import FrozenDateTimeFactory
from homeassistant.const import STATE_UNAVAILABLE, STATE_UNKNOWN
from homeassistant.core import HomeAssistant
from pytest_homeassistant_custom_component.common import (
    MockConfigEntry,
    async_fire_time_changed,
)
from pytest_homeassistant_custom_component.test_util.aiohttp import AiohttpClientMocker

from custom_components.mroom.const import (
    API_URL,
    UPDATE_INTERVAL_CLOSED,
    UPDATE_INTERVAL_OPEN,
)

from .conftest import CLOSING, MIDDAY, load_fixture

R = "m_room_riihimaki_keskuskatu"
H = "m_room_hyvinkaa_uudenmaankatu"


async def test_midday(hass: HomeAssistant, setup_integration: MockConfigEntry) -> None:
    """Shop sensors and the shortest queue at noon."""
    wait = hass.states.get(f"sensor.{R}_wait_time")
    assert wait.state == "137"
    assert wait.attributes["unit_of_measurement"] == "min"
    assert wait.attributes["join_url"] == "https://my.mroom.com/barbershop/72"
    assert wait.attributes["barber"]
    # Open now, so the next opening is Monday morning.
    assert wait.attributes["next_opening"] == "2026-12-21T10:00:00+02:00"
    assert hass.states.get(f"sensor.{R}_in_queue").state == "7"
    assert hass.states.get(f"sensor.{R}_being_served").state == "2"
    assert hass.states.get(f"sensor.{R}_barbers_working").state == "2"
    assert hass.states.get(f"sensor.{R}_queue").state == "open"
    assert (
        hass.states.get(f"sensor.{R}_opens_today").state == "2026-12-19T07:00:00+00:00"
    )
    assert (
        hass.states.get(f"sensor.{R}_closes_today").state == "2026-12-19T13:00:00+00:00"
    )
    assert hass.states.get(f"binary_sensor.{R}_open").state == "on"
    assert hass.states.get(f"binary_sensor.{R}_closing_soon").state == "off"
    assert hass.states.get(f"sensor.{H}_wait_time").state == "12"

    shortest = hass.states.get("sensor.m_room_shortest_queue")
    assert shortest.state == "Hyvinkää, Uudenmaankatu"
    assert shortest.attributes["wait_time"] == 12
    assert shortest.attributes["shop_id"] == 97
    assert hass.states.get("sensor.m_room_shortest_wait").state == "12"

    coordinator = setup_integration.runtime_data
    assert coordinator.update_interval == UPDATE_INTERVAL_OPEN


async def test_closing_time(
    hass: HomeAssistant,
    setup_integration: MockConfigEntry,
    aioclient_mock: AiohttpClientMocker,
    freezer: FrozenDateTimeFactory,
) -> None:
    """Near closing a full queue hides the misleading zero wait."""
    aioclient_mock.clear_requests()
    aioclient_mock.get(API_URL, text=json.dumps(load_fixture(CLOSING)))
    freezer.move_to("2026-12-19 14:40:00+00:00")
    async_fire_time_changed(hass)
    await hass.async_block_till_done(wait_background_tasks=True)

    # Riihimäki closed at 15:00, so its queue is closed to new customers.
    assert hass.states.get(f"sensor.{R}_queue").state == "full"
    assert hass.states.get(f"sensor.{R}_wait_time").state == STATE_UNKNOWN
    assert hass.states.get(f"binary_sensor.{R}_open").state == "off"
    # Hyvinkää closes at 17:00: open, closing soon, no queue.
    assert hass.states.get(f"sensor.{H}_wait_time").state == "0"
    assert hass.states.get(f"binary_sensor.{H}_closing_soon").state == "on"
    assert hass.states.get("sensor.m_room_shortest_queue").state == (
        "Hyvinkää, Uudenmaankatu"
    )


async def test_closed_slow_polling(
    hass: HomeAssistant,
    setup_integration: MockConfigEntry,
    aioclient_mock: AiohttpClientMocker,
    freezer: FrozenDateTimeFactory,
) -> None:
    """At night nothing is open, polling slows and the shortest is unknown."""
    night = load_fixture(CLOSING)
    for shop in night:
        shop["open"] = False
        shop["queue_state"] = "closed"
    aioclient_mock.clear_requests()
    aioclient_mock.get(API_URL, text=json.dumps(night))
    freezer.move_to("2026-12-19 22:30:00+00:00")
    async_fire_time_changed(hass)
    await hass.async_block_till_done(wait_background_tasks=True)

    assert hass.states.get("sensor.m_room_shortest_queue").state == STATE_UNKNOWN
    assert hass.states.get("sensor.m_room_shortest_wait").state == STATE_UNKNOWN
    assert hass.states.get(f"sensor.{R}_queue").state == "closed"
    # Sunday: Riihimäki is closed all day.
    assert hass.states.get(f"sensor.{R}_opens_today").state == STATE_UNKNOWN
    assert setup_integration.runtime_data.update_interval == UPDATE_INTERVAL_CLOSED
    wait = hass.states.get(f"sensor.{R}_wait_time")
    assert wait.attributes["next_opening"] == "2026-12-21T10:00:00+02:00"


async def test_update_failed(
    hass: HomeAssistant,
    setup_integration: MockConfigEntry,
    aioclient_mock: AiohttpClientMocker,
    freezer: FrozenDateTimeFactory,
) -> None:
    """A failed update makes the entities unavailable."""
    aioclient_mock.clear_requests()
    aioclient_mock.get(API_URL, status=503)
    freezer.tick(UPDATE_INTERVAL_OPEN)
    async_fire_time_changed(hass)
    await hass.async_block_till_done(wait_background_tasks=True)
    assert hass.states.get(f"sensor.{R}_wait_time").state == STATE_UNAVAILABLE


async def test_shop_missing(
    hass: HomeAssistant,
    setup_integration: MockConfigEntry,
    aioclient_mock: AiohttpClientMocker,
    freezer: FrozenDateTimeFactory,
) -> None:
    """A shop missing from the response is unavailable."""
    data = [shop for shop in load_fixture(CLOSING) if shop["id"] != 72]
    aioclient_mock.clear_requests()
    aioclient_mock.get(API_URL, text=json.dumps(data))
    freezer.tick(UPDATE_INTERVAL_OPEN)
    async_fire_time_changed(hass)
    await hass.async_block_till_done(wait_background_tasks=True)
    assert hass.states.get(f"sensor.{R}_wait_time").state == STATE_UNAVAILABLE
    assert hass.states.get(f"binary_sensor.{R}_open").state == STATE_UNAVAILABLE
    assert hass.states.get(f"sensor.{H}_wait_time").state == "0"


async def test_queue_open_before_doors(
    hass: HomeAssistant,
    setup_integration: MockConfigEntry,
    aioclient_mock: AiohttpClientMocker,
    freezer: FrozenDateTimeFactory,
) -> None:
    """Before opening the queue can read open with a wait: hide it until the doors open."""
    morning = load_fixture(MIDDAY)
    for shop in morning:
        if shop["id"] == 97:
            shop["open"] = False
    aioclient_mock.clear_requests()
    aioclient_mock.get(API_URL, text=json.dumps(morning))
    freezer.move_to("2026-12-19 10:05:00+00:00")
    async_fire_time_changed(hass)
    await hass.async_block_till_done(wait_background_tasks=True)

    assert hass.states.get(f"sensor.{H}_queue").state == "open"
    assert hass.states.get(f"binary_sensor.{H}_open").state == "off"
    assert hass.states.get(f"sensor.{H}_wait_time").state == STATE_UNKNOWN
    assert hass.states.get(f"sensor.{H}_wait_time").attributes["barber"] is None
    assert hass.states.get("sensor.m_room_shortest_queue").state == (
        "Riihimäki, Keskuskatu"
    )
