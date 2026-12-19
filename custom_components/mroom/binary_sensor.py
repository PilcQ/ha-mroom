"""M Room binary sensors."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from homeassistant.components.binary_sensor import (
    BinarySensorEntity,
    BinarySensorEntityDescription,
)
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.util import dt as dt_util

from .api import Shop
from .coordinator import MroomConfigEntry, MroomCoordinator, is_closing_soon, shop_ids
from .entity import MroomShopEntity

PARALLEL_UPDATES = 0


@dataclass(frozen=True, kw_only=True)
class MroomBinarySensorDescription(BinarySensorEntityDescription):
    """Describe a shop binary sensor."""

    is_on_fn: Callable[[Shop], bool]


BINARY_SENSORS: tuple[MroomBinarySensorDescription, ...] = (
    MroomBinarySensorDescription(key="open", is_on_fn=lambda shop: shop.open),
    MroomBinarySensorDescription(
        key="closing_soon",
        is_on_fn=lambda shop: is_closing_soon(shop, dt_util.utcnow()),
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: MroomConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the binary sensors."""
    coordinator = entry.runtime_data
    async_add_entities(
        MroomBinarySensor(coordinator, shop_id, description)
        for shop_id in shop_ids(entry)
        for description in BINARY_SENSORS
    )


class MroomBinarySensor(MroomShopEntity, BinarySensorEntity):
    """A yes or no state of one shop."""

    entity_description: MroomBinarySensorDescription

    def __init__(
        self,
        coordinator: MroomCoordinator,
        shop_id: int,
        description: MroomBinarySensorDescription,
    ) -> None:
        """Initialize the binary sensor."""
        super().__init__(coordinator, shop_id, description.key)
        self.entity_description = description

    @property
    def is_on(self) -> bool | None:
        """Return the state."""
        shop = self.shop
        return self.entity_description.is_on_fn(shop) if shop else None
