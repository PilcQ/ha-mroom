"""Config flow for the M Room integration."""

from __future__ import annotations

import logging
from typing import Any

from homeassistant.config_entries import ConfigFlow, ConfigFlowResult, OptionsFlow
from homeassistant.core import callback
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.selector import (
    EntitySelector,
    EntitySelectorConfig,
    SelectOptionDict,
    SelectSelector,
    SelectSelectorConfig,
    SelectSelectorMode,
)
import voluptuous as vol

from .api import MroomApi, MroomError, Shop
from .const import CONF_DISTANCE_FROM, CONF_SHOPS, DEFAULT_DISTANCE_FROM, DOMAIN

_LOGGER = logging.getLogger(__name__)


class MroomConfigFlow(ConfigFlow, domain=DOMAIN):
    """Choose the barbershops to follow."""

    VERSION = 1

    def __init__(self) -> None:
        """Initialize the flow."""
        self._shops: dict[int, Shop] = {}
        # Shops of the existing entry, kept even if the response lacks them.
        self._stored: dict[str, str] = {}

    async def _async_load_shops(self) -> str | None:
        """Fetch the shop list. Return an error key on failure."""
        if self._shops:
            return None
        try:
            self._shops = await MroomApi(
                self.hass, async_get_clientsession(self.hass)
            ).async_get_shops()
        except MroomError:
            return "cannot_connect"
        except Exception:
            _LOGGER.exception("Unexpected error while fetching the shops")
            return "unknown"
        return None

    def _schema(self, default: list[str]) -> vol.Schema:
        options = [
            SelectOptionDict(value=str(shop.id), label=shop.title)
            for shop in sorted(self._shops.values(), key=lambda shop: shop.title)
            if not shop.hidden or str(shop.id) in default
        ]
        options += [
            SelectOptionDict(value=shop_id, label=title)
            for shop_id, title in self._stored.items()
            if int(shop_id) not in self._shops
        ]
        return vol.Schema(
            {
                vol.Required(CONF_SHOPS, default=default): SelectSelector(
                    SelectSelectorConfig(
                        options=options,
                        multiple=True,
                        mode=SelectSelectorMode.DROPDOWN,
                    )
                )
            }
        )

    def _data(self, chosen: list[str]) -> dict[str, Any]:
        """Store the chosen ids with their names, which name the devices."""
        titles = self._stored | {
            str(shop.id): shop.title for shop in self._shops.values()
        }
        return {
            CONF_SHOPS: {
                shop_id: titles[shop_id] for shop_id in chosen if shop_id in titles
            }
        }

    async def _async_step_choose(
        self, step_id: str, user_input: dict[str, Any] | None, default: list[str]
    ) -> ConfigFlowResult | dict[str, Any]:
        """Show the shop form, or return the new entry data."""
        if error := await self._async_load_shops():
            return self.async_abort(reason=error)
        errors: dict[str, str] = {}
        if user_input is not None:
            chosen = user_input.get(CONF_SHOPS) or []
            if chosen:
                return self._data(chosen)
            errors[CONF_SHOPS] = "no_shops"
        return self.async_show_form(
            step_id=step_id, data_schema=self._schema(default), errors=errors
        )

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Choose one or more shops."""
        result = await self._async_step_choose("user", user_input, [])
        if "type" in result:
            return result
        return self.async_create_entry(title="M Room", data=result)

    async def async_step_reconfigure(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Change the chosen shops. Kept shops keep their entities."""
        entry = self._get_reconfigure_entry()
        self._stored = dict(entry.data.get(CONF_SHOPS, {}))
        result = await self._async_step_choose(
            "reconfigure", user_input, list(self._stored)
        )
        if "type" in result:
            return result
        # The update listener reloads the entry.
        self.hass.config_entries.async_update_entry(entry, data=result)
        return self.async_abort(reason="reconfigure_successful")

    @staticmethod
    @callback
    def async_get_options_flow(config_entry) -> OptionsFlow:
        """Return the options flow."""
        return MroomOptionsFlow()


class MroomOptionsFlow(OptionsFlow):
    """Choose where distances are measured from."""

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Manage the options."""
        if user_input is not None:
            return self.async_create_entry(data=user_input)
        current = self.config_entry.options.get(
            CONF_DISTANCE_FROM, DEFAULT_DISTANCE_FROM
        )
        schema = vol.Schema(
            {
                vol.Required(CONF_DISTANCE_FROM, default=current): EntitySelector(
                    EntitySelectorConfig(domain=["zone", "person", "device_tracker"])
                )
            }
        )
        return self.async_show_form(step_id="init", data_schema=schema)
