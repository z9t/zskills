# Coupled hardware + web feedback validation

Use this when testing SwarmDeck/Deck-Bench or any controller surface where physical LEDs and a companion web/config page are meant to represent the same state.

## Required proof shape

Do not stop at either half alone:

- Hardware-only proof is insufficient: changing controller LEDs without changing the web/runtime page does not validate the feedback loop.
- Web-only proof is insufficient: DOM/API/screenshot checks without changing the physical lights do not validate the controller surface.
- Camera-only proof is insufficient if the page is not actually loaded and connected.

A valid smoke test should perform one bounded coupled run:

1. Announce the physical test before running it: controller, cells, sequence, duration, where Max should watch.
2. Start/verify the Deck-Bench server.
3. If a second device/browser is visible to the camera, expose the server on the Mac LAN IP as well as localhost. `127.0.0.1` on an iPad/phone means that device, not the Mac.
4. Run a script that changes physical LEDs and POSTs matching runtime state to the web server on each step.
5. Capture/verify the web page state after the run.
6. Capture the physical hardware. The frame should include both the controller lights and, where intended, the connected page. If the page shows a connection error, report that as a failed combined visual proof and fix the URL/bind address.
7. Record the command log: MIDI destination, per-step note/channel/velocity/state, and HTTP status for each web update.

## Practical pattern

For APC mini mk2 + Deck-Bench:

- Use destination `APC mini mk2 Control`.
- Use human-facing cells 1-8 left-to-right while code sends notes 0-7.
- Confirmed status palette:
  - channel 7 = static/solid variants
  - channel 15 = flashing variants
  - velocity 88 = green
  - velocity 96 = yellow
  - velocity 120 = red-ish
  - avoid velocity 127 for status states
- Clear the matrix first by sending Note On velocity 0 and Note Off across notes 0-63 / channels 1-16.
- For each step, send the MIDI light update and POST matching runtime JSON (`currentMode`, `activeLane`, `selectedController`, `validationState`, `message`, lane states) to Deck-Bench.
- Make Deck-Bench poll runtime JSON (or use websocket/SSE later) so external hardware bridge updates appear without pressing Reload.

## LAN URL pitfall

If camera shows a browser/device with `Safari can't open the page` while the Mac-local screenshot works, check the URL:

- Mac-local URL: `http://127.0.0.1:<port>/...`
- Other device on same network: `http://<mac-lan-ip>:<port>/...`

Bind the server to `0.0.0.0` for LAN testing, then verify both local and LAN URLs return 200 before rerunning the light sequence.

## Evidence to save

- A run log with every MIDI and HTTP step.
- A browser screenshot of the final runtime state.
- A physical camera capture of the controller; if possible, include the connected page in the same shot.
- A short note distinguishing what the still proves (visible lit states) from what it cannot prove (flashing timing). Use video/repeated captures for flashing timing.
