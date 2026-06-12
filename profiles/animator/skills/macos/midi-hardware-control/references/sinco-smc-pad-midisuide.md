# SINCO SMC-PAD + MidiSuite notes

Session-derived reference for integrating Max's SINCO SMC-PAD into swarm-deck/swarmy.

## Device visibility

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

`system_profiler SPMIDIDataType` may show nothing even when CoreMIDI enumeration sees the device. Use a direct CoreMIDI endpoint enumerator before concluding the device is absent.

## Hardware summary

Max described the SMC-PAD as:

```text
4 x 4 pads
mediocre RGB
knob banks
pad banks
configuration software
large paste box labelled MIDI code
Pad Calibration Mode
```

Treat it as a configurable mode/action controller, not primarily a lane/fader surface. For swarmy:

```text
APC MINI      = lanes, faders, progress/VU/status continuity
SINCO SMC-PAD = mode grid, macro actions, roundtable controls, banked params
```

## Config-first rule

Because the vendor app can set the emitted values, do not start by adapting code to random factory mappings. Define the desired app map first, then program the SMC-PAD to match it.

Important terminology:

```text
MIDI code = note number / CC number / program code for the selected mode
Velocity  = 0-127 press intensity/value
```

When saying "Note 100", mean:

```text
Type: note
MIDI code / Note: 100
Velocity: usually fixed 127 on press, 0 on release if configurable
```

Do not confuse this with setting velocity to 100.

Observed app modes:

```text
MCP
comb mcp
program
momentary
cc toggle
note
```

Changing `Type` changes the visible values, so different modes may use different record layouts/defaults.

## MidiSuite app

App found at:

```text
/Applications/MidiSuite.app
bundle id: com.sinco.MidiSuite
```

Binary strings indicate SMC-PAD support and export/import:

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

SMC-PAD Pocket appears to use:

```text
*.spp
```

Bundle resources include:

```text
/Applications/MidiSuite.app/Contents/Resources/bin/SPB.bin
/Applications/MidiSuite.app/Contents/Resources/rom1b/*.syx
```

Do not edit the app bundle in place. Copy resources or use exported `.spc` files.

## Observed PAD1 fields

After setting PAD1 to note 100, UI fields were:

```text
Type:    note
Note:    100 (E7)
MinVel:  0
MaxVel:  0
Color:   GREEN
Channel: 10
Led:     20
```

The UI exposing `Color` and `Led` suggests static configured LED colour is supported. Runtime LED control still needs a MIDI feedback test.

## `.spc` reverse-engineering workflow

A baseline export was 3539 bytes and binary data. First attempted diff after setting PAD1 note 100 produced no changed bytes, probably because the baseline already matched that state or the app did not export the changed state until Save/Save All Config.

To reverse-engineer fields:

1. Export a baseline `.spc`.
2. Change exactly one visible field.
3. Use Save / Save All Config if needed, then Export Config.
4. Binary-diff the two `.spc` files.

Best one-change tests:

```text
Note 100 -> 101, everything else unchanged
Color GREEN -> RED, everything else unchanged
Channel 10 -> 11, everything else unchanged
```

If the app exports only to `current.spc`, copy it immediately after export and before making another change.

## swarm-deck canonical-map pattern

Use a human-readable JSON profile as the source of truth, then generate/program/export vendor presets.

Example note/CC allocation that avoids most APC MINI ambiguity:

```text
Pad bank A: Notes 100-115  global controls
Pad bank B: Notes 116-131  lane groups
Pad bank C: Notes 132-147  roundtables
Pad bank D: Notes 148-163  visual/hardware modes

Knob bank 1: CC 20-27  lane/session effort or budget
Knob bank 2: CC 28-35  view/mode parameters
Knob bank 3: CC 36-43  audio/EQ/voice sensitivity
Knob bank 4: CC 44-51  judge/eval thresholds
```

If the app cannot use those exact values, update the profile first and keep a note explaining the constraint.
