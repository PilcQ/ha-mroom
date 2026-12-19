"""Tests for the automation blueprints."""

from __future__ import annotations

from pathlib import Path
import re

from freezegun.api import FrozenDateTimeFactory
from homeassistant.components.automation.config import AUTOMATION_BLUEPRINT_SCHEMA
from homeassistant.components.blueprint.models import Blueprint
from homeassistant.core import HomeAssistant
from homeassistant.setup import async_setup_component
from homeassistant.util import yaml as yaml_util
import pytest
from pytest_homeassistant_custom_component.common import (
    async_fire_time_changed,
    async_mock_service,
)

BLUEPRINTS = Path(__file__).parent.parent / "blueprints" / "automation" / "mroom"
DEVICE_ACTION = re.compile(
    r"^(?P<i> *)- domain: mobile_app\n(?P=i)  type: notify\n(?P=i)  device_id: !input notify_device\n"
    r"(?P<body>(?:(?P=i)  \S.*\n|(?P=i)   .*\n)*)",
    re.MULTILINE,
)
WAIT = "sensor.m_room_shortest_wait"
PERSON = "person.jukka"
LAST_VISIT = "date.m_room_last_visit"
BUTTON = "button.m_room_i_visited_the_barber"


def _phone_to_test_action(text: str) -> str:
    """Send the phone notification to test.notify instead."""

    def repl(match: re.Match) -> str:
        indent = match["i"]
        body = "".join(f"  {line}\n" for line in match["body"].splitlines())
        body = body.replace(f"{indent}    data:\n", f"{indent}    extra:\n")
        return f"{indent}- action: test.notify\n{indent}  data:\n{body}"

    new, count = DEVICE_ACTION.subn(repl, text)
    assert count == 1
    return new


@pytest.mark.parametrize(
    "path", sorted(BLUEPRINTS.glob("*.yaml")), ids=lambda p: p.name
)
def test_blueprint_is_valid(path: Path) -> None:
    """Each blueprint passes Home Assistant's schema and notifies a phone."""
    blueprint = Blueprint(
        yaml_util.load_yaml(path),
        expected_domain="automation",
        schema=AUTOMATION_BLUEPRINT_SCHEMA,
    )
    assert blueprint.metadata["author"] == "PilcQ"
    assert blueprint.metadata["source_url"].endswith(f"/mroom/{path.name}")
    _phone_to_test_action(path.read_text(encoding="utf-8"))


async def _setup(
    hass: HomeAssistant, name: str, inputs: dict, states: dict[str, tuple[str, dict]]
) -> list:
    """Install a blueprint with a test action instead of the phone notification."""
    text = _phone_to_test_action((BLUEPRINTS / name).read_text(encoding="utf-8"))
    target = Path(hass.config.path("blueprints/automation/mroom"))
    await hass.async_add_executor_job(lambda: target.mkdir(parents=True, exist_ok=True))
    await hass.async_add_executor_job((target / name).write_text, text, "utf-8")
    for entity_id, (state, attributes) in states.items():
        hass.states.async_set(entity_id, state, attributes)
    calls = async_mock_service(hass, "test", "notify")
    assert await async_setup_component(
        hass,
        "automation",
        {
            "automation": {
                "id": "test",
                "alias": "test",
                "use_blueprint": {
                    "path": f"mroom/{name}",
                    "input": {"notify_device": "abc123", **inputs},
                },
            }
        },
    )
    await hass.async_block_till_done()
    return calls


async def _stop(hass: HomeAssistant) -> None:
    """Turn the automations off, so nothing is left armed after the test."""
    await hass.services.async_call(
        "automation", "turn_off", {"entity_id": "all"}, blocking=True
    )
    await hass.async_block_till_done()


async def _wait_for(hass: HomeAssistant, freezer: FrozenDateTimeFactory, minutes=3):
    freezer.tick(minutes * 60)
    async_fire_time_changed(hass)
    await hass.async_block_till_done()


WAIT_ATTRS = {
    "shop": "Hyvinkää, Uudenmaankatu",
    "shop_id": 97,
    "unit_of_measurement": "min",
}
ZONES = {
    "zone.home": ("0", {"friendly_name": "Koti"}),
    "zone.work": ("0", {"friendly_name": "Työ"}),
}


async def test_no_queue_near(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """The wait drops below the limit while at home."""
    calls = await _setup(
        hass,
        "no_queue.yaml",
        {
            "wait_sensor": WAIT,
            "person": PERSON,
            "near_zones": ["zone.home"],
            "work_zone": "zone.work",
        },
        {**ZONES, WAIT: ("25", WAIT_ATTRS), PERSON: ("home", {})},
    )
    hass.states.async_set(WAIT, "7", WAIT_ATTRS)
    await _wait_for(hass, freezer)
    assert len(calls) == 1
    assert calls[0].data["title"] == "Nyt ei ole jonoa"
    assert calls[0].data["message"] == "Hyvinkää, Uudenmaankatu: odotus 7 min"
    assert calls[0].data["extra"]["url"] == "https://my.mroom.com/barbershop/97"

    # Quiet time: a second drop does not notify again.
    hass.states.async_set(WAIT, "30", WAIT_ATTRS)
    hass.states.async_set(WAIT, "5", WAIT_ATTRS)
    await _wait_for(hass, freezer)
    assert len(calls) == 1
    await _stop(hass)


async def test_no_queue_away_or_restart(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """Nothing when away, nor when the value returns after a restart."""
    calls = await _setup(
        hass,
        "no_queue.yaml",
        {"wait_sensor": WAIT, "person": PERSON, "near_zones": ["zone.home"]},
        {**ZONES, WAIT: ("25", WAIT_ATTRS), PERSON: ("not_home", {})},
    )
    hass.states.async_set(WAIT, "7", WAIT_ATTRS)
    await _wait_for(hass, freezer)
    assert calls == []

    hass.states.async_set(PERSON, "home", {})
    hass.states.async_set(WAIT, "unavailable", WAIT_ATTRS)
    hass.states.async_set(WAIT, "5", WAIT_ATTRS)
    await _wait_for(hass, freezer)
    assert calls == []
    await _stop(hass)


async def test_no_queue_leaving_work(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """Leaving work while the queue is short notifies, other moves do not."""
    calls = await _setup(
        hass,
        "no_queue.yaml",
        {"wait_sensor": WAIT, "person": PERSON, "work_zone": "zone.work"},
        {**ZONES, WAIT: ("6", WAIT_ATTRS), PERSON: ("Työ", {})},
    )
    hass.states.async_set(PERSON, "Työ", {"latitude": 1})
    await hass.async_block_till_done()
    assert calls == []
    hass.states.async_set(PERSON, "not_home", {})
    await hass.async_block_till_done()
    assert len(calls) == 1
    hass.states.async_set(PERSON, "home", {})
    await hass.async_block_till_done()
    assert len(calls) == 1
    await _stop(hass)


async def test_haircut_reminder(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """Reminds once a day after five weeks, and the button records the visit."""
    freezer.move_to("2026-12-19 10:00:00+00:00")
    calls = await _setup(
        hass,
        "haircut_reminder.yaml",
        {
            "last_visit": LAST_VISIT,
            "visited_button": BUTTON,
            "wait_sensor": WAIT,
        },
        {
            LAST_VISIT: ("2026-11-10", {}),
            WAIT: ("40", WAIT_ATTRS),
            BUTTON: ("unknown", {}),
        },
    )
    presses = async_mock_service(hass, "button", "press")
    hass.states.async_set(WAIT, "15", WAIT_ATTRS)
    await _wait_for(hass, freezer)
    assert len(calls) == 1
    assert calls[0].data["title"] == "Parturin aika"
    assert calls[0].data["message"] == (
        "Edellisestä käynnistä on 39 päivää. Hyvinkää, Uudenmaankatu: odotus 15 min."
    )
    action = calls[0].data["extra"]["actions"][0]["action"]
    assert action == "MROOM_VISITED_test"

    # Only once a day.
    hass.states.async_set(WAIT, "40", WAIT_ATTRS)
    hass.states.async_set(WAIT, "10", WAIT_ATTRS)
    await _wait_for(hass, freezer)
    assert len(calls) == 1

    # Another notification's button is ignored, ours presses the visit button.
    hass.bus.async_fire("mobile_app_notification_action", {"action": "OTHER"})
    await hass.async_block_till_done()
    assert presses == []
    hass.bus.async_fire("mobile_app_notification_action", {"action": action})
    await hass.async_block_till_done()
    assert len(presses) == 1
    assert presses[0].data["entity_id"] == [BUTTON]
    await _stop(hass)


async def test_haircut_reminder_not_yet(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """Nothing before the weeks have passed, outside the hours or without a date."""
    freezer.move_to("2026-12-19 10:00:00+00:00")
    calls = await _setup(
        hass,
        "haircut_reminder.yaml",
        {"last_visit": LAST_VISIT, "visited_button": BUTTON, "wait_sensor": WAIT},
        {LAST_VISIT: ("2026-12-01", {}), WAIT: ("40", WAIT_ATTRS)},
    )
    hass.states.async_set(WAIT, "5", WAIT_ATTRS)
    await _wait_for(hass, freezer)
    assert calls == []

    hass.states.async_set(LAST_VISIT, "unknown", {})
    hass.states.async_set(WAIT, "40", WAIT_ATTRS)
    hass.states.async_set(WAIT, "5", WAIT_ATTRS)
    await _wait_for(hass, freezer)
    assert calls == []

    # 21:00 in Helsinki is after the default 19:00.
    freezer.move_to("2026-12-19 19:00:00+00:00")
    hass.states.async_set(LAST_VISIT, "2026-10-01", {})
    hass.states.async_set(WAIT, "40", WAIT_ATTRS)
    hass.states.async_set(WAIT, "5", WAIT_ATTRS)
    await _wait_for(hass, freezer)
    assert calls == []
    await _stop(hass)


async def test_haircut_reminder_morning_check(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """The morning check notifies when the queue is already short."""
    freezer.move_to("2026-12-19 06:59:00+00:00")
    calls = await _setup(
        hass,
        "haircut_reminder.yaml",
        {"last_visit": LAST_VISIT, "visited_button": BUTTON, "wait_sensor": WAIT},
        {LAST_VISIT: ("2026-11-10", {}), WAIT: ("5", WAIT_ATTRS)},
    )
    freezer.move_to("2026-12-19 07:00:00+00:00")  # 09:00 in Helsinki
    async_fire_time_changed(hass)
    await hass.async_block_till_done()
    assert len(calls) == 1
    await _stop(hass)
