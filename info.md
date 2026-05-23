# Lumen for Frigate — Home Assistant integration

Control the [Lumen for Frigate](https://lorislab.fr/lumen.html) iOS / macOS / iPadOS / visionOS app from your Home Assistant automations.

Once installed, you get **14 services** under the `lumen.` namespace:

| Service | What it does |
|---|---|
| `lumen.open_camera` | Open a specific camera in the app |
| `lumen.start_call` | Start a 2-way audio session with a camera |
| `lumen.end_call` | Hang up the active call |
| `lumen.facetime` | Launch FaceTime to a contact / number |
| `lumen.play_clip` | Open a clip player on a Frigate event |
| `lumen.set_detect` / `set_recording` / `set_snapshots` / `set_audio` | Toggle Frigate features per camera |
| `lumen.toggle_dnd` | Mute Lumen notifications for N minutes |
| `lumen.set_layout` | Change camera grid columns |
| `lumen.refresh` | Force a global app refresh |
| `lumen.dismiss_all` | Clear delivered Lumen notifications |
| `lumen.ping` | Round-trip sanity check |

## Requirements

- Home Assistant 2024.4.0 or newer
- MQTT integration configured (same broker your Frigate uses)
- Lumen for Frigate app installed on at least one Apple device, paired to your Frigate server

## How it works

This integration publishes JSON payloads on `lumen/action` (configurable). The Lumen app's `HAActionListener` subscribes to that topic at boot and dispatches actions through its allowlist. The wire format is documented in the [README](https://github.com/lorislabapp/home-assistant-lumen).
