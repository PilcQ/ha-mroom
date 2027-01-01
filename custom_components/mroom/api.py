"""Client for the public M Room queue API."""

from __future__ import annotations

import asyncio
from dataclasses import dataclass, field
from datetime import date, datetime, time, timedelta
import json
import logging
from typing import Any

import aiohttp
from homeassistant.core import HomeAssistant

from .const import API_TIMEOUT, API_URL, HIDDEN_CITIES, SHOP_TIME_ZONE

_LOGGER = logging.getLogger(__name__)

WEEKDAYS = (
    "monday",
    "tuesday",
    "wednesday",
    "thursday",
    "friday",
    "saturday",
    "sunday",
)


class MroomError(Exception):
    """The queue data could not be fetched or read."""


@dataclass(slots=True, frozen=True)
class OpenTime:
    """Opening hours of one weekday, in Finnish local time."""

    weekday: int
    opens: time
    closes: time


@dataclass(slots=True)
class Shop:
    """One M Room barbershop and its queue."""

    id: int
    name: str
    city: str
    address: str
    latitude: float | None
    longitude: float | None
    open: bool
    closing_soon: bool
    queue_state: str | None
    clients_in_queue: int | None
    clients_in_service: int | None
    barbers: int | None
    wait_time: int | None
    shortest_queue_barber: str | None
    open_times: list[OpenTime] = field(default_factory=list)

    @property
    def title(self) -> str:
        """Return the name shown to the user, such as "Riihimäki, Keskuskatu"."""
        if not self.name or self.name == self.city:
            return self.city or self.name
        return f"{self.city}, {self.name}"

    @property
    def hidden(self) -> bool:
        """Return True for M Room's own test shops, which customers never visit."""
        return self.city.strip().lower() in HIDDEN_CITIES

    def hours_on(self, day: date) -> tuple[datetime, datetime] | None:
        """Return the opening and closing time on a date, or None if closed."""
        for item in self.open_times:
            if item.weekday == day.weekday():
                return (
                    datetime.combine(day, item.opens, SHOP_TIME_ZONE),
                    datetime.combine(day, item.closes, SHOP_TIME_ZONE),
                )
        return None

    def next_opening(self, now: datetime) -> datetime | None:
        """Return the next opening time after now, within a week."""
        local = now.astimezone(SHOP_TIME_ZONE)
        for offset in range(8):
            hours = self.hours_on(local.date() + timedelta(days=offset))
            if hours and hours[0] > now:
                return hours[0]
        return None


def _int(value: Any) -> int | None:
    """Return an int from a number or a numeric string."""
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _float(value: Any) -> float | None:
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _time(value: Any) -> time | None:
    try:
        return time.fromisoformat(str(value))
    except ValueError:
        return None


def _open_times(items: Any) -> list[OpenTime]:
    result: list[OpenTime] = []
    for item in items or []:
        if not isinstance(item, dict):
            continue
        weekday = str(item.get("weekday", "")).lower()
        opens, closes = _time(item.get("open")), _time(item.get("close"))
        if weekday in WEEKDAYS and opens and closes:
            result.append(OpenTime(WEEKDAYS.index(weekday), opens, closes))
    return result


def parse_shop(raw: dict[str, Any]) -> Shop:
    """Turn one shop of the API response into a Shop."""
    queue = raw.get("queue_info") or {}
    estimates = raw.get("service_time_estimates") or []
    wait_times = [
        value
        for item in estimates
        if isinstance(item, dict) and (value := _int(item.get("wait_time"))) is not None
    ]
    shortest = raw.get("shortest_queue") or {}
    barber = (shortest.get("barber") or {}).get("name") or None
    location = raw.get("location") or {}
    return Shop(
        id=int(raw["id"]),
        name=str(raw.get("name") or "").strip(),
        city=str(raw.get("city") or "").strip(),
        address=str(raw.get("address") or "").strip(),
        latitude=_float(location.get("latitude")),
        longitude=_float(location.get("longitude")),
        open=bool(raw.get("open")),
        closing_soon=bool(raw.get("closing_soon")),
        queue_state=raw.get("queue_state") or None,
        clients_in_queue=_int(queue.get("clients_in_queue")),
        clients_in_service=_int(queue.get("clients_in_service")),
        barbers=_int(queue.get("queue_employees")),
        wait_time=min(wait_times) if wait_times else _int(shortest.get("wait_time")),
        shortest_queue_barber=barber,
        open_times=_open_times(raw.get("open_times")),
    )


def parse_shops(body: bytes | str) -> dict[int, Shop]:
    """Decode and parse the whole API response. Runs in the executor."""
    try:
        data = json.loads(body)
    except ValueError as err:
        raise MroomError("The response is not JSON") from err
    if not isinstance(data, list):
        raise MroomError("Unexpected response format")
    shops: dict[int, Shop] = {}
    for raw in data:
        if isinstance(raw, dict) and _int(raw.get("id")) is not None:
            try:
                shop = parse_shop(raw)
            except (AttributeError, TypeError, ValueError) as err:
                # One broken shop must not stop the others from updating.
                _LOGGER.debug("Skipped a shop: %s", type(err).__name__)
                continue
            shops[shop.id] = shop
    if not shops:
        raise MroomError("The response has no shops")
    return shops


class MroomApi:
    """Fetch all M Room shops with one request."""

    def __init__(self, hass: HomeAssistant, session: aiohttp.ClientSession) -> None:
        """Initialize the client."""
        self._hass = hass
        self._session = session

    async def async_get_shops(self, timeout: float = API_TIMEOUT) -> dict[int, Shop]:
        """Return every shop by its id, or raise MroomError within the timeout."""
        try:
            async with asyncio.timeout(timeout):
                response = await self._session.get(
                    API_URL, headers={"Accept": "application/json"}
                )
                response.raise_for_status()
                body = await response.read()
        except TimeoutError as err:
            raise MroomError("Timed out") from err
        except aiohttp.ClientError as err:
            raise MroomError(f"Request failed: {type(err).__name__}") from err
        return await self._hass.async_add_executor_job(parse_shops, body)
