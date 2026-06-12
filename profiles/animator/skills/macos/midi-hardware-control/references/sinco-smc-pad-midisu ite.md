# SINCO SMC-PAD / MidiSuite notes

Session-derived reference for integrating the SINCO SMC-PAD as a configurable swarm-deck controller on macOS.

## Device visibility

CoreMIDI endpoints observed:

```text
Sources:
SINCO SMC-PAD-Private
SINCO SMC-PAD-Master
SINCO Port 3

Destinations:
SINCO SMC-PAD-Private
SINCO SMC-PAD-Master
SINCO Port 3
```

`system_profiler SPMIDIDataType` may be empty while CoreMIDI enumeration still sees the device. Prefer direct CoreMIDI enumeration when System Profiler is inconclusive.

## Config app

App found:

```text
/Applications/MidiSuite.app
bundle id: com.sinco.MidiSuite
```

Useful app strings/resources observed:

```text
Smc-Pad
SMC_PAD
SPC File(*.spc)
Pad Calibration Mode
Midi Code
Midi Code View
Export Config
Import Config
Save All Config
```

Bundle resources worth copying for analysis, not editing in place:

```text
/Applications/MidiSuite.app/Contents/Resources/bin/SPB.bin
/Applications/MidiSuite.app/Contents/Resources/rom1b/*.syx
```

The bundled `.syx` files are SysEx-shaped blobs (start `f0 43 00 09 20 00`, end `f7`, about 4104 bytes), but the best user-editable template path is the app's exported `.spc` config.

## Config-first rule

If the controller app exposes a large `MIDI code` field, do not start by adapting software to factory mappings. Define the desired app map first, then program the SMC-PAD to emit it.

Terminology:

```text
MIDI code = note number / CC number / program code field
Velocity  = 0-127 press intensity/value
```

So `Note 100` means:

```text
mode: note
MIDI code: 100
velocity/value: preferably fixed 127 on press, 0 on release
```

It does not mean set velocity to 100.

Observed mode options included:

```text
MCP
comb mcp
program
momentary
cc toggle
note
```

Use `note` for ordinary action pads unless a toggle behaviour is specifically required. Use a CC/continuous mode for knobs.

## SMC-PAD swarm-deck role

The SMC-PAD has 4x4 pads, mediocre RGB, knob banks, pad banks, and pad calibration mode. Treat it as complementary to APC MINI:

```text
APC MINI = lane/fader/progress/VU surface
SMC-PAD  = mode grid, macro actions, banked controls, roundtable/eval controls
```

Mediocre RGB is still useful for rough status, but do not rely on exact colour alone. Pair colour with position, blink, and app state.

## Suggested canonical ranges

Avoid the APC MINI's busy low note range and note 64-71/98 where practical. If possible, configure SMC-PAD pads to:

```text
Pad bank A: notes 100-115  global controls
Pad bank B: notes 116-131  lane groups
Pad bank C: notes 132-147  roundtables
Pad bank D: notes 148-163  visual/hardware modes

Knob bank 1: CC 20-27  lane/session effort or budget
Knob bank 2: CC 28-35  view/mode parameters
Knob bank 3: CC 36-43  audio/EQ/voice visualization sensitivity
Knob bank 4: CC 44-51  judge/eval thresholds/review intensity
```

For command pads, prefer fixed velocity 127 and treat velocity as non-semantic. App state should drive LED feedback.

## Export/diff workflow

1. Export current config from MidiSuite as baseline `.spc`.
2. Copy the baseline into the project/preset folder and record size + sha256.
3. Make exactly one known change in MidiSuite, e.g. top-left pad:

```text
mode: note
MIDI code: 100
```

4. Export again as a second `.spc`.
5. Binary-diff the two `.spc` files to identify offsets for mode/code fields.

Keep the app bundle untouched. Work from exported `.spc` files and store a human-readable companion map JSON/MD next to the binary preset.

## Pad calibration

Treat pad calibration separately from MIDI mapping. Goals:

- deliberate taps trigger reliably;
- desk bumps do not trigger;
- fixed or predictable velocity if available;
- momentary press/release for command pads unless toggle behaviour is intentional.
