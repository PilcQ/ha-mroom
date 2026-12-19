"""Base entities for the M Room integration."""

from __future__ import annotations

from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .api import Shop
from .const import ATTRIBUTION, CONF_SHOPS, DOMAIN, JOIN_URL
from .coordinator import MroomCoordinator


def hub_device(entry_id: str) -> DeviceInfo:
    """Return the device that holds the shared entities."""
    return DeviceInfo(
        identifiers={(DOMAIN, entry_id)},
        entry_type=DeviceEntryType.SERVICE,
        manufacturer="M Room",
        name="M Room",
        configuration_url="https://my.mroom.com/",
    )


class MroomShopEntity(CoordinatorEntity[MroomCoordinator]):
    """An entity of one shop."""

    _attr_attribution = ATTRIBUTION
    _attr_has_entity_name = True

    def __init__(self, coordinator: MroomCoordinator, shop_id: int, key: str) -> None:
        """Initialize the entity."""
        super().__init__(coordinator)
        self.shop_id = shop_id
        title = coordinator.config_entry.data[CONF_SHOPS].get(str(shop_id), shop_id)
        self._attr_unique_id = f"{shop_id}_{key}"
        self._attr_translation_key = key
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, str(shop_id))},
            entry_type=DeviceEntryType.SERVICE,
            manufacturer="M Room",
            model="Parturi",
            name=f"M Room {title}",
            configuration_url=JOIN_URL.format(shop_id=shop_id),
        )

    @property
    def shop(self) -> Shop | None:
        """Return the shop's latest data."""
        return self.coordinator.data.shops.get(self.shop_id)

    @property
    def available(self) -> bool:
        """Return False when the shop is missing from the response."""
        return super().available and self.shop is not None


class MroomHubEntity(CoordinatorEntity[MroomCoordinator]):
    """An entity shared by all chosen shops."""

    _attr_attribution = ATTRIBUTION
    _attr_has_entity_name = True

    def __init__(self, coordinator: MroomCoordinator, key: str) -> None:
        """Initialize the entity."""
        super().__init__(coordinator)
        entry_id = coordinator.config_entry.entry_id
        self._attr_unique_id = f"{entry_id}_{key}"
        self._attr_translation_key = key
        self._attr_device_info = hub_device(entry_id)
