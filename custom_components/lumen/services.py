"""Service handlers for the Lumen integration.

Each handler builds a JSON payload `{"action": "<name>", ...params}`
and publishes it to the configured MQTT topic. The Lumen iOS / macOS
app's `HAActionListener` subscribes to that topic and dispatches to
its allowlisted action table.

The full allowlist (and the params each action expects) is mirrored in
`const.py` and documented in `services.yaml` for the HA UI.
"""
from __future__ import annotations

import json
import logging
from typing import Any

from homeassistant.components import mqtt
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, ServiceCall

from .const import ALL_SERVICES, DOMAIN

_LOGGER = logging.getLogger(__name__)


async def async_setup_services(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Register every Lumen service with HA's service registry."""
    topic = entry.data.get("topic", "lumen/action")

    async def _publish(action: str, params: dict[str, Any]) -> None:
        """Common publisher — wraps the JSON envelope + MQTT call."""
        payload = {"action": action, **{k: v for k, v in params.items() if v is not None}}
        try:
            await mqtt.async_publish(
                hass,
                topic,
                json.dumps(payload),
                qos=1,
                retain=False,
            )
            _LOGGER.debug("Lumen: published %s → %s", action, topic)
        except Exception as exc:  # noqa: BLE001 — log + don't crash HA
            _LOGGER.error("Lumen: MQTT publish failed for %s: %s", action, exc)

    # Per-service handlers. The Lumen app only consumes a small set of
    # param keys per action, so we keep the wire format minimal.

    async def open_camera(call: ServiceCall) -> None:
        await _publish("open_camera", {"camera": call.data.get("camera")})

    async def dismiss_all(call: ServiceCall) -> None:
        await _publish("dismiss_all", {})

    async def ping(call: ServiceCall) -> None:
        await _publish("ping", {})

    async def start_call(call: ServiceCall) -> None:
        await _publish("start_call", {"camera": call.data.get("camera")})

    async def end_call(call: ServiceCall) -> None:
        await _publish("end_call", {})

    async def set_detect(call: ServiceCall) -> None:
        await _publish("set_detect", {
            "camera": call.data.get("camera"),
            "enabled": call.data.get("enabled"),
        })

    async def set_recording(call: ServiceCall) -> None:
        await _publish("set_recording", {
            "camera": call.data.get("camera"),
            "enabled": call.data.get("enabled"),
        })

    async def set_snapshots(call: ServiceCall) -> None:
        await _publish("set_snapshots", {
            "camera": call.data.get("camera"),
            "enabled": call.data.get("enabled"),
        })

    async def set_audio(call: ServiceCall) -> None:
        await _publish("set_audio", {
            "camera": call.data.get("camera"),
            "enabled": call.data.get("enabled"),
        })

    async def facetime(call: ServiceCall) -> None:
        await _publish("facetime", {"target": call.data.get("target")})

    async def play_clip(call: ServiceCall) -> None:
        await _publish("play_clip", {"event_id": call.data.get("event_id")})

    async def toggle_dnd(call: ServiceCall) -> None:
        await _publish("toggle_dnd", {"duration": call.data.get("duration")})

    async def set_layout(call: ServiceCall) -> None:
        await _publish("set_layout", {"cols": call.data.get("cols")})

    async def refresh(call: ServiceCall) -> None:
        await _publish("refresh", {})

    handlers = {
        "open_camera": open_camera,
        "dismiss_all": dismiss_all,
        "ping": ping,
        "start_call": start_call,
        "end_call": end_call,
        "set_detect": set_detect,
        "set_recording": set_recording,
        "set_snapshots": set_snapshots,
        "set_audio": set_audio,
        "facetime": facetime,
        "play_clip": play_clip,
        "toggle_dnd": toggle_dnd,
        "set_layout": set_layout,
        "refresh": refresh,
    }

    for service_name, handler in handlers.items():
        hass.services.async_register(DOMAIN, service_name, handler)


async def async_unload_services(hass: HomeAssistant) -> None:
    """Remove every Lumen service from HA's service registry."""
    for service_name in ALL_SERVICES:
        hass.services.async_remove(DOMAIN, service_name)
