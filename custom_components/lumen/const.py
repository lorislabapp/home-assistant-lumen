"""Constants for the Lumen for Frigate integration."""

DOMAIN = "lumen"

# MQTT topic the Lumen iOS / macOS app listens on.
# Must match `HAActionListener.shared.start(topic:)` in the Lumen app.
DEFAULT_TOPIC = "lumen/action"

# Config-flow keys
CONF_TOPIC = "topic"

# Service names — kept in sync with the allowlist in
# `Lumen for Frigate/Services/HAActionListener.swift:179-213`
SERVICE_OPEN_CAMERA = "open_camera"
SERVICE_DISMISS_ALL = "dismiss_all"
SERVICE_PING = "ping"
SERVICE_START_CALL = "start_call"
SERVICE_END_CALL = "end_call"
SERVICE_SET_DETECT = "set_detect"
SERVICE_SET_RECORDING = "set_recording"
SERVICE_SET_SNAPSHOTS = "set_snapshots"
SERVICE_SET_AUDIO = "set_audio"
SERVICE_FACETIME = "facetime"
SERVICE_PLAY_CLIP = "play_clip"
SERVICE_TOGGLE_DND = "toggle_dnd"
SERVICE_SET_LAYOUT = "set_layout"
SERVICE_REFRESH = "refresh"

ALL_SERVICES = [
    SERVICE_OPEN_CAMERA,
    SERVICE_DISMISS_ALL,
    SERVICE_PING,
    SERVICE_START_CALL,
    SERVICE_END_CALL,
    SERVICE_SET_DETECT,
    SERVICE_SET_RECORDING,
    SERVICE_SET_SNAPSHOTS,
    SERVICE_SET_AUDIO,
    SERVICE_FACETIME,
    SERVICE_PLAY_CLIP,
    SERVICE_TOGGLE_DND,
    SERVICE_SET_LAYOUT,
    SERVICE_REFRESH,
]
