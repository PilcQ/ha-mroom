"""Constants for the M Room integration."""

from __future__ import annotations

from datetime import timedelta
from typing import Final
from zoneinfo import ZoneInfo

DOMAIN: Final = "mroom"

CONF_SHOPS: Final = "shops"
CONF_DISTANCE_FROM: Final = "distance_from"
DEFAULT_DISTANCE_FROM: Final = "zone.home"

API_URL: Final = "https://mcloud-backend-suomi.mroompos.com/pobs/"
API_TIMEOUT: Final = 20
# While Home Assistant starts it waits for the first fetch, so give up sooner then.
# The setup is retried in the background.
STARTUP_TIMEOUT: Final = 10
JOIN_URL: Final = "https://my.mroom.com/barbershop/{shop_id}"
# M Room's own test shops (city "M Company") are not real shops: leave them out of the list.
HIDDEN_CITIES: Final = frozenset({"m company"})

# Opening hours in the API are Finnish local time.
SHOP_TIME_ZONE: Final = ZoneInfo("Europe/Helsinki")

# Poll often while a chosen shop is open or about to open, rarely otherwise.
UPDATE_INTERVAL_OPEN: Final = timedelta(minutes=1)
UPDATE_INTERVAL_CLOSED: Final = timedelta(minutes=15)
OPENING_SOON: Final = timedelta(minutes=30)

# The API's own closing_soon flag stays false until closing, so it is
# worked out from the opening hours as well.
CLOSING_SOON: Final = timedelta(minutes=30)

QUEUE_OPEN: Final = "open"
QUEUE_FULL: Final = "full"
QUEUE_CLOSED: Final = "closed"
QUEUE_STATES: Final = [QUEUE_OPEN, QUEUE_FULL, QUEUE_CLOSED]

ATTRIBUTION: Final = "Queue data from M Room (my.mroom.com)"

CARD_URL: Final = "/mroom/mroom-card.js"
