"""Data update coordinator for the M Room integration."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
import logging

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import CoreState, HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from homeassistant.util import dt as dt_util

from .api import MroomApi, MroomError, Shop
from .const import (
    API_TIMEOUT,
    CLOSING_SOON,
    CONF_SHOPS,
    DOMAIN,
    OPENING_SOON,
    QUEUE_OPEN,
    SHOP_TIME_ZONE,
    STARTUP_TIMEOUT,
    UPDATE_INTERVAL_CLOSED,
    UPDATE_INTERVAL_OPEN,
)

_LOGGER = logging.getLogger(__name__)

type MroomConfigEntry = ConfigEntry[MroomCoordinator]


@dataclass(slots=True)
class MroomData:
    """The chosen shops and the shortest queue among them."""

    shops: dict[int, Shop]
    shortest: Shop | None


def shop_ids(entry: ConfigEntry) -> list[int]:
    """Return the chosen shop ids."""
    return [int(shop_id) for shop_id in entry.data.get(CONF_SHOPS, {})]


def is_closing_soon(shop: Shop, now: datetime) -> bool:
    """Return True when an open shop closes within CLOSING_SOON."""
    if not shop.open:
        return False
    if shop.closing_soon:
        return True
    hours = shop.hours_on(now.astimezone(SHOP_TIME_ZONE).date())
    return bool(hours and hours[0] <= now < hours[1] and hours[1] - now <= CLOSING_SOON)


def find_shortest(shops: dict[int, Shop]) -> Shop | None:
    """Return the shop with the shortest wait among open shops taking customers."""
    candidates = [
        shop
        for shop in shops.values()
        if shop.open and shop.queue_state == QUEUE_OPEN and shop.wait_time is not None
    ]
    if not candidates:
        return None
    return min(
        candidates, key=lambda shop: (shop.wait_time, shop.clients_in_queue or 0)
    )


class MroomCoordinator(DataUpdateCoordinator[MroomData]):
    """Fetch every shop with one request and keep the chosen ones."""

    config_entry: MroomConfigEntry

    def __init__(
        self, hass: HomeAssistant, entry: MroomConfigEntry, api: MroomApi
    ) -> None:
        """Initialize the coordinator."""
        super().__init__(
            hass,
            _LOGGER,
            config_entry=entry,
            name=DOMAIN,
            update_interval=UPDATE_INTERVAL_OPEN,
        )
        self.api = api

    def _busy(self, shops: dict[int, Shop], now: datetime) -> bool:
        """Return True while a chosen shop is open or opens soon."""
        for shop in shops.values():
            if shop.open:
                return True
            opening = shop.next_opening(now)
            if opening and opening - now <= OPENING_SOON:
                return True
        return False

    async def _async_update_data(self) -> MroomData:
        """Fetch the queue data."""
        try:
            all_shops = await self.api.async_get_shops(
                API_TIMEOUT if self.hass.state is CoreState.running else STARTUP_TIMEOUT
            )
        except MroomError as err:
            raise UpdateFailed(
                translation_domain=DOMAIN,
                translation_key="update_failed",
                translation_placeholders={"error": str(err)},
            ) from err
        shops = {
            shop_id: all_shops[shop_id]
            for shop_id in shop_ids(self.config_entry)
            if shop_id in all_shops
        }
        self.update_interval = (
            UPDATE_INTERVAL_OPEN
            if self._busy(shops, dt_util.utcnow())
            else UPDATE_INTERVAL_CLOSED
        )
        return MroomData(shops=shops, shortest=find_shortest(shops))
