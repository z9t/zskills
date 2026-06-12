# iPad photo feedback loop for Hermes sessions

Session-derived design for: “send a command for my iPad to take a photo and send it back to this session for feedback on code changes.”

## Best route

Use Pushcut Automation Server on the iPad to run an iOS Shortcut, and a tiny Mac HTTP receiver over Tailscale/LAN.

Why:

- iOS camera access needs an explicit local automation bridge; arbitrary silent remote camera control is not a reliable assumption.
- Pushcut is purpose-built for remotely triggering Shortcuts on a dedicated iOS/iPadOS device.
- A Mac receiver gives Hermes a plain local file path, which is the simplest and most robust handoff for vision analysis.

## Data flow

1. Hermes/macOS runs a trigger command:
   - `ipad-photo-request "review auth-dish UI"`
2. Trigger command calls Pushcut API.
3. Pushcut runs an iPad Shortcut.
4. Shortcut takes a photo and POSTs it to the Mac receiver:
   - URL: `http://<mac-tailscale-ip>:8787/upload`
   - Body: multipart form or raw image
   - Fields: `image`, `prompt`, `source`, `timestamp`
5. Receiver saves:
   - timestamped image: `/Users/max/Pictures/hermes-ipad-captures/YYYY-MM-DD_HHMMSS.jpg`
   - latest pointer/copy: `/Users/max/Pictures/hermes-ipad-captures/latest.jpg`
   - metadata: `/Users/max/Pictures/hermes-ipad-captures/latest.json`
6. Hermes analyses `latest.jpg` or the returned timestamped path.

## Alternatives

- Home Assistant actionable notification: good if HA is already configured, but often requires user tap/confirmation.
- iMessage/Telegram instruction: minimal setup but manual.
- iCloud Drive save + Mac folder watcher: robust and simple, but not a true “command iPad now” flow.

## Security defaults

- Bind receiver only to Tailscale/LAN where possible.
- Require a shared bearer token if any non-tailnet route exists.
- Save files under a dedicated capture directory; do not overwrite arbitrary paths from request parameters.
- Treat the image path as the interface to Hermes; do not inject untrusted request text directly into a running session without framing it as metadata.

## Hermes integration shape

Keep the first version as a command-line wrapper rather than a deep gateway/session plugin:

- `ipad-photo-request <prompt>`: trigger Pushcut and wait for a newer image.
- Return the absolute image path.
- The agent then calls vision analysis on that path in the current task.

Only add webhook/session auto-injection after the file-based flow is reliable.
