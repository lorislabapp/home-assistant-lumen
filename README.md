# Lumen for Frigate — Home Assistant integration

[![hacs_badge](https://img.shields.io/badge/HACS-Custom-orange.svg)](https://github.com/hacs/integration)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Control the [Lumen for Frigate](https://lorislab.fr/lumen.html) iOS / macOS / iPadOS / visionOS app from your Home Assistant automations.

Lumen is a native Apple-platform companion app for [Frigate NVR](https://frigate.video). This integration exposes 14 services under the `lumen.` namespace so HA automations can ring the app, switch cameras, toggle detection, kick off a FaceTime, mute notifications, and more.

## Installation

### Via HACS (recommended)

1. Open HACS → **Integrations**.
2. Click **⋮** → **Custom repositories**.
3. Repository: `https://github.com/lorislabapp/home-assistant-lumen`, Category: **Integration**, **Add**.
4. Click **Install**.
5. Restart Home Assistant.
6. **Settings → Devices & Services → Add Integration → "Lumen for Frigate"**.

### Manual install

Copy `custom_components/lumen/` into your Home Assistant `config/custom_components/` folder, restart HA, then add the integration.

## Setup

The integration assumes your **MQTT** integration is already configured (it is — that's how Frigate talks to HA already). Lumen publishes on `lumen/action` by default; change the topic during setup if you've customised the app side.

On the Lumen iOS / macOS app, the listener subscribes at boot. You'll see the line `HAActionListener registered on topic: lumen/action` in the app's console / logs.

## Services

| Service | Required params | Optional params |
|---|---|---|
| `lumen.open_camera` | `camera` | — |
| `lumen.dismiss_all` | — | — |
| `lumen.ping` | — | — |
| `lumen.start_call` | `camera` | — |
| `lumen.end_call` | — | — |
| `lumen.set_detect` | `camera`, `enabled` | — |
| `lumen.set_recording` | `camera`, `enabled` | — |
| `lumen.set_snapshots` | `camera`, `enabled` | — |
| `lumen.set_audio` | `camera`, `enabled` | — |
| `lumen.facetime` | `target` (phone or email) | — |
| `lumen.play_clip` | `event_id` | — |
| `lumen.toggle_dnd` | `duration` (minutes, 0 unmutes) | — |
| `lumen.set_layout` | `cols` (1-4) | — |
| `lumen.refresh` | — | — |

All services have full autocomplete in **Developer Tools → Services**.

## Example automations

### Ring the app when the front-door bell is pressed

```yaml
automation:
  - alias: "Doorbell — show front camera + start 2-way audio"
    trigger:
      - platform: state
        entity_id: binary_sensor.front_door_button
        to: "on"
    action:
      - service: lumen.open_camera
        data:
          camera: front_door
      - service: lumen.start_call
        data:
          camera: front_door
```

### Mute Lumen when guests are over

```yaml
automation:
  - alias: "Mute Lumen for 2 h when 'Party' scene activates"
    trigger:
      - platform: event
        event_type: scene_activated
        event_data:
          scene_id: party
    action:
      - service: lumen.toggle_dnd
        data:
          duration: 120
```

### FaceTime grandma when motion is detected in the garage

```yaml
automation:
  - alias: "Garage motion → FaceTime grandma"
    trigger:
      - platform: state
        entity_id: binary_sensor.garage_motion
        to: "on"
    condition:
      - condition: time
        after: "08:00:00"
        before: "20:00:00"
    action:
      - service: lumen.facetime
        data:
          target: grandma@example.com
```

### Open the clip player on the latest Frigate event

```yaml
automation:
  - alias: "When a new Frigate event ends, open it in Lumen"
    trigger:
      - platform: mqtt
        topic: frigate/events
    condition:
      - "{{ trigger.payload_json.type == 'end' }}"
    action:
      - service: lumen.play_clip
        data:
          event_id: "{{ trigger.payload_json.after.id }}"
```

### Turn off detection at night

```yaml
automation:
  - alias: "Disable garden detection overnight"
    trigger:
      - platform: time
        at: "23:00:00"
    action:
      - service: lumen.set_detect
        data:
          camera: garden
          enabled: false
```

## Wire format (for the curious)

Each service publishes a single JSON payload to your MQTT topic:

```json
{
  "action": "open_camera",
  "camera": "front_door"
}
```

The Lumen app's `HAActionListener` validates the action against its allowlist and dispatches to its internal handler. Unknown actions are dropped silently — see the [Lumen source](https://github.com/lowrisk75/Lumen-for-Frigate/blob/main/Lumen%20for%20Frigate/Services/HAActionListener.swift) for the full table.

## Roadmap

- **Binary sensors** — `binary_sensor.lumen_<device>_camera_open` so HA knows which camera the user is viewing
- **Media player** — expose Lumen as an HA `media_player` so HA can `media_player.play_media` a Frigate clip
- **Device tracker** — surface which Lumen device is the user's "active" one

## Issues / feedback

Open an issue on [GitHub](https://github.com/lorislabapp/home-assistant-lumen/issues) — or ping `support@lorislab.fr`.

## License

MIT — see [LICENSE](LICENSE).
