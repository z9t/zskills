# SINCO SMC-PAD / MidiSuite notes

Session-derived reference for integrating the SINCO SMC-PAD as a configurable swarm-deck controller on macOS.

## Device identity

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

Treat the SMC-PAD as a configurable companion to APC MINI:

```text
APC MINI      = lane/fader/progress/VU surface
SINCO SMC-PAD = 4x4 action/mode/roundtable pad surface with knob banks and pad banks
```

## Configuration app

App found:

```text
/Applications/MidiSuite.app
bundle id: com.sinco.MidiSuite
```

Useful app binary strings / UI clues:

```text
Smc-Pad
SMC_PAD
SPC File(*.spc)
Pad Calibration Mode
Midi Code
Midi Code View
Export Config
Import Config
Save successfully!
Successful recovery. Click [Save All Config] to make it persistent
```

Likely export format for full SMC-PAD:

```text
*.spc
```

SMC-PAD Pocket mentions:

```text
*.spp
```

Bundle resources worth copying for analysis, not editing in-place:

```text
/Applications/MidiSuite.app/Contents/Resources/bin/SPB.bin
/Applications/MidiSuite.app/Contents/Resources/rom1b/*.syx
```

The `.syx` files are SysEx-shaped blobs of 4104 bytes starting with `f0 43 00 09 20 00 ...` and ending with `f7`.

## Config-first rule

If the app exposes a large `MIDI code` field and per-control fields, define the desired controller map in the project first and program the SMC-PAD to match it. Do not build the app around random factory defaults unless export/programming is impossible.

Terminology correction:

```text
MIDI code = note number / CC number / program code field
Velocity  = 0-127 press intensity/value
```

So `Note 100` means:

```text
Type/mode: note
MIDI code: 100
Velocity: usually fixed 127 on press, 0 on release if configurable
```

It does not mean set velocity to 100.

Available modes seen in the app:

```text
MCP
comb mcp
program
momentary
cc toggle
note
```

Changing Type can change the visible values, so type/mode likely changes record shape/defaults. For ordinary action pads, prefer `note`; for knobs, use the mode that emits CC.

## UI sections observed

```text
PAD        selected pad editor, e.g. PAD1
Knob       selected knob editor, e.g. Knob1
Bracket/arrow-looking control  another physical button/control family
Glob       global/preset/arpeggiator-style settings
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

Avoid changing Glob/pad calibration while reverse-engineering per-pad records; it dirties global fields and makes diffs noisy.

PAD1 fields observed after setting note 100:

```text
Type:    note
Note:    100 (E7)
MinVel:  0
MaxVel:  0
Color:   GREEN
Channel: 10
Led:     20
```

A third bracket/arrow-looking control showed:

```text
Type:    note
Note:    46
MinVel:  0
MaxVel:  0
Led:     255, likely white/full/all
Channel: 1
```

## Export/diff workflow

Export timing alone is not reliable evidence. MidiSuite may update exported/staged files on edit, on Save, or on Export. Use a controlled workflow:

```text
1. Snapshot Desktop `.spc` hashes.
2. Change exactly one visible field.
3. Snapshot hashes again.
4. Press Save / Save Config / Save All Config if available.
5. Snapshot hashes again.
6. Export Config.
7. Immediately copy and diff the exported file.
```

Do not infer causality from delayed exports.

## Known `.spc` facts from one session

Baseline export:

```text
/Users/max/Desktop/current.spc
size: 3539 bytes
sha256: af42d77efca782bfe6f4e48e773d42ed30167299d3e4303918e7d00c9c4648e3
```

Later file:

```text
/Users/max/Desktop/current+2.spc
size: 3539 bytes
sha256: a4521bc796724bb36f4d8c61dceb06bc1d7092963155e801e63a48f78a07066b
```

These differed at exactly two offsets:

```text
offset 3123: 0x04 -> 0x00
offset 3125: 0x1c -> 0x65 / decimal 101
```

Context:

```text
before: 00 00 00 00 00 00 04 09 1c 00 7f 00 ff 88 1c 00 00
after:  00 00 00 00 00 00 00 09 65 00 7f 00 ff 88 1c 00 00
```

Hypotheses only until controlled diff confirms:

```text
offset 3123 may be type/mode
offset 3124 may be zero-based channel
offset 3125 may be MIDI note/code
offset 3127 may be velocity/value 127
offset 3129 may be LED/colour/full 255
```

## macOS modal pitfall

Changing colour can open the floating macOS `Colours` palette. It may sit above MidiSuite and intercept input, making MidiSuite feel semi-frozen. Close the `Colours` window (red close dot or Cmd-W) before assuming MidiSuite is hung.
