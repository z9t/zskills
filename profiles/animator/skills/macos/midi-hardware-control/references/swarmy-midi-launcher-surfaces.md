# Swarmy MIDI launcher/status surfaces

Session-derived notes for turning APC MINI / APC mini mk2 / SMC-PAD discovery into a day-to-day Swarmy launcher rather than a demo.

## Product goal

Max wants a practical daily controller for jumping between agents quickly:

```text
dictation mode  -> press agent button, focus that terminal/chat input, then speak
silent mode     -> press agent/lane button, put a send-command template on clipboard for Alfred/manual send
focus mode      -> press agent/lane button, bring that agent terminal/window to front
```

The target is speed of switching and commanding real agents, not just a colourful status board.

## Mode naming / button model

Use explicit modes with visible mode lights:

```text
dictation   focus selected agent/chat input for speech
silent      prepare clipboard command/template for background send via Alfred or shell
focus       bring selected iTerm/Hermes/Codex session to front only
```

APC mini mk2 can be the high-legibility grid. Original APC MINI can remain a coarse task/fader surface. SMC-PAD is a good macro/mode/hold-modifier pad.

Non-matrix indicators on APC mini mk2 / APC surfaces were named by Max:

```text
mode lights = non-matrix lights
modeh       = horizontal mode lights
modev       = vertical mode lights
```

Keep matrix cells and mode lights mapped separately; do not attach observations from one to the other.

## APC mini mk2 verified basics

CoreMIDI:

```text
input:  APC mini mk2 Control
output: APC mini mk2 Control
```

Do not assume the `APC mini mk2 Notes` endpoint is the LED output endpoint; useful LED feedback was found on `Control`.

Matrix:

```text
notes 0-63
bottom-left = note 0
left-to-right, bottom-to-top
top-right = note 63
```

LED colour on mk2:

```text
Note On, channel 1, velocity/value 0-127
```

Static palette charts were more useful than one-pad animation:

```text
values 0-63    = structured rainbow/spectrum band
values 64-127  = different mixed bright/pastel band
```

The system should support two palette types:

```text
status palette   = 8-10 semantic colours for state/attention
identity palette = up to 16 distinguishable agent/lane colours if possible
```

Use static charts or side-by-side labelled candidate boards for visual discovery. Avoid repeated one-cell sweeps unless exact countable values are needed.

## Original APC MINI verified basics

CoreMIDI endpoint:

```text
APC MINI
```

Matrix / controls from VDMX and direct tests:

```text
notes 0-63   = 8x8 matrix, bottom-left note 0, left-to-right, bottom-to-top
notes 64-71  = modeh / row above faders; red region
notes 82-89  = modev / right-side buttons; green region
note 98      = shift candidate; LED not reliable/confirmed
CC 48-55     = faders 1-8
CC 56        = master fader
```

Original APC MINI LED semantics are coarse, not RGB:

```text
velocity 0    off
velocity 1    green / normal candidate
velocity 3    red / blocked candidate, verify by region
velocity 5    amber/yellow / waiting candidate, verify by region
velocity 6    flashing amber/yellow / attention candidate
velocity 127  solid green-ish / VDMX-compatible on
```

Notable observed test:

```text
velocity 6 across notes 0-64:
  notes 0,1,2 were off/no light
  most other matrix cells flashed yellow/amber
  note 61 was off/no light
```

Use original APC MINI for coarse task states and faders, not 16-colour identity.

## Useful launcher implementation shape

Implement a small bridge/menu-bar service with these services or modules:

```text
CoreMIDIService      discover/read/write controllers
ITermTargetService   list/focus selected terminal/agent windows
SelectionStore       selected target JSON for Alfred/shell workflows
ClipboardCommand     writes silent-send command/template to clipboard
ModeController       dictation / silent / focus modes
SurfaceRenderer      canonical state -> LEDs
```

V0 acceptance should be practical:

```text
clear grid
render agent columns/lane colours
select/focus an agent lane
silent mode writes clipboard command/template
focus mode brings selected window/session front
input presses log row/col/note and visibly acknowledge
```

Dictation can start as a hook/stub if full speech capture is not ready.

## Test workflow preference

For hardware visual tests, follow:

```text
announce exact test -> run bounded test -> ask observation -> record result
```

Max may be multitasking. If he says he was describing an earlier run, correct the record immediately and do not attach his observation to the most recent command.

Prefer static, countable, photographed tests:

```text
- static 64-cell charts
- labelled 10-value boards
- octave/range chunks one at a time
```

Avoid rapid sweeps unless explicitly requested.