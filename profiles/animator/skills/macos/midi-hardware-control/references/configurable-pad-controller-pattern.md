# Configurable pad controller pattern

Use this for MIDI controllers with vendor software that lets pads/knobs emit user-chosen notes, CCs, channels, colours, or banks.

## Principle

Prefer config-first over factory-map adaptation.

```text
app/workflow defines canonical map
vendor config app programs hardware to emit that map
bridge verifies with CoreMIDI echo
runtime derives LEDs from app truth
```

Do not spend the first hour discovering arbitrary factory defaults if the hardware can be made to emit exactly what the app wants.

## Recommended controller profile shape

```json
{
  "id": "device-id",
  "coreMidi": {
    "sources": [],
    "destinations": [],
    "preferredInput": "",
    "preferredOutput": ""
  },
  "hardware": {
    "pads": "4x4",
    "knobs": "banked",
    "padBanks": "yes",
    "configurationSoftware": "available"
  },
  "midiStandard": {
    "padMessage": "Note On/Off",
    "knobMessage": "Control Change",
    "velocity": "fixed/non-semantic for command pads"
  },
  "configuredMapping": {
    "padBanks": {},
    "knobBanks": {}
  }
}
```

## Workflow

1. Detect CoreMIDI endpoints.
2. Define app action names and note/CC ranges.
3. Choose non-overlapping note/CC namespaces, or namespace by device id if overlap is unavoidable.
4. Program the vendor app fields.
5. Calibrate pads separately from action mapping.
6. Export the vendor preset/config file into the project.
7. Verify with CoreMIDI echo.
8. Only then bind app actions.

## Terminology guardrail

In many vendor apps:

```text
MIDI code = note number / CC number / program number
velocity  = 0-127 intensity/value
```

Do not conflate them. `Note 100` means a note/code value of 100, not velocity 100.

## Export diffing

When the vendor config format is binary:

1. Export a baseline.
2. Change exactly one visible field.
3. Save/persist inside the app if necessary.
4. Export again.
5. Binary-diff the two files.
6. Repeat for note/code, channel, colour, LED, type, velocity.

If the second export is identical, the baseline may already have that value, or the app may require Save / Save Config / Save All Config before Export.

Do not infer causality from export timing alone. Some vendor apps auto-save, stage edits internally, or update exported files before/after the user-visible Export action. For controlled reverse engineering, snapshot file hashes around each UI action:

```text
hash current export
change one field
hash again
press Save / Save Config / Save All Config
hash again
Export Config
hash again and immediately copy the result
```

This distinguishes edit-time persistence, save-time persistence, and export-time persistence without blaming the user or over-reading the timeline.

## LED policy

Treat configured/static colour support and runtime LED feedback as separate questions.

```text
Configured colour in vendor app = likely static pad colour
Runtime LED control from bridge = must still be proven by MIDI output tests
```

For mediocre RGB devices, use colour as a hint only. Pair colour with position, blink, and UI state for critical semantics.
