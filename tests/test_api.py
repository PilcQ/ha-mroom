"""Tests for the API parser."""

from __future__ import annotations

from datetime import date, datetime
import json

import pytest

from custom_components.mroom.api import MroomError, parse_shops
from custom_components.mroom.const import SHOP_TIME_ZONE

from .conftest import MIDDAY, load_fixture


def test_parse_midday() -> None:
    """The saved response becomes shops."""
    result = parse_shops(json.dumps(load_fixture(MIDDAY)))
    riihimaki = result[72]
    assert riihimaki.title == "Riihimäki, Keskuskatu"
    assert riihimaki.queue_state == "open"
    assert riihimaki.wait_time == 137
    assert riihimaki.clients_in_queue == 7
    assert riihimaki.clients_in_service == 2
    assert riihimaki.barbers == 2
    assert riihimaki.shortest_queue_barber
    # Riihimäki has no Thursday hours.
    assert riihimaki.hours_on(date(2026, 12, 17)) is None
    assert riihimaki.hours_on(date(2026, 12, 19)) == (
        datetime(2026, 12, 19, 9, 0, tzinfo=SHOP_TIME_ZONE),
        datetime(2026, 12, 19, 15, 0, tzinfo=SHOP_TIME_ZONE),
    )
    # Saturday 19:00, the next opening is Monday morning.
    assert riihimaki.next_opening(
        datetime(2026, 12, 19, 19, 0, tzinfo=SHOP_TIME_ZONE)
    ) == datetime(2026, 12, 21, 10, 0, tzinfo=SHOP_TIME_ZONE)


@pytest.mark.parametrize("text", ["not json", "{}", "[]", '[{"name": "x"}]'])
def test_parse_bad(text: str) -> None:
    """Broken responses raise MroomError."""
    with pytest.raises(MroomError):
        parse_shops(text)


def test_parse_odd_values() -> None:
    """Missing or odd fields give None, not invented values."""
    raw = [
        {
            "id": "5",
            "name": "Kaarina",
            "city": "Kaarina",
            "queue_info": {"clients_in_queue": "x"},
            "service_time_estimates": [],
            "shortest_queue": {"wait_time": 4, "barber": {"name": None}},
            "open_times": [{"weekday": "funday", "open": "x"}, "bad"],
            "location": {"latitude": "bad"},
        }
    ]
    shop = parse_shops(json.dumps(raw))[5]
    assert shop.title == "Kaarina"
    assert shop.clients_in_queue is None
    assert shop.wait_time == 4
    assert shop.shortest_queue_barber is None
    assert shop.open_times == []
    assert shop.latitude is None
    assert shop.next_opening(datetime(2026, 1, 1, tzinfo=SHOP_TIME_ZONE)) is None


@pytest.mark.parametrize(
    "broken",
    [
        {"queue_info": ["x"]},
        {"service_time_estimates": 5},
        {"shortest_queue": {"barber": "Name"}},
        {"location": "x"},
        {"open_times": 1},
    ],
)
def test_one_broken_shop_does_not_stop_the_others(broken: dict) -> None:
    """A shop in an unexpected format is skipped."""
    raw = [{"id": 1, "name": "Broken", **broken}, {"id": 2, "name": "Fine"}]
    assert list(parse_shops(json.dumps(raw))) == [2]


def test_hidden_test_shop() -> None:
    """M Room's own test shop in the city "M Company" is hidden."""
    shops = parse_shops(json.dumps(load_fixture(MIDDAY)))
    assert shops[70].hidden
    assert not shops[72].hidden
