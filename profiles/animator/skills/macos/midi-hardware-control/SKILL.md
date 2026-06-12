---
name: midi-hardware-control
description: "Use when integrating USB/MIDI hardware controllers with macOS apps, Python/Swift bridges, LED feedback, CoreMIDI endpoint debugging, or control-surface mappings."
---

# MIDI Hardware Control on macOS

Use this for USB MIDI controllers, control surfaces, LED feedback, faders/CCs, pads/notes, and hardware bridges for local apps.

## Approach

1. Identify the exact device model first.
   - USB product names may be generic: e.g. original Akai APC mini appears as `APC MINI`, not `APC mini mk2`.
   - Do not assume mk2/RGB protocol just because docs are easy to find.
2. Read vendor/public protocol docs before asking the user to manually press every control.
   - Manual discovery is a verification/fill-gaps step, not the first move.
   - If the controller has configuration software with editable MIDI codes, use a config-first workflow: define the app's canonical note/CC map first, program the hardware to match, then verify with CoreMIDI echo.
   - If the controller has configuration software with assignable "MIDI code" fields, switch to a **config-first** approach: define the desired app/controller note+CC map first, then program the hardware to emit it. Do not waste time reverse-engineering random factory mappings unless the config app cannot set the needed values.
   - Treat pad calibration/sensitivity as separate from MIDI mapping: calibrate for reliable deliberate taps and low accidental-trigger risk; prefer fixed velocity for command pads when available.
3. Check both USB and CoreMIDI visibility.
   - `system_profiler SPMIDIDataType` can miss useful detail.
   - Use IORegistry/System Profiler USB to confirm physical presence and MIDIServer ownership.
   - Use CoreMIDI device/entity/source/destination enumeration to confirm routable endpoints.
   - If BetterTouchTool/VDMX sees the device, use their MIDI viewer output as hard evidence; decode decimal command bytes before sending feedback (e.g. 159 = 0x9F Note On channel 16, 143 = 0x8F Note Off channel 16, 191 = 0xBF Control Change channel 16).
4. Separate three layers:
   - hardware protocol constants: note/CC/SysEx/LED velocity map
   - bridge daemon: MIDI in/out and event translation
   - app control bus: HTTP/WebSocket/state files; do not directly mutate UI from MIDI code
5. LED feedback should be derived from app truth/state, not from button presses, to avoid controller/UI split-brain.
6. For multi-surface systems, keep hardware mappings and the companion guide/editor UI generated from the same external config (JSON first if browser + Python need zero extra dependencies). Add planned devices as `enabled: false` structured entries rather than comments, so validators and guide pages can still reason about them.
7. Prefer a hardware-free dry-run renderer before sending to the device.
8. For hardware animations, do not stop at imagined glyphs or logs. Preserve a simple baseline, run real hardware, capture multi-frame camera evidence/contact sheets, then refine timing, shape, scan path, and colours based on what actually appears. See `references/hardware-animation-iteration.md`.

## macOS checks

USB visibility:

```sh
system_profiler SPUSBDataType | grep -i -A12 -B4 'APC\|Akai\|MIDI'
ioreg -p IOUSB -l -w0 | grep -i -A8 -B4 'apc\|akai\|midi'
```

Python library availability:

```sh
python3 - <<'PY'
import importlib.util
for m in ['mido','rtmidi','CoreMIDI','objc']:
    print(m, bool(importlib.util.find_spec(m)))
PY
```

If Python MIDI packages are absent, use Swift + CoreMIDI for immediate native tests without installing anything.

## CoreMIDI Swift pattern

Use Swift to enumerate devices/entities/sources/destinations. Confirm destination by display/name before sending.

See `references/apc-mini-original-vs-mk2.md` for a concrete APC mini/APC mini mk2 debugging case, VDMX template extraction notes, verified original APC MINI LED feedback values, Shift/bank/zoom interaction semantics, daily-task/resource-board mode, SwarmDeck split boundary, no-fake audio/EQ mode requirements, musically weighted 8-band defaults, and reusable CoreMIDI snippets. For zero-install APC MINI probing, copy/run `scripts/apc_mini_original_probe.swift` (`sweep`, `shift`, or `echo` modes).

See `references/apc-mini-mk2-rgb-surface.md` for the verified macOS CoreMIDI identity of APC mini mk2 (`APC mini mk2 Control` + `APC mini mk2 Notes`), its role as a high-legibility RGB/status surface in multi-controller swarmy setups, and the safe first-pass capture/LED-probe workflow.

See `references/apc-mini-original-and-mk2-swarmy-launcher.md` for the session-derived swarmy launcher details: original APC MINI latched LED reset sequence, velocity 6 full-grid flashing yellow attention state, mk2 channel-1 palette bands, day-to-day focus/dictation/silent launcher modes, and the iTerm AppleScript window-id focusing pitfall.

See `references/apc-mini-mk2-palette-and-launcher.md` for the later palette/launcher findings: mk2 input+LED output on `APC mini mk2 Control`, matrix notes 0-63 bottom-to-top, static channel-1 palette charts 0-63 and 64-127, the requirement for up to 16 distinguishable agent identity colours, and the day-to-day dictation/silent-Alfred/focus mode launcher model.

See `references/apc-mini-mk2-palette-discovery.md` for the APC mini mk2 matrix note layout, `Control` endpoint LED path, static channel-1 value charts (`0-63` and `64-127`), observed palette bands, and the preferred static-chart workflow for extracting named colours.

See `references/vdmx-apc-template-references.md` for locating/copying VDMX6 APC/APC Mini templates on macOS, using them as mapping/protocol evidence, and deciding when direct CoreMIDI capture is faster than decoding VDMX object graphs.

See `references/configurable-pad-controller-pattern.md` for the config-first pattern for assignable pad controllers with MIDI code fields, pad calibration, banked pads/knobs, multi-controller note/CC namespacing, and one-change export diffing.

See `references/direct-midi-capture-before-reverse-engineering.md` for the workflow correction learned from SMC-PAD: when the user can physically press controls, switch from slow preset reverse-engineering to short CoreMIDI JSONL capture passes. Copy/run `scripts/midi_jsonl_capture.swift` for a reusable zero-install Swift capture script.

See `references/sinco-smc-pad-midisuite.md` and `references/sinco-smc-pad-swarmy.md` for SINCO SMC-PAD / MidiSuite details: CoreMIDI endpoint names, `.spc` export clues, `MIDI code` vs velocity terminology, PAD/Knob/Glob UI sections, direct capture results, side-button candidates, LED feedback test strategy, hold-modifier macro-pad patterns, and the swarmy split where SMC-PAD is the mode/action surface while APC MINI remains the lane/fader surface. Copy/run `scripts/midi_led_test.swift` for a reusable zero-install LED feedback probe.

See `references/osc-ipad-companion-surface.md` for using OSC/iPad/iPhone as a richer soft surface alongside MIDI hardware without replacing Pidge durable transport or ACP live session control.

See `references/controller-animation-design-and-camera-refinement.md` for the reusable workflow for tiny-grid controller animations: preserve a clear baseline, add expressive variants separately, ensure arrows point in the direction of movement, and use multi-frame camera contact sheets to refine timing/effects instead of imagining the animation.

See `references/apc-mini-swarmy-controller-discovery-2026-05.md` for the latest swarmy-specific APC MINI/APC mini mk2 discoveries: original APC MINI reset-before-render requirement, velocity 6 full-grid flashing yellow attention state, mk2 Control endpoint RGB palette charts, and Max's desired day-to-day focus/dictation/silent-Alfred launcher modes.

See `references/swarmy-midi-launcher-surfaces.md` for the Swarmy day-to-day controller pattern: APC mini mk2 as RGB launcher/status grid, original APC MINI as coarse fader/task surface, SMC-PAD as mode/macro pad, plus dictation/silent/focus modes, APC mk2 palette discovery, original APC MINI semantic LED states, and the announce-run-ask-record visual test workflow.

See `references/swarmy-agent-milestones-and-task-board.md` for the agent progress/task-board contract: 8 agents × up to 8 visible milestones, overflow rollups, 64-slot task-board view, Apple Notes task-card capture, original APC MINI reset-before-render, and the three launcher modes (focus/dictation/silent-Alfred).

See `references/swarmy-deck-bench-roundtables.md` for the latest four-roundtable swarmy controller model: 4 tables × 4 seats = 16 lanes, two banks of 8 hardware channels, the deck-bench feedback/guide surface, original APC MINI six-state task-board language, and the announce-run-ask-record visual test discipline.

See `references/swarmy-midi-controller-orchestration.md` for the class-level swarmy MIDI controller orchestration pattern: original APC MINI task-board states and reset-before-render sequence, APC mini mk2 as identity/RGB surface, day-to-day focus/dictation/silent-Alfred launcher modes, natural milestone reporting, and Claude/Codex as external runtime seats rather than Hermes profiles.

See `references/swarmy-mk2-status-palette-and-config.md` for the later config-driven swarm-deck/deck-bench pattern, disabled/planned-controller entries in JSON, read-only mapping note pattern, and APC mini mk2 six-state status palette discovery (`ch7` static/solid palette, `ch15` flashing/behaviour palette; `v88` bright green, `v96` passable yellow, `v120` passable red-ish, `v127` too dim/avoid; use static labelled candidate charts and verify whether a channel encodes behaviour, not just colour/brightness).

See `references/swarmy-config-driven-deck-bench.md` for the config-first swarmy deck-bench pattern: one external JSON/YAML-derived source of truth should drive both the MIDI bridge and the web/phone feedback/editor page, with validation to prevent UI labels drifting from actual controller mappings.

See `references/swarmdeck-deckbench-coupled-feedback.md` for the correction from live SwarmDeck QA: a camera/web smoke test is not enough unless the test changes real MIDI lights and the companion page from the same runtime state, with the physical controller and connected iPad/web page captured together.

See `references/coupled-hardware-web-feedback.md` for the corrected QA pattern when a controller and web companion page are meant to mirror the same state: run a bounded script that changes physical LEDs and POSTs matching runtime state, verify both local/LAN URLs, and capture evidence that the hardware lights and page are actually connected.

See `references/swarmy-freestyle-dictation-mode.md` for the non-roundtable day-to-day freestyle mode: APC MINI modeh lane buttons cycle through focus + Voice Type start, Voice Type stop/review with recorded terminal delta, then send/init-health classification, using flashing red/yellow/green/yellow/red lane LEDs and runtime event/diff files.

See `references/swarmdeck-controller-modes-framework-2026-05.md` for the latest session-derived SwarmDeck/SWAMDEC controller modes framework: canonical state IDs, original APC MINI and APC mini mk2 six-state mappings, 4-roundtable/16-lane model, validation commands, and the phone-camera caveat that a single still cannot prove flashing LED timing.

See `references/hardware-animation-semantics-and-camera-iteration.md` for the SwarmDeck/APC mini mk2 animation correction: test movement on real hardware, compare timing/style variants, ensure directional arrows point in the direction they move (`<`, `>`, `^`, `v`), and do not blame camera framing when cells are visible.

See `references/hardware-animation-camera-iteration.md` for the hardware animation workflow learned from APC mini mk2 transition arrows: create timing/style variants, record physical camera video, inspect contact sheets, then amend the animation based on observed readability rather than imagined motion.

## Bridge design

Recommended project shape:

```text
midi_bridge/
  controllers/
    <device>.profile.json  # per-device source-of-truth map, endpoint names, calibration notes
    <device>-preset.*      # optional export from vendor config software
  layout.json              # shared notes/CC namespaces and action names
  protocol.py              # message builders and input classifiers
  state.py                 # app-state -> surface-state normaliser
  bridge.py                # mido/CoreMIDI runtime, dry-run capable
  control-events.md        # app bus event contract
```

For multi-controller setups, assign each device a role instead of making every surface duplicate every control. Example: one fader/grid controller owns lanes/progress; a configurable pad controller owns modes/actions/roundtables; a menu-bar app hosts local integration. Use device identity plus note/CC namespace to avoid collisions.

Runtime choices:

- Python `mido + python-rtmidi` is fine for the daemon when installed.
- Swift/CoreMIDI is excellent for zero-install macOS probes and direct send/receive tests.
- Browser apps should not talk MIDI directly unless WebMIDI support/permissions are explicitly part of the design.

## Pitfalls

- For physical LED/controller animations, do not stop at an imagined grid pattern or a single hard-coded timing. Implement tunable variants, record/watch the physical controller with a camera, compare contact sheets/video, and amend the default based on what is actually readable. Motion work needs evidence of timing, not just a compiled script. See `references/hardware-animation-camera-iteration.md`.
- Do not rely only on `system_profiler SPMIDIDataType`; inspect USB and CoreMIDI endpoints too.
- Do not ask the user to press every control before reading docs/protocol maps.
- Do not assume LED protocol failure from “nothing lit” after one send; verify model, endpoint, app contention, send status, channel, velocity map, dwell time, leave-on/off behaviour, and receive path. If a quick LED probe may have been too fast to observe, run one slower leave-on probe; if that still shows nothing, switch to input capture to identify actual note numbers before more LED guessing. Endpoint labels can mislead: APC mini mk2 input and LED feedback may both be on the `Control` endpoint even when a separate `Notes` endpoint exists.
- For hardware visual tests, tell the user **before** running the test what will happen, how long it will run, and exactly where to watch. Do not report “I ran it” after the fact and then ask what they saw. Use an announce → run → ask → record loop. If the user is multitasking or clarifies they were still describing an earlier test, correct the record immediately and do not attach their observation to the most recent command by default.
- For hardware animation design, assume the first implementation is only a baseline, not the answer. If the user asks for arrows/directional cues, make the glyph point in the direction of travel (`>`, `<`, `^`, `v`), not a fixed symbol moving in different directions. When asked for richer motion, preserve the baseline under a clear style name (e.g. `directional`) and add expressive variants (e.g. `arcade`) with anticipation, smear/trail, sparkle, and impact-flash effects. Camera-check multiple frames/contact sheets and refine from visible motion.
- For controller + companion-page validation, do not stop at camera/screenshot/page QA.
- For directional arrows, the glyph should normally point in the direction of travel (`>` right, `<` left, `^` up, `v` down). Preserve a simple readable baseline and add higher-energy variants under explicit style names rather than overwriting clarity with effects.
- For hardware animations, do not design solely from an imagined pattern. Run real hardware variants, watch/capture them, then amend timing, colour, and semantics based on what is visible. Directional cues should point in their movement direction by default: right `>`, left `<`, up `^`, down `v`. If the user asks to assess a live sequence, run it now in the exact order requested; do not substitute a previous recording or blame camera framing when individual cells are visible.
- For controller + companion-page validation, do not stop at camera/screenshot/page QA. The proof must include real hardware light changes and the related web/iPad feedback changing from the same state update loop. Capture both in the same physical frame when possible. If the companion page is on an iPad/second device, use the Mac's LAN IP, not `127.0.0.1`, because localhost on the iPad is not the Mac.
- When validating a controller + web/config feedback loop, the core acceptance criterion is **coupling**, not separate screenshots: change the physical lights and the companion page/runtime state in the same bounded run. A camera capture that shows only lights, or a browser screenshot that shows only the page, is not sufficient. If the page is on another device, do not use `127.0.0.1`; bind the server to a LAN-reachable host and load `http://<mac-lan-ip>:<port>/...` before claiming combined visual proof.
- For broad LED/note discovery, prefer chunked one-at-a-time ranges over fast full-bus sweeps: run one octave/range, ask what moved, then continue. If the user asks for “octave by octave” or “across one at a time,” stop any broad sweep and switch to bounded range probes immediately. Separate matrix pads from non-matrix/mode lights in notes; name and map those classes independently.
- If LED output is visible but too dim to be useful, stop repeating grid mapping and move to brightness/protocol discovery: compare channels on a known note, lay channel variants side-by-side if possible, compare destinations, then consult/document the model-specific RGB protocol. For APC mini mk2, channel 1 note-on can be cat-burglar dim; channel sweeps may be noticeably better. Do not keep sending the same values over and over: change the candidate values and make the test scorable (e.g. one known cell, 10 numbered channel/velocity candidates, 1-2 seconds each; user counts or videos and reports best value). When a palette spans many values, prefer a static full-grid chart (`value = cell index` / `value = cell index + offset`) so the user can photograph and compare the whole palette at once. Also verify whether a MIDI channel encodes behaviour, not only colour/brightness: on APC mini mk2, `ch7` produced static/solid states while `ch15` produced flashing variants, so a “static candidate” sent on the wrong channel will keep flashing even after clears.
- If a controller appears to ignore new LED states, test for latched/stale state before declaring notes dead or mappings wrong: send explicit Note Offs, then Note On velocity 0, pause, then the desired state. The original APC MINI needed this reset-before-render sequence before velocity 6 reliably made all grid pads flash yellow. For palette discovery, prefer static 64-cell value charts over animations: fill the matrix with values 0-63, then 64-127, photograph/inspect, and extract named status/identity palettes. Keep status colours (8-10 semantic states) separate from identity colours (target up to 16 distinguishable agents/lanes). If animation is still hard to judge, switch to static full-grid value charts (e.g. values 0-63, then 64-127) and have the user photograph/describe coordinates; static charts compare many palette candidates at once and avoid timing ambiguity. For colour palette discovery, prefer static whole-grid value charts over animations: render `0-63`, then `64-127`, leave the chart on, ask for a photo/description, and extract named palette values from row/column coordinates. Treat APC mini mk2 `0-63` and `64-127` as separate palette bands, not a single smooth brightness ramp.
- BetterTouchTool can see USB MIDI devices through CoreMIDI; that confirms presence but not necessarily LED feedback mapping. Its MIDI viewer is still useful for raw command/note/CC values.
- Decode raw decimal MIDI commands before choosing an output channel: `Note On` 159 means status byte `0x9F` (channel 16), not a note number. But treat app-specific viewers like BTT as partial evidence: confirm with a direct CoreMIDI input monitor and any known app templates before changing output channel assumptions.
- For original APC MINI, local VDMX templates are a strong source of truth: extract embedded `pluginSnapData`/`layerSnapData` binary plists and inspect `stateSender`, `dataSender`, `staticVel`, `clipState`, `src`, and `echNm2` before blind LED sweeps.
- For configurable controllers such as SINCO SMC-PAD, prefer a config-first workflow: define the app's canonical note/CC map, program those values in the vendor app, export the preset, then verify with CoreMIDI echo. Do not waste time adapting code to arbitrary factory mappings when the hardware can be made to emit exactly what the app wants.
- Do not over-invest in vendor preset reverse-engineering when the device is connected and the user can press controls. If manual capture would be faster, run a short MIDI JSONL capture and parse the results first; reverse-engineer `.spc`/`.syx` later only for generated presets. Prefer multiple short labelled passes (pads only, knobs/faders only, side/transport buttons only) over one long ambiguous “press everything” capture when physical labels matter. If the user says they could have pressed every button by now, immediately switch to direct capture/probe mode.
- For macro-pad/controller design, treat side/transport buttons as possible hold modifiers even if their LEDs are not controllable. Test LEDs separately; if side buttons do not light but pads do, use side buttons for unlit mode/broadcast modifiers and pads/RGB surfaces for visual feedback. If side-button LEDs do respond, promote them to persistent transport/mode state indicators (e.g. play green, pause/stop red) and use hold+pad combinations for broadcast/macro commands.
- Use bounded, tracked LED loops for observation windows; do not leave indefinite hardware-light tests running. Start with all plausible destinations/channels/velocities, then narrow to the visible responder.
- In MIDI config apps, distinguish `MIDI code` (note/CC/program number) from velocity (0-127 press value). Keep velocity fixed/non-semantic for command pads unless deliberately using pressure/velocity.
- For vendor preset formats (`.spc`, `.syx`, etc.), avoid editing app bundles directly. Copy resources or export configs, make one known visible change at a time, then binary-diff exports to locate fields. Also press the app's Save/Save Config/Save All Config if export does not reflect visible edits.
- Modal palettes can make MIDI config apps feel frozen; check for floating colour pickers or dialogs before assuming the app crashed.
- USB MIDI is still MIDI on macOS; do not confuse absence of 5-pin DIN cables with absence of MIDI.
