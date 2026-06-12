# SINCO SMC-PAD config-first mapping notes

Use when integrating a configurable pad/knob MIDI controller whose vendor app can set emitted values.

## Device facts from swarmy session

CoreMIDI exposed the SMC-PAD as:

```text
SINCO SMC-PAD-Private
SINCO SMC-PAD-Master
SINCO Port 3
```

MidiSuite app:

```text
/Applications/MidiSuite.app
bundle id: com.sinco.MidiSuite
```

MidiSuite strings/resources indicate:

```text
SMC_PAD
SPC File(*.spc)
Pad Calibration Mode
Midi Code
Midi Code View
Export Config
Import Config
Save All Config / Save Config persistence step
```

Likely export format for full SMC-PAD is `*.spc`; SMC-PAD Pocket mentions `*.spp`.

## Important workflow correction

If the vendor app can set MIDI codes directly, do not spend too long reverse-engineering factory mappings first. Define the desired app map, program the controller to emit it, then verify with a MIDI monitor.

For this class of controller:

```text
MIDI code = note number / CC number / program code field
Velocity  = 0-127 press intensity/value
```

So `Note 100` means:

```text
mode: note
MIDI code: 100
velocity/value: normally fixed 127 on press, 0 on release
```

It does not mean set velocity to 100.

## MidiSuite UI sections observed

```text
PAD        selected pad editor, e.g. PAD1
Knob       selected knob editor, e.g. Knob1
Bracket/arrow-looking control  another physical button/control family
Glob       global/preset/performance/arpeggiator-ish settings
```

Modes/options seen:

```text
MCP
comb mcp
program
momentary
cc toggle
note
```

PAD1 fields observed:

```text
Type:    note
Note:    100 (E7)
MinVel:  0
MaxVel:  0
Color:   GREEN
Channel: 10
Led:     20
```

Bracket/arrow control observed:

```text
Type:    note
Note:    46
MinVel:  0
MaxVel:  0
Led:     255
Channel: 1
```

Glob fields seen:

```text
Presets
Pad After Touch
Pad Curve
Time
Tempo
Sync
Octave
Latch
Save
Export
Import
Reset
```

Avoid changing Glob/pad calibration while reverse-engineering per-pad records unless deliberately testing global state.

## Reverse-engineering `.spc` safely

The export may not update exactly when expected: edits, Save, Save All Config, and Export can each affect staged/device/file state. Do not infer causality from a delayed export.

Controlled workflow:

```text
1. Snapshot hashes/timestamps of exported files.
2. Change exactly one visible field.
3. Press Save / Save Config / Save All Config if the app requires it.
4. Export Config immediately.
5. Copy the exported file immediately.
6. Diff against the prior export.
```

A session diff found two bytes changed between two `.spc` files at offsets 3123 and 3125, with offset 3125 changing to decimal 101, but provenance was uncertain. Treat field meanings as hypotheses until confirmed by controlled Save+Export tests.

## Direct capture beats over-analysis

If the user can press controls, create/run a CoreMIDI input monitor and have them press through banks. This is faster than reverse-engineering binary presets for v0 mapping.

Suggested press-through order:

```text
Pad bank A: pads 1-16 left-to-right/top-to-bottom
Pad bank B: pads 1-16
Pad bank C: pads 1-16
Pad bank D: pads 1-16
Knob bank 1: knobs 1-8 clockwise/counter-clockwise
Knob bank 2: same
Knob bank 3: same
Knob bank 4: same
Bracket/arrow control
Any extra physical buttons
```

For live mapping, log JSONL with timestamp, source endpoint, status kind, channel, note/velocity or CC/value. Keep preset reverse-engineering as a later step for programmatic preset generation.

## macOS pitfall

MidiSuite colour editing can open the floating macOS `Colours` window. It may intercept input and make MidiSuite feel frozen. Close the `Colours` palette (red close dot or Cmd-W) before assuming the app is hung.
