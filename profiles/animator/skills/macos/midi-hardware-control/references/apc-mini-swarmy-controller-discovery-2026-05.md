# APC MINI / APC mini mk2 swarmy controller discovery — May 2026

Session-specific reference for building Max's day-to-day swarmy controller surface. Keep the class-level rule in `SKILL.md`; use this for concrete mappings, tests, and quirks found with Max's actual hardware.

## Hardware roles

```text
Original APC MINI = faders, lanes, coarse task tracker, modeh/modev indicators
APC mini mk2      = RGB/status/identity matrix and launcher surface
SMC-PAD           = macro/mode/hold-modifier pad, transport-ish controls
OSC/iPad          = later rich soft surface for labels/sliders/meters
```

## APC mini mk2 verified facts

CoreMIDI:

```text
input:  APC mini mk2 Control
output: APC mini mk2 Control
```

Do not assume the `APC mini mk2 Notes` endpoint controls LEDs; useful LED output was seen on `Control`.

Matrix:

```text
notes 0-63
bottom-left = note 0
left-to-right, bottom-to-top
top-right = note 63
note = rowFromBottom * 8 + colFromLeft
```

LED strategy:

```text
Note On, channel 1, velocity/value 0-127 controls visible colours
0-63    = structured rainbow/spectrum chart
64-127  = different mixed bright/pastel chart
```

The mk2 needs an identity palette as well as a status palette:

```text
status palette   = 8-10 semantic state colours
identity palette = target up to 16 distinguishable agent/lane colours
```

Static charts are better than one-cell animations for palette extraction:

```text
bottom-left value 0, left-to-right, bottom-to-top, top-right value 63
bottom-left value 64, left-to-right, bottom-to-top, top-right value 127
```

Visual findings:

```text
0-63: rainbow/spectrum bands, useful but with dim/pale regions
64-127: different pattern, many bright/pastel candidates; likely useful for v0 palette
```

## Original APC MINI verified facts

CoreMIDI:

```text
input/output: APC MINI
```

Regions:

```text
matrix grid              notes 0-63
modeh / row above faders notes 64-71, red-dominant
modev / right side       notes 82-89, green-dominant
shift                    note 98 input; LED not relied upon
faders                   CC 48-55; master CC 56
```

Matrix layout appears same as mk2:

```text
bottom-left = note 0
bottom row  = notes 0-7
left-to-right, bottom-to-top
```

Important reliability finding: the original APC MINI can retain/latched LED state. Before full renders, use a strong reset:

```text
for each note: Note Off velocity 127
short pause
for each note: Note On velocity 0
short pause
for each note: Note On desired velocity
```

Without that reset, some pads may appear stuck/off or fail to update; in this session notes 0,1,2 and 61 initially looked like exceptions, then all flashed correctly after reset.

Useful original APC MINI semantic states:

```text
velocity 0   off
velocity 1   green-ish / normal candidate
velocity 3   red-ish candidate, but verify per region before relying on it
velocity 5   amber-ish candidate, verify if solid yellow is needed
velocity 6   flashing yellow/amber attention state; confirmed full grid after reset
velocity 127 green/static-on style on grid; modeh red; modev green
```

Session-confirmed task tracker implication:

```text
off              = empty / no task
green            = normal / done / active okay
flashing yellow  = needs attention / waiting / ask Max / warning
modeh red        = lane-level stop/block/selection row
modev green      = mode/page indicators
```

The original APC MINI is not a 16-colour identity surface. Use it as a coarse task/state tracker and lane/fader controller; use mk2 for distinct agent identity colours.

## Day-to-day launcher modes Max wants

The goal is not only roundtables/workbench; Max wants a daily physical launcher for switching among agent terminals quickly.

Three modes:

```text
focus mode:
  press lane/modeh button -> focus/select the agent terminal/window

dictation mode:
  press lane/modeh button -> focus agent terminal/input so Max can immediately speak/dictate

silent/Alfred mode:
  press lane/modeh button -> put the command/prompt for silent-send to that agent on the clipboard; Max then invokes Alfred and sends without needing exact terminal focus
```

Existing iTerm bridge in swarm-deck already maps original APC MINI clip-stop/modeh buttons:

```text
notes 64-71 -> iTerm sessions 1-8
Shift + 64-71 -> sessions 9-16
```

Existing path:

```text
/Users/max/Documents/Code/swarm-suite/swarm-deck/apc-mini-bridge/scripts/swarmdeck_iterm_apc.swift
```

The bridge can list/focus iTerm sessions and write selected target JSON for Alfred/other tools.

## Testing workflow correction

For Max's hardware visual tests:

1. Announce before running: device, exact controls, duration, where to watch.
2. Use one scorable range/test at a time.
3. Ask for observation and record it before the next test.
4. If Max says he was still describing a previous test, correct the record immediately.
5. For palette discovery, prefer static charts and labelled/countable candidate sets over animations.
6. If a test doesn't visibly change state, do not assume protocol failure; try explicit reset/clear and then desired state.
