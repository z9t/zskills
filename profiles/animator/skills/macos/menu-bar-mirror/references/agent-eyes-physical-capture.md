# Agent Eyes Physical Capture Integration

Session learning: when adding an iPad/Pushcut camera loop to an agent visual-review workflow, treat it as a capture provider in the evidence system, not as a Hermes-session special case and not as a responsibility of a routing app such as DNSDish.

## Boundary

- **a-eyes / Agent Eyes** owns visual evidence orchestration and manifests.
- **DNSDish** owns local URL/route discovery and should export an iPad-visible target URL.
- **Pushcut + iPad Shortcut** is a physical-device capture provider.
- **Hermes** consumes the saved artifact path for vision feedback; it should not be the protocol boundary.

## Recommended flow

1. DNSDish exports the current target:

```json
{
  "selectedLocalTarget": "http://127.0.0.1:5173",
  "ipadVisibleTarget": "http://<mac-tailscale-name-or-ip>:5173",
  "source": "dnsdish",
  "updatedAt": "..."
}
```

2. a-eyes starts/waits for an upload receiver, triggers Pushcut, then imports the returned image into the run directory.
3. iPad Shortcut takes the photo and POSTs it back to the Mac receiver with `capture_id`, `target_url`, `prompt`, `device`, and image.
4. a-eyes writes canonical evidence:

```json
{
  "artifact_id": "phone-physical-ipad",
  "artifact_kind": "phone-screenshot",
  "viewport": {
    "name": "phone",
    "coordinate_space": "physical-camera"
  },
  "artifact_path": "captures/phone.png",
  "media_type": "image/jpeg",
  "evidence_state": "present",
  "producer": "pushcut-ipad-camera"
}
```

Keep `artifact_kind: phone-screenshot` for compatibility when the artifact contract already expects that kind; distinguish physical capture via `producer` and `viewport.coordinate_space`.

## iPad-visible URL pitfall

The iPad cannot use Mac-only `/etc/hosts` entries. For physical-device capture, DNSDish/a-eyes should use one of:

- `http://<mac-tailscale-name>:<port>`
- `http://<mac-tailscale-ip>:<port>`
- Tailscale Serve URL
- LAN IP URL when both devices are on the same Wi-Fi

Do not assume `localhost`, `127.0.0.1`, or DNSDish-managed `/etc/hosts` entries work from the iPad.

## Menu-bar mirror relation

The menu-bar mirror path remains the macOS-app capture provider: render the same SwiftUI menu content into a debug window and save a PNG. Physical iPad capture is complementary: use it when the review requires a real device/camera perspective or mobile-device evidence.
