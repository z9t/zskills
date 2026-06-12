# SINCO SMC-PAD in swarmy / swarm-deck

Session learning: Max added a second MIDI controller to swarmy alongside the original APC MINI.

## Device identity

CoreMIDI endpoints observed on macOS:

```text
Sources:
- SINCO SMC-PAD-Private
- SINCO SMC-PAD-Master
- SINCO Port 3

Destinations:
- SINCO SMC-PAD-Private
- SINCO SMC-PAD-Master
- SINCO Port 3
```

User-described hardware:

```text
4 x 4 pads
mediocre RGB
knob banks
pad banks
side/transport-style buttons
configuration software available
```

## Design implication

Do not treat the SMC-PAD as another APC MINI. Use a multi-controller model:

```text
APC MINI              = lane/fader/progress/VU surface
SINCO SMC-PAD         = mode/action/macro/banked-control surface
future colourful pad  = high-legibility colour/status grid
```

The SMC-PAD is especially useful as a mode changer / bank controller for the other surfaces: it can select what the APC MINI or a future colourful RGB controller is currently showing/controlling, rather than competing with them.

Because the SMC-PAD has configuration software, prefer configuring the controller to emit the desired swarm-deck MIDI map rather than baking arbitrary factory mappings into the bridge.

## Proposed SMC-PAD role

Use the 4x4 pads for mode/function actions:

```text
Row 1: select        send          dictate       stop
Row 2: swarm-bench   swarm-bar     swarm-deck    sync
Row 3: backend-rt    web-rt        controller-rt judge
Row 4: pidge-inbox   handoff       eval          panic-safe-stop
```

Use knob banks for:

```text
Bank 1: lane/session effort or budget
Bank 2: view/mode parameters
Bank 3: audio/EQ/voice visualization sensitivity
Bank 4: judge/eval thresholds or review intensity
```

Use side buttons as persistent mode/modifier controls if their press events are stable:

```text
left/right style buttons     = mode previous / mode next
play/pause/record style row  = run/pause/record-map or panic-safe-stop
hold-modifier pattern        = hold side button + press pad to broadcast/macro
```

Example macro semantics:

```text
hold SEND-ALL side button + press pad/select lane = send message/broadcast to selected/all agents
hold MODE side button + turn knob                  = change what APC/RGB surface controls
hold RECORD/MAP side button + press hardware       = enter mapping/capture mode
```

## Discovery workflow

1. Enumerate CoreMIDI endpoints and confirm whether input arrives on Private, Master, or Port 3.
2. If the user can physically press controls, prefer short direct capture passes before reverse-engineering presets.
3. Echo all 16 pads in every pad bank.
4. Echo all knobs in every knob bank.
5. Echo side/transport buttons separately.
6. Test RGB/LED feedback: note velocity, CC, SysEx, or config-software-only.
7. Save/export the vendor configuration preset if available.
8. Store the final map as a controller profile, not hard-coded behaviour.

## Direct capture results from this session

A direct CoreMIDI capture was more useful than continuing to infer `.spc` fields. The practical lesson: when the user can press controls, capture first and reverse-engineer preset files later.

Observed first-pass behaviour:

```text
Port 3 carried most factory pad/button/knob events.
Pads/buttons emitted Note On/Off on channel 1.
Knobs emitted Pitch Bend streams by channel, not CC, until reconfigured.
Private/Master carried the specifically configured PAD1 note event.
```

Likely side/other buttons captured near the end of the pass:

```text
note 46  ch1 vel127
note 47  ch1 vel127
note 94  ch1 vel127
note 93  ch1 vel127
note 95  ch1 vel127
```

Max suspected the five side buttons may correspond to something like:

```text
left arrow
right arrow
play
pause
record / circle
```

Do not assume that order until a labelled side-button-only pass confirms it.

Good uses for these side buttons:

```text
APC mode previous/next
future RGB mode previous/next
combined-view modifier
safe stop / panic
capture/map-record toggle
hold-to-broadcast macro modifier
```

If exact physical labels matter, run short labelled passes instead of one long all-controls pass:

```text
pads only: rows left-to-right/top-to-bottom
knobs only: one bank at a time, left-to-right
side buttons only: one clear pass
```

## LED / light feedback testing

When testing whether SMC-PAD lights are runtime-controllable, send harmless Note On/Off patterns to all candidate SINCO destinations and ask the user to observe. Do not infer failure from one miss: side buttons may be non-lit, pads may use a different destination/channel, or LED feedback may use a SysEx/vendor protocol.

Initial LED test pattern used the likely side-button notes:

```text
notes:      46,47,94,93,95
channel:    1
velocities: 1,20,40,64,100,127
outputs:    SINCO SMC-PAD-Private, SINCO SMC-PAD-Master, SINCO Port 3
```

If side buttons do not light but pads do, design side buttons as unlit modifiers and use pads/future RGB controller for visual feedback.

If a configured pad is being tested, target its configured route, e.g. the PAD1 test state observed in the session:

```text
note:    101
channel: 10
source:  Private/Master for press events
```

Later observation in this session confirmed runtime LED feedback is possible for at least some controls:

```text
PAD1 was off before a Note On LED test and turned on during/after the test.
Play, pause, and stop side/transport LEDs responded.
Play = green.
Pause = red.
Stop = red.
```

Design implication:

```text
SMC-PAD can be a real macro/mode pad, not input-only.
Use side/transport buttons as visible hold modifiers or persistent mode state where possible.
Example: hold play/green + pad = broadcast/send; hold pause/red + pad = queue/defer; hold stop/red + pad = stop/panic-safe-stop.
```

For repeatable LED probing, copy/run `scripts/midi_led_test.swift` with destination, notes, channels and velocities set for the current controller. Keep LED loops bounded and process-tracked.

## swarmy file locations from this session

```text
/Users/max/Documents/Code/swarm-suite/swarm-deck/controllers/sinco-smc-pad.profile.json
/Users/max/Documents/Code/swarm-suite/swarm-deck/docs/multi-controller-model.md
/Users/max/Documents/Code/swarm-suite/swarm-deck/controllers/sinco-smc-pad/captures/smc-pad-capture-20260528-report.md
/Users/max/Documents/Code/swarm-suite/swarm-deck/controllers/sinco-smc-pad/led-feedback-tests.md
```
