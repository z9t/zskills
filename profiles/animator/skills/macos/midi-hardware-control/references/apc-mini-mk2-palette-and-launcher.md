# APC mini mk2 palette discovery + day-to-day launcher pattern

Session context: Max mapped an Akai APC mini mk2 for `swarmy` / `swarm-deck` at `/Users/max/Documents/Code/swarm-suite/swarm-deck/`.

## Verified CoreMIDI identity

Use the `Control` endpoint for both input and LED output:

```text
APC mini mk2 Control  input + useful LED output
APC mini mk2 Notes    present, but initial LED probes here did not produce useful output
```

Do not assume the `Notes` endpoint is the LED target just because it exists.

## Matrix mapping

The 8x8 matrix is notes 0-63:

```text
note = rowFromBottom * 8 + colFromLeft
```

with zero-based row/col in code:

```text
bottom-left = note 0
bottom row  = notes 0-7 left-to-right
second row  = notes 8-15
...
top row     = notes 56-63
top-right   = note 63
```

## LED protocol findings

Simple channel-1 velocity 127 can be dim. Do not stop there.

Useful output path:

```text
destination = APC mini mk2 Control
MIDI channel = 1 for basic palette charts
velocity/value = palette index
```

Two channel-1 static palette bands were visually useful:

```text
0-63    structured rainbow/spectrum band
64-127  different mixed bright/pastel band, also useful and possibly better for v0 status colours
```

The `0-63` chart was rendered as:

```text
bottom-left = value 0
left-to-right, bottom-to-top
top-right = value 63
```

The `64-127` chart was rendered as:

```text
bottom-left = value 64
left-to-right, bottom-to-top
top-right = value 127
```

User/photo observations:

```text
0-63:
  distinct spectrum/rainbow pattern
  columns 1-2 show rainbow
  columns 3-4 are also close to a full rainbow
  other columns dimmer
  possible dim rainbow bleed into the third row

64-127:
  different pattern, not a continuation of 0-63
  many bright/pastel candidates
  good visible colours include red/coral, orange/tan, yellow, green/lime, cyan, blue, violet/purple, magenta/pink, pale blue/white-ish
```

Palette requirement:

```text
status palette   = 8-10 semantic colours for state/attention
identity palette = up to 16 distinguishable colours for agents/lanes if possible
```

Keep these separate. Do not collapse everything into red/yellow/green.

## Better test method for palettes

When the user can watch/photo/video the device, prefer static charts over single-cell animation:

1. Announce the test before running it.
2. Fill the grid with a static value chart.
3. Leave it on for photo/video.
4. Ask for coordinates / row-from-bottom + column-from-left.
5. Record the visual observation as evidence.

Avoid repeating the same values. If a single-cell animation is hard to judge, switch to a static grid where many candidate values can be compared at once.

Useful chart pattern:

```text
note 0  -> value start
note 1  -> value start+1
...
note 63 -> value start+63
```

Run once for `0-63` and once for `64-127`.

## Day-to-day launcher design

Max's desired practical use is not only roundtables/workbench display. He wants fast daily agent switching:

```text
mode 1: dictation mode
  press an agent/lane button
  bring that agent's terminal/window active
  cursor in input box
  Max can immediately speak/type to that agent

mode 2: silent/Alfred command mode
  press mode button
  press lane/button above slider
  copy the terminal command / Hermes send command for that selected agent to clipboard
  Alfred workflow opens; Max types prompt; command is already selected/ready to send silently

mode 3: focus/select mode
  press lane/button
  just brings that agent/window/session to front / selects it
```

Mode buttons should visibly change LEDs so Max knows which mode is active.

SMC-PAD remains useful as hold-modifier/mode surface; APC mini mk2 remains bright visual matrix; original APC MINI remains fader/lane hardware.

Implementation target for another agent:

```text
APC mk2 columns = agents/lane identities
whole column colour = identity colour
row/progress/brightness/pulse = status overlay
press matrix cell = select/log/flash lane for v0
```

For the silent Alfred mode, the hardware bridge does not need to paste into a specific terminal. It can put the correct command string on the clipboard for Alfred to use.

## Original APC MINI naming crossover

For original APC MINI and mk2 non-matrix lights, use:

```text
mode lights = non-matrix indicators
modeh       = horizontal mode lights / row above faders
modev       = vertical mode lights / right-side buttons
```

Original APC MINI quick region test at velocity 127 observed:

```text
modeh all red
modev all green
only far-right two bottom-row matrix lights visible in that quick test
```

Do a one-at-a-time row verification before claiming matrix behaviour on original APC MINI.
