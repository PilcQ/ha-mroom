"""The date of the last barber visit."""

from __future__ import annotations

from datetime import date

from homeassistant.components.date import DateEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.helpers.restore_state import RestoreEntity

from .coordinator import MroomConfigEntry
from .entity import hub_device

PARALLEL_UPDATES = 0


async def async_setup_entry(
    hass: HomeAssistant,
    entry: MroomConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the last visit date."""
    async_add_entities([MroomLastVisit(entry.entry_id)])


class MroomLastVisit(DateEntity, RestoreEntity):
    """When you last visited the barber. Set by the button or by hand."""

    _attr_has_entity_name = True
    _attr_translation_key = "last_visit"
    _attr_icon = "mdi:calendar-check"
    _attr_native_value: date | None = None

    def __init__(self, entry_id: str) -> None:
        """Initialize the entity."""
        self._attr_unique_id = f"{entry_id}_last_visit"
        self._attr_device_info = hub_device(entry_id)

    async def async_added_to_hass(self) -> None:
        """Restore the date after a restart."""
        await super().async_added_to_hass()
        if (last := await self.async_get_last_state()) is not None:
            try:
                self._attr_native_value = date.fromisoformat(last.state)
            except ValueError:
                self._attr_native_value = None

    async def async_set_value(self, value: date) -> None:
        """Set the date."""
        self._attr_native_value = value
        self.async_write_ha_state()
