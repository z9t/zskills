# APC MINI original + APC mini mk2 swarmy launcher notes

Session-derived reference for Max's swarmy controller work. Use this when turning hardware discovery into a day-to-day launcher/status surface.

## Device split

```text
Original APC MINI = coarse task tracker, faders, lane buttons, modeh/modev indicators
APC mini mk2      = RGB-ish matrix for identity/status colours
SMC-PAD           = macro/mode/hold modifier pad
OSC/iPad          = later rich soft surface for labels/sliders/meters
```

## Original APC MINI CoreMIDI identity

```text
source/destination: APC MINI
```

Useful note regions:

```text
matrix grid                 notes 0-63
modeh / clip-stop row       notes 64-71
modev / right scene buttons notes 82-89
shift                       note 98 input; LED uncertain
faders                      CC 48-55, master CC 56
```

Grid layout:

```text
bottom-left = note 0
bottom row  = notes 0-7, left-to-right
second row  = notes 8-15
...
top row     = notes 56-63
```

## Original APC MINI LED reset requirement

The original APC MINI can retain latched blink/off states. Before a reliable full render, reset explicitly:

```text
for each note: Note Off velocity 127
short pause
for each note: Note On velocity 0
short pause
for each note: Note On desired velocity
```

A test that initially left notes 0,1,2 and 61 wrong became a uniform flashing grid after this reset. Do not conclude dead LEDs or unmappable notes until this sequence is tried.

## Original APC MINI useful LED states

The original APC MINI is not a 16-colour identity surface. It is useful as a coarse task tracker.

Observed:

```text
velocity 0      off
velocity 6      full-grid flashing yellow/amber after explicit reset
velocity 64-127 mostly green on grid
modeh 64-71     red region
modev 82-89     green region
```

Useful semantics:

```text
off             empty / no task
green           normal / done / okay
flashing yellow needs attention / waiting / warning / ask Max
modeh red       lane-level stop/block/selection row
modev green     mode/page indicators
```

Flat yellow may not be available; verify with focused representative-note tests before relying on it. If colour precision matters, use the mk2.

## APC mini mk2 CoreMIDI identity and matrix

```text
input:  APC mini mk2 Control
output: APC mini mk2 Control
```

Do not assume the `APC mini mk2 Notes` endpoint is the LED output path; useful LED feedback was found on `Control`.

Matrix:

```text
notes 0-63
note = rowFromBottom * 8 + colFromLeft
bottom-left = note 0
top-right   = note 63
```

Channel 1 values 0-127 form usable palette bands:

```text
0-63    structured rainbow/spectrum
64-127  different mixed bright/pastel pattern
```

Keep two palettes:

```text
status palette   = 8-10 semantic colours for state/attention
identity palette = target up to 16 distinguishable agent/lane colours
```

## Hardware visual-test etiquette

For visual/LED tests with Max, use the announce -> run -> ask -> record loop:

```text
1. Announce exactly what will happen, where to watch, and duration.
2. Run one bounded, scorable test.
3. Ask for observations before the next test.
4. Do not attach Max's observation to the wrong test if he says he was still describing an earlier run.
```

Prefer static charts or small labelled candidate sets over rapid sweeps when discovering palettes. For broad note discovery, chunk one octave/range at a time.

## iTerm launcher/focus POC

Existing bridge path:

```text
/Users/max/Documents/Code/swarm-suite/swarm-deck/apc-mini-bridge/scripts/swarmdeck_iterm_apc.swift
```

Original APC MINI lane buttons:

```text
modeh / clip-stop notes 64-71 -> targets 1-8
Shift + modeh                 -> targets 9-16
```

Important focusing lesson: iTerm window indexes reorder when windows are activated. Use stable `window id` from AppleScript, plus tab/session index, rather than mutable window number.

Listing should output:

```text
index, window id, tab, session, name
```

Focusing should use:

```applescript
set targetWindow to window id <id>
select targetWindow
select tab <tab> of targetWindow
select session <session> of tab <tab> of targetWindow
```

Day-to-day modes Max wants:

```text
focus mode        lane button -> bring exact agent tab/window forward
 dictation mode   lane button -> focus exact agent tab/input, then trigger dictation hook
silent/Alfred mode lane button -> place prefilled send-command/prompt on clipboard for Alfred/send flow
```

The launcher should be useful before the full workbench exists: pressing hardware should select/focus a real agent terminal quickly.