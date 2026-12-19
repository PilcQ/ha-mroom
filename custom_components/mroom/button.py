"""The "I visited the barber" button."""

from __future__ import annotations

from homeassistant.components.button import ButtonEntity
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.util import dt as dt_util

from .const import DOMAIN
from .coordinator import MroomConfigEntry
from .entity import hub_device

PARALLEL_UPDATES = 0


async def async_setup_entry(
    hass: HomeAssistant,
    entry: MroomConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the button."""
    async_add_entities([MroomVisitedButton(entry.entry_id)])


class MroomVisitedButton(ButtonEntity):
    """Press after a haircut: sets the last visit to today."""

    _attr_has_entity_name = True
    _attr_translation_key = "visited"
    _attr_icon = "mdi:content-cut"

    def __init__(self, entry_id: str) -> None:
        """Initialize the button."""
        self._entry_id = entry_id
        self._attr_unique_id = f"{entry_id}_visited"
        self._attr_device_info = hub_device(entry_id)

    async def async_press(self) -> None:
        """Set the last visit date to today."""
        entity_id = er.async_get(self.hass).async_get_entity_id(
            Platform.DATE, DOMAIN, f"{self._entry_id}_last_visit"
        )
        if entity_id is None:
            return
        await self.hass.services.async_call(
            Platform.DATE,
            "set_value",
            {"entity_id": entity_id, "date": dt_util.now().date().isoformat()},
            blocking=True,
        )
