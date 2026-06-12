---
name: cross-device-visual-feedback
description: Build camera/screenshot feedback loops between iPhone/iPad and a Hermes/macOS session — Shortcuts, Pushcut, Tailscale receivers, file watchers, and vision analysis handoff. Use when the user wants an external device to capture photos/screenshots of code, UI, hardware, or room state and send them back for agent feedback.
---

# Cross-device Visual Feedback

Use this when Max wants a Hermes/macOS session to request a photo or screenshot from an iPhone/iPad and use it for feedback on code, UI, hardware, or physical setup changes.

## Preferred architecture

1. Keep the agent side file-based and deterministic.
   - A Mac receiver saves images to a stable folder such as `/Users/max/Pictures/hermes-ipad-captures/`.
   - Maintain a `latest.jpg` symlink/copy plus optional `latest.json` sidecar.
   - Hermes analyses the saved local file path with vision tools after the file exists.
2. Use the iOS device as the camera worker.
   - iOS will not reliably allow arbitrary silent remote camera control without an explicitly configured automation bridge.
   - Build an iOS Shortcut that takes a photo/screenshot and POSTs it back to the Mac receiver.
3. Trigger the Shortcut through the least-manual bridge available.
   - Best fully remote option: Pushcut Automation Server running on the iPad.
   - Good semi-manual option: Home Assistant actionable notification that launches/requests the Shortcut.
   - Low-setup/manual option: iMessage/Telegram prompt or a Shortcut that saves to iCloud Drive for a Mac watcher.
4. Prefer Tailscale/LAN endpoints over public exposure.
   - Receiver binds to localhost/LAN/Tailscale only.
   - If exposed beyond the tailnet, require a shared token or signed one-shot request.
5. Design the Hermes command as request → wait → analyse.
   - `ipad-photo-request "review UI"` triggers the device.
   - It waits for a new image or returns the saved path.
   - The agent then runs vision analysis on that path and reports feedback in the current session.

## Implementation notes

- Mac receiver can be a tiny Python HTTP server accepting multipart or raw JPEG POSTs.
- iOS Shortcut steps: Take Photo → Get Contents of URL → POST image plus prompt/timestamp metadata.
- If using Pushcut, Hermes/Mac calls the Pushcut API; Pushcut runs the Shortcut locally on the iPad.
- Avoid pretending this is normal remote camera control. The durable fact is the bridge pattern: pre-authorised iOS automation posts media to a Mac endpoint.

## Verification checklist

- Confirm the trigger path independently starts the Shortcut.
- Confirm the receiver writes a new timestamped image.
- Confirm `latest.jpg` points to or copies the newest image.
- Confirm metadata sidecar records prompt/source/timestamp.
- Confirm Hermes can analyse the saved file path.
- If running over Tailscale, verify the iPad can reach the Mac Tailscale IP and the receiver port.

## References

- `references/ipad-photo-feedback-loop.md` — concrete Pushcut/Shortcut/Tailscale receiver design for a Hermes session requesting a photo and analysing it.
