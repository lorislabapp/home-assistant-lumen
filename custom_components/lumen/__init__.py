"""Lumen for Frigate — Home Assistant integration.

Sends action messages to the Lumen iOS / macOS / iPadOS / visionOS app
over the user's existing MQTT broker (the same one Frigate uses). The
Lumen app subscribes to `lumen/action` at boot via `HAActionListener`
and dispatches the JSON payload to its allowlisted action table.

This module wires:
  • Config flow (one-time MQTT broker check + topic prompt)
  • Service registry (14 services — see services.yaml)
  • Service handlers (services.py)
"""
from __future__ import annotations

import logging

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant

from .const import DOMAIN
from .services import async_setup_services, async_unload_services

_LOGGER = logging.getLogger(__name__)

# No entity platforms yet — this integration is service-only. If we
# add binary sensors (e.g. "is_camera_being_viewed") later, add them
# to PLATFORMS here.
PLATFORMS: list[Platform] = []


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up the Lumen integration from a config entry."""
    hass.data.setdefault(DOMAIN, {})
    hass.data[DOMAIN][entry.entry_id] = {
        "topic": entry.data.get("topic", "lumen/action"),
    }

    await async_setup_services(hass, entry)

    _LOGGER.info(
        "Lumen integration loaded. Publishing actions to MQTT topic '%s'.",
        hass.data[DOMAIN][entry.entry_id]["topic"],
    )
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    await async_unload_services(hass)
    hass.data[DOMAIN].pop(entry.entry_id, None)
    return True
