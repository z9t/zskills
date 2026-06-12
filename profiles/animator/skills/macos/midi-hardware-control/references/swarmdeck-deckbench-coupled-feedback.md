# SwarmDeck Deck-Bench coupled hardware/web feedback

Use this when validating SwarmDeck / SWAMDEC controller work where a web/iPad companion page is supposed to reflect real MIDI hardware light state.

## Core correction from live session

Do not treat a web-page smoke test, a screenshot, or a camera capture as sufficient unless the test actually changes the physical controller lights and the companion page from the same runtime state.

The target proof is:

1. Send real MIDI LED messages to the controller.
2. Update the web/runtime state in the same step loop.
3. Show/capture the physical controller and the companion web page together.
4. Verify the page visible in the camera is connected, not a stale browser error.

## Proven pattern

For APC mini mk2 + Deck-Bench:

- MIDI destination: `APC mini mk2 Control`.
- Status palette:
  - static states on channel 7
  - flashing variants on channel 15
  - v88 green
  - v96 yellow
  - v120 red-ish
  - avoid v127 for status brightness
- Runtime API: `POST /api/runtime` for every animation step.
- Web UI should poll `/api/runtime` and render `runtime.hardwareCells` when present.
- Active hardware cell should be visually marked on the web grid so the user can compare controller cell and iPad cell.

## LAN/iPad URL pitfall

If the companion page is displayed on an iPad or another device visible to the camera, `127.0.0.1` points to that device, not the Mac running the Deck-Bench server.

Keep both routes working:

```text
Mac-local: http://127.0.0.1:<port>/deckbench/index
Device/iPad: http://<mac-lan-ip>:<port>/deckbench/index
```

Run the server on all interfaces when a second device must load it:

```sh
SWARMDECK_DECK_BENCH_HOST=0.0.0.0 node deck-bench/server.mjs
```

Then verify both URLs return 200 before the visual test.

## Announce/run/capture loop

Before running the test, tell Max exactly:

- which controller to watch,
- which cells/rows to watch using human-facing numbering,
- how long it will run,
- what the web/iPad page should change at the same time.

Then run one bounded animation, capture evidence, and report what actually changed. Do not ask for camera feedback after running only a web-only test.

## Good showcase sequence

A useful coupled demo is:

1. Clear grid.
2. Bottom-row lane warmup left-to-right.
3. Diagonal/comet sweep across 8×8 grid.
4. Semantic task-board fill using `empty`, `unworked`, `soft_waiting`, `blocked`, `hard_blocked`, `complete`, `ready_handoff`.
5. Final ready-handoff stripe held for inspection.

Every animation step should update both the MIDI light and the runtime/web state.

## Evidence standard

Acceptable final evidence:

- command log showing MIDI destination and HTTP 200 runtime posts,
- web screenshot showing final runtime message/current mode/controller,
- physical camera capture showing the controller lights and the connected companion page in the same frame.

Still images can verify visible light states and page connection. They cannot prove flash timing; use repeated captures/video/motion tooling for flash timing claims.
