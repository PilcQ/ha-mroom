"""M Room sensors."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from typing import Any

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
    SensorStateClass,
)
from homeassistant.const import ATTR_LATITUDE, ATTR_LONGITUDE, UnitOfLength, UnitOfTime
from homeassistant.core import Event, EventStateChangedData, HomeAssistant, callback
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.helpers.event import async_track_state_change_event
from homeassistant.util import dt as dt_util, location as location_util

from .api import Shop
from .const import (
    CONF_DISTANCE_FROM,
    DEFAULT_DISTANCE_FROM,
    JOIN_URL,
    QUEUE_OPEN,
    QUEUE_STATES,
    SHOP_TIME_ZONE,
)
from .coordinator import MroomConfigEntry, MroomCoordinator, shop_ids
from .entity import MroomHubEntity, MroomShopEntity

PARALLEL_UPDATES = 0


def _wait_time(shop: Shop) -> int | None:
    """Return the wait only while the shop is open and its queue takes customers.

    When the queue is full or closed the API reports 0, which would read as
    "no queue". Before the doors open the queue can already read open with a
    wait, but nobody can join it yet, so the figure is only a guess.
    """
    return shop.wait_time if shop.open and shop.queue_state == QUEUE_OPEN else None


def _today_hours(shop: Shop, index: int) -> datetime | None:
    hours = shop.hours_on(dt_util.now(SHOP_TIME_ZONE).date())
    return hours[index] if hours else None


@dataclass(frozen=True, kw_only=True)
class MroomShopSensorDescription(SensorEntityDescription):
    """Describe a shop sensor."""

    value_fn: Callable[[Shop], Any]


SHOP_SENSORS: tuple[MroomShopSensorDescription, ...] = (
    MroomShopSensorDescription(
        key="wait_time",
        device_class=SensorDeviceClass.DURATION,
        native_unit_of_measurement=UnitOfTime.MINUTES,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=0,
        value_fn=_wait_time,
    ),
    MroomShopSensorDescription(
        key="clients_in_queue",
        state_class=SensorStateClass.MEASUREMENT,
        value_fn=lambda shop: shop.clients_in_queue,
    ),
    MroomShopSensorDescription(
        key="clients_in_service",
        state_class=SensorStateClass.MEASUREMENT,
        value_fn=lambda shop: shop.clients_in_service,
    ),
    MroomShopSensorDescription(
        key="barbers",
        state_class=SensorStateClass.MEASUREMENT,
        value_fn=lambda shop: shop.barbers,
    ),
    MroomShopSensorDescription(
        key="queue_state",
        device_class=SensorDeviceClass.ENUM,
        options=QUEUE_STATES,
        value_fn=lambda shop: (
            shop.queue_state if shop.queue_state in QUEUE_STATES else None
        ),
    ),
    MroomShopSensorDescription(
        key="opens",
        device_class=SensorDeviceClass.TIMESTAMP,
        value_fn=lambda shop: _today_hours(shop, 0),
    ),
    MroomShopSensorDescription(
        key="closes",
        device_class=SensorDeviceClass.TIMESTAMP,
        value_fn=lambda shop: _today_hours(shop, 1),
    ),
    MroomShopSensorDescription(
        key="next_opening",
        device_class=SensorDeviceClass.TIMESTAMP,
        entity_registry_enabled_default=False,
        value_fn=lambda shop: shop.next_opening(dt_util.utcnow()),
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: MroomConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the sensors."""
    coordinator = entry.runtime_data
    entities: list[SensorEntity] = [
        MroomShopSensor(coordinator, shop_id, description)
        for shop_id in shop_ids(entry)
        for description in SHOP_SENSORS
    ]
    entities += [
        MroomDistanceSensor(coordinator, shop_id) for shop_id in shop_ids(entry)
    ]
    entities += [
        MroomShortestQueueSensor(coordinator),
        MroomShortestWaitSensor(coordinator),
    ]
    async_add_entities(entities)


class MroomShopSensor(MroomShopEntity, SensorEntity):
    """A sensor of one shop."""

    entity_description: MroomShopSensorDescription

    def __init__(
        self,
        coordinator: MroomCoordinator,
        shop_id: int,
        description: MroomShopSensorDescription,
    ) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator, shop_id, description.key)
        self.entity_description = description

    @property
    def native_value(self) -> Any:
        """Return the value."""
        shop = self.shop
        return self.entity_description.value_fn(shop) if shop else None

    @property
    def extra_state_attributes(self) -> dict[str, Any] | None:
        """Return the shortest queue's barber and the join link with the wait."""
        shop = self.shop
        if self.entity_description.key != "wait_time" or shop is None:
            return None
        return {
            "shop_id": shop.id,
            "shop": shop.title,
            "barber": shop.shortest_queue_barber
            if _wait_time(shop) is not None
            else None,
            "join_url": JOIN_URL.format(shop_id=shop.id),
            "next_opening": _iso(shop.next_opening(dt_util.utcnow())),
        }


def _iso(value: datetime | None) -> str | None:
    return value.isoformat() if value else None


class MroomShortestQueueSensor(MroomHubEntity, SensorEntity):
    """The chosen shop with the shortest wait right now."""

    _attr_icon = "mdi:content-cut"

    def __init__(self, coordinator: MroomCoordinator) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator, "shortest_queue")

    @property
    def native_value(self) -> str | None:
        """Return the shop's name."""
        shop = self.coordinator.data.shortest
        return shop.title if shop else None

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return details of the shortest queue."""
        shop = self.coordinator.data.shortest
        if shop is None:
            return {
                "shop_id": None,
                "wait_time": None,
                "barber": None,
                "join_url": None,
            }
        return {
            "shop_id": shop.id,
            "wait_time": shop.wait_time,
            "clients_in_queue": shop.clients_in_queue,
            "barber": shop.shortest_queue_barber,
            "join_url": JOIN_URL.format(shop_id=shop.id),
        }


class MroomShortestWaitSensor(MroomHubEntity, SensorEntity):
    """The shortest wait among the chosen shops."""

    _attr_device_class = SensorDeviceClass.DURATION
    _attr_native_unit_of_measurement = UnitOfTime.MINUTES
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_suggested_display_precision = 0

    def __init__(self, coordinator: MroomCoordinator) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator, "shortest_wait")

    @property
    def native_value(self) -> int | None:
        """Return the wait in minutes."""
        shop = self.coordinator.data.shortest
        return shop.wait_time if shop else None

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return the shop."""
        shop = self.coordinator.data.shortest
        return {
            "shop_id": shop.id if shop else None,
            "shop": shop.title if shop else None,
        }


def origin_coordinates(
    hass: HomeAssistant, entity_id: str
) -> tuple[float, float] | None:
    """Return where the distance is measured from: a zone, person or tracker."""
    state = hass.states.get(entity_id)
    if state is not None:
        lat, lon = (
            state.attributes.get(ATTR_LATITUDE),
            state.attributes.get(ATTR_LONGITUDE),
        )
        if lat is not None and lon is not None:
            return float(lat), float(lon)
        # A person at home has no coordinates of its own: use the zone's.
        zone = hass.states.get(f"zone.{state.state}")
        if zone is not None and zone.attributes.get(ATTR_LATITUDE) is not None:
            return float(zone.attributes[ATTR_LATITUDE]), float(
                zone.attributes[ATTR_LONGITUDE]
            )
    if entity_id == DEFAULT_DISTANCE_FROM:
        return hass.config.latitude, hass.config.longitude
    return None


class MroomDistanceSensor(MroomShopEntity, SensorEntity):
    """Distance from home, or from a chosen person, to the shop."""

    _attr_device_class = SensorDeviceClass.DISTANCE
    _attr_native_unit_of_measurement = UnitOfLength.KILOMETERS
    _attr_suggested_display_precision = 1
    _attr_state_class = SensorStateClass.MEASUREMENT

    def __init__(self, coordinator: MroomCoordinator, shop_id: int) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator, shop_id, "distance")
        self._origin = coordinator.config_entry.options.get(
            CONF_DISTANCE_FROM, DEFAULT_DISTANCE_FROM
        )

    async def async_added_to_hass(self) -> None:
        """Update when the person or zone moves."""
        await super().async_added_to_hass()

        @callback
        def _moved(event: Event[EventStateChangedData]) -> None:
            self.async_write_ha_state()

        watched = {self._origin, DEFAULT_DISTANCE_FROM}
        self.async_on_remove(
            async_track_state_change_event(self.hass, list(watched), _moved)
        )

    def _measured_from(self) -> tuple[str, tuple[float, float] | None]:
        """Return the chosen origin, or home when its location is not known."""
        origin = origin_coordinates(self.hass, self._origin)
        if origin is not None:
            return self._origin, origin
        return DEFAULT_DISTANCE_FROM, origin_coordinates(
            self.hass, DEFAULT_DISTANCE_FROM
        )

    @property
    def native_value(self) -> float | None:
        """Return the straight-line distance in kilometres."""
        shop = self.shop
        origin = self._measured_from()[1]
        if (
            shop is None
            or origin is None
            or shop.latitude is None
            or shop.longitude is None
        ):
            return None
        meters = location_util.distance(
            origin[0], origin[1], shop.latitude, shop.longitude
        )
        return round(meters / 1000, 2) if meters is not None else None

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return where the distance is measured from."""
        return {"measured_from": self._measured_from()[0]}
