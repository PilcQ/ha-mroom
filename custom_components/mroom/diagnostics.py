"""Diagnostics for the M Room integration.

Leaves out which shops were chosen, because they tell where the user lives.
"""

from __future__ import annotations

from typing import Any

from homeassistant.core import HomeAssistant

from .const import CONF_SHOPS
from .coordinator import MroomConfigEntry


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: MroomConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    coordinator = entry.runtime_data
    data = coordinator.data
    shops = list(data.shops.values()) if data else []
    return {
        "chosen_shops": len(entry.data.get(CONF_SHOPS, {})),
        "shops_in_response": len(shops),
        "update_interval": str(coordinator.update_interval),
        "last_update_success": coordinator.last_update_success,
        "last_exception": (
            type(coordinator.last_exception).__name__
            if coordinator.last_exception
            else None
        ),
        "shops": [
            {
                "shop": f"shop_{index}",
                "open": shop.open,
                "closing_soon": shop.closing_soon,
                "queue_state": shop.queue_state,
                "wait_time": shop.wait_time,
                "clients_in_queue": shop.clients_in_queue,
                "clients_in_service": shop.clients_in_service,
                "barbers": shop.barbers,
                "open_days": len(shop.open_times),
            }
            for index, shop in enumerate(shops, start=1)
        ],
        "has_shortest": bool(data and data.shortest),
    }
