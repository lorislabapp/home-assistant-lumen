"""Config flow for Lumen for Frigate."""
from __future__ import annotations

from typing import Any

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.components import mqtt
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResult

from .const import CONF_TOPIC, DEFAULT_TOPIC, DOMAIN


class LumenConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Single-entry config flow — Lumen only ever has one config.

    The user picks the MQTT topic the Lumen iOS app is subscribed to
    (defaults to `lumen/action` matching the app's hardcoded value).
    We require the MQTT integration to be configured first, otherwise
    publishing services would fail at runtime with a confusing error.
    """

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Handle the initial step from the user."""
        # Only allow a single Lumen config — having two would double-publish.
        if self._async_current_entries():
            return self.async_abort(reason="single_instance_allowed")

        # MQTT must be configured first.
        if not await _mqtt_is_configured(self.hass):
            return self.async_abort(reason="mqtt_required")

        if user_input is not None:
            return self.async_create_entry(
                title="Lumen for Frigate",
                data={CONF_TOPIC: user_input[CONF_TOPIC]},
            )

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_TOPIC, default=DEFAULT_TOPIC): str,
                }
            ),
            description_placeholders={
                "default_topic": DEFAULT_TOPIC,
            },
        )


async def _mqtt_is_configured(hass: HomeAssistant) -> bool:
    """Return True if the user has the MQTT integration set up."""
    return mqtt.DOMAIN in hass.config.components
