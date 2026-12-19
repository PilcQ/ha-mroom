"""The M Room integration: barbershop queue status."""

from __future__ import annotations

from pathlib import Path

from homeassistant.components.frontend import add_extra_js_url
from homeassistant.components.http import StaticPathConfig
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant
from homeassistant.helpers import config_validation as cv, device_registry as dr
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.typing import ConfigType
from homeassistant.loader import async_get_integration

from .api import MroomApi
from .const import CARD_URL, DOMAIN
from .coordinator import MroomConfigEntry, MroomCoordinator, shop_ids

PLATFORMS: list[Platform] = [
    Platform.BINARY_SENSOR,
    Platform.BUTTON,
    Platform.DATE,
    Platform.SENSOR,
]

CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)


async def async_setup(hass: HomeAssistant, config: ConfigType) -> bool:
    """Serve the bundled dashboard card and load it on every dashboard."""
    card_path = Path(__file__).parent / "www" / "mroom-card.js"
    await hass.http.async_register_static_paths(
        [StaticPathConfig(CARD_URL, str(card_path), cache_headers=False)]
    )
    if "frontend" in hass.config.components:
        integration = await async_get_integration(hass, DOMAIN)
        # The version query makes browsers load the new card after an update.
        add_extra_js_url(hass, f"{CARD_URL}?v={integration.version or 'dev'}")
    return True


async def async_setup_entry(hass: HomeAssistant, entry: MroomConfigEntry) -> bool:
    """Set up M Room from a config entry."""
    api = MroomApi(hass, async_get_clientsession(hass))
    coordinator = MroomCoordinator(hass, entry, api)
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator
    _async_remove_old_shops(hass, entry)
    entry.async_on_unload(entry.add_update_listener(_async_update_listener))
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


def _async_remove_old_shops(hass: HomeAssistant, entry: MroomConfigEntry) -> None:
    """Remove the devices of shops that are no longer chosen."""
    keep = {entry.entry_id} | {str(shop_id) for shop_id in shop_ids(entry)}
    registry = dr.async_get(hass)
    for device in dr.async_entries_for_config_entry(registry, entry.entry_id):
        if not any(
            domain == DOMAIN and identifier in keep
            for domain, identifier in device.identifiers
        ):
            registry.async_remove_device(device.id)


async def _async_update_listener(hass: HomeAssistant, entry: MroomConfigEntry) -> None:
    """Reload when the chosen shops change."""
    await hass.config_entries.async_reload(entry.entry_id)


async def async_unload_entry(hass: HomeAssistant, entry: MroomConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
