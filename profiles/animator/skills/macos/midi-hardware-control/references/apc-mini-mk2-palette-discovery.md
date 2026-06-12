# APC mini mk2 palette discovery notes

Session-derived reference for APC mini mk2 RGB/status-surface discovery on macOS.

## CoreMIDI identity

APC mini mk2 exposes both sources and destinations:

```text
APC mini mk2 Control
APC mini mk2 Notes
```

For this hardware, useful input capture and LED feedback both responded on:

```text
APC mini mk2 Control
```

Do not assume the `Notes` endpoint is the LED output path just because it sounds like the pad endpoint.

## Matrix note layout

Confirmed with one-at-a-time range tests:

```text
matrix notes: 0-63
layout: left-to-right, bottom-to-top
note = rowFromBottom * 8 + colFromLeft
where rowFromBottom and colFromLeft are zero-based

bottom row: notes 0-7
second row: notes 8-15
...
top row: notes 56-63
top-right: note 63
```

The same physical mapping is useful for static value charts: bottom-left is the first value in the chart, then left-to-right and bottom-to-top.

## LED protocol lessons

Simple channel-1 note-on at velocity 127 can be visible but dim (`cat burglar` dim). Do not conclude LED feedback is poor until testing channel/velocity combinations and static value charts.

Important finding:

```text
Destination: APC mini mk2 Control
Channel 1 values 0-127 produce structured colour palettes.
Values 0-63 and 64-127 are different palette bands, not one smooth brightness ramp.
```

Useful commands from swarm-deck:

```sh
npm run apc-mk2:led:static-values-0-63
npm run apc-mk2:led:static-values-64-127
```

Both render static charts, not animations:

```text
0-63 chart: bottom-left value 0, top-right value 63
64-127 chart: bottom-left value 64, top-right value 127
```

## Visual findings

The 0-63 chart showed a structured rainbow/spectrum pattern:

```text
right-side columns: blue -> violet -> purple/pink progression
middle columns: green -> cyan -> blue
left/lower regions: red/orange/yellow/green candidates
some cells: pale/off-white or washed out
```

The 64-127 chart showed a different mixed pastel/bright pattern, with many status-useful colours:

```text
red / coral
orange / tan
yellow
green / lime
cyan
blue
violet / purple
magenta / pink
pale blue / white-ish
```

Treat the two bands as separate candidate palettes.

## Preferred discovery workflow

When the user wants palette discovery:

1. Announce before any visual test: what will happen, duration, and exactly where to watch.
2. Prefer static charts over fast animations when selecting colours.
3. Render broad static charts first (`0-63`, then `64-127`).
4. Ask the user for photo/visual observations.
5. Extract named palette values from coordinates.
6. Only then build a small final palette board: red, orange, yellow, green, cyan, blue, purple, pink, white/dim/off.

Do not keep sending the same animated values over and over. If the user says `just output the rest of the channel` or asks for static values, switch immediately to static value charts.

## Status mapping candidate

For swarmy v0, use named colours rather than raw MIDI values in app code:

```text
green   = ok/ready
yellow  = active/waiting
red     = blocked/attention
blue    = selected/focus
purple  = review/voice/dictation
teal    = idle/background/running
pink    = broadcast/macro/attention variant
white/dim/off = inactive/unassigned
```

Keep raw value/channel mappings in the controller profile or palette JSON, not scattered through UI logic.
