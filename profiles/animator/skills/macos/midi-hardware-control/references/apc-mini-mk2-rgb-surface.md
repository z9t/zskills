# APC mini mk2 as RGB swarm-deck surface

Session context: swarmy / swarm-deck hardware exploration with original APC MINI, SINCO SMC-PAD, and APC mini mk2 connected on macOS.

## Verified CoreMIDI identity

APC mini mk2 appeared as separate Control and Notes endpoints, both as sources and destinations:

```text
Sources:
  APC mini mk2 Control
  APC mini mk2 Notes

Destinations:
  APC mini mk2 Control
  APC mini mk2 Notes
```

Do not conflate this with the original APC MINI, which appears as:

```text
APC MINI
```

## Role in multi-controller setups

Use class roles instead of making every controller do everything:

```text
Original APC MINI = lane faders / progress / physical continuity
SINCO SMC-PAD     = mode changer / macro pad / transport modifiers
APC mini mk2      = RGB/high-legibility colour/status grid
OSC iPad/iPhone   = richer soft surface for sliders, labels, meters, backchannel
```

The mk2 is the obvious RGB/status display candidate, while the SMC-PAD is good for hold-modifier workflows such as:

```text
hold transport/mode key + pad = broadcast / pause / stop / route / mode-change macro
```

## Recommended first tests

1. Enumerate CoreMIDI sources/destinations.
2. Capture input separately from `APC mini mk2 Notes` and `APC mini mk2 Control`.
3. Press the grid, side buttons, and move faders in short labelled passes.
4. Run a tiny LED probe against `APC mini mk2 Notes` first.
5. Only test `Control` destination if Notes does not drive LEDs or docs indicate Control owns RGB.
6. Do not assume the original APC MINI LED protocol applies to mk2.

## Safe LED probe shape

Use a short, bounded probe over a few likely grid notes and velocity values while the user is watching:

```text
destination: APC mini mk2 Notes
notes:       0,1,2,3,4,5,6,7
channel:     1
velocities:  0,1,3,5,7,15,31,63,95,127
```

If the user says the probe was "super quick" or may not have worked, do not keep firing faster sweeps. Run one slower leave-on probe so visibility is unambiguous:

```text
destination: APC mini mk2 Notes
notes:       0,1,2,3,4,5,6,7
channel:     1
velocities:  5,15,31,63,95,127
dwell:       ~800ms
leave-on:    true
```

If the slow leave-on probe still produces no obvious response, stop guessing LED note numbers and capture mk2 input first. Use the captured grid notes as the next LED targets, then try `Notes` vs `Control` destinations and channels deliberately.

## Verified session result: Control endpoint mattered

In the swarmy hardware session, `APC mini mk2 Notes` LED probes over notes 0-7 produced no obvious response. Direct input capture then showed all input events arriving from:

```text
APC mini mk2 Control
```

not `APC mini mk2 Notes`.

Captured note-on sequence, including one user-reported errant first button:

```text
59   # errant first one; ignore for layout
56 57 58 59 60 61 62 63
48 49 50 42 51 52 53 54 55
24 25 26 34 27 28 29 30 31
0 1 2 3 4 5 6 7
```

Control changes observed:

```text
CC 48
CC 56
CC 55
```

A follow-up LED probe to `APC mini mk2 Control` using notes 56-63 on channel 1 produced faint yellow on the top row. Record this as partial LED confirmation:

```text
destination: APC mini mk2 Control
notes:       56,57,58,59,60,61,62,63
channel:     1
result:      faint yellow top row
```

A one-pad velocity sweep on note 56 did not visibly change colour/brightness. Do not assume velocity is the mk2 RGB colour index.

When a single-note velocity sweep is inconclusive, use broader note discovery but keep it observable:

```text
1. Announce the test before running it: range, dwell time, destination, where to watch.
2. Prefer one-at-a-time note ranges/octaves, not a fast all-128 sweep.
3. Ask after each range what moved before continuing.
4. Record user observations immediately.
5. If the user is multitasking or says they were still talking about a previous test, correct the record before interpreting results.
```

If the user explicitly suggests a better test shape (“do an octave, ask me, next octave”, “across one at a time”, “test 64 theories at once”), stop the current plan and adopt their test shape. For visual hardware work, user observation is part of the instrument loop.

Session observations from range testing:

```text
Full 0-127 sweep on APC mini mk2 Control lit non-matrix lights: bottom and side.
Name those non-matrix indicators: "mode lights".
Use "modeh" for horizontal mode lights and "modev" for vertical mode lights.

Important correction: an early "left-to-right / bottom-to-top" comment was about mode lights, not the matrix.
Do not attach user observations to the most recent test if the user was still talking about a previous one.

After clarification and rerun:
  notes 0-7   = matrix bottom row, left-to-right, dim/faint
  notes 8-15  = matrix second row, left-to-right, dim/faint
  notes 16-23 = matrix third row, left-to-right, dim/faint
  notes 24-31 = matrix fourth row, left-to-right, dim/faint
Likely grid hypothesis: notes 0-63 are the 8x8 matrix, bottom row 0-7, top row 56-63, but confirm 32-63 before treating it as complete.
```

Use chunked range probes such as 0-15, 16-31, 32-47, 48-63, then modeh/modev/transport ranges. If the user says “across one at a time” or “do an octave, ask me, next octave,” stop broad sweeps and switch to this interactive mode.

For dim LEDs, do not keep repeating row mapping. Test brightness/protocol deliberately:

```text
- channel sweep on one known matrix note;
- side-by-side channel row comparison;
- destination comparison (`Control` vs `Notes`);
- then documented mk2 RGB/SysEx protocol if normal note-on remains dim.
```

Session result: a note-0 channel sweep at velocity 127 looked “better” than channel-1-only tests. This means MIDI channel affects APC mini mk2 LED visibility/colour/brightness; simple channel 1 is too dim for useful status display.

A better brightness/RGB discovery pattern is a **64-theory matrix**, not watching one pad over time. Once the note layout is known, fill the 8x8 matrix with different channel/velocity combinations simultaneously and ask the user to report the best cell by `row from bottom, column from left`. In the swarmy session, this used:

```text
Destination: APC mini mk2 Control
Matrix notes: rowFromBottom*8 + colFromLeft, notes 0-63
Bottom half: columns 1-8 = channels 1-8; rows = velocity 32,48,64,80
Top half:    columns 1-8 = channels 9-16; rows = velocity 96,112,120,127
```

Observed result:

```text
64-cell channel+velocity matrix was way better.
Purple, blues, and another purple colour were bright.
Yellows were much brighter.
Top rows were still a bit dim / fading in and out.
```

Use this as the V0 LED strategy: channel+velocity palette, not channel-1-only. If the user asks to “test 64 values at once”, build side-by-side theory matrices rather than slow sequential sweeps.

Additional observation from the same session: row-wise colour in the 64-cell matrix appeared roughly as:

```text
row 1 from bottom: light blue / teal
row 2 from bottom: purple
row 3 from bottom: green
row 4 from bottom: purple again, maybe slightly different
row 5 from bottom: yellow / yellow-ish, bright/good
row 6 from bottom: blue / slightly different blue
row 7 from bottom: bright popping red
row 8 from bottom: really dim colour again — avoid for attention states until protocol is isolated
```

Do **not** assume row dimness is a USB power/current limit. In the session, Max correctly challenged that explanation: the dim top row was more likely a protocol/channel/velocity artefact because the 64-theory test assigned different channels/velocities by row. Separate physical row brightness from protocol choice with a uniform all-grid test: same channel+velocity across notes 0-63. If the row still dims under uniform values, then consider power/row-driver hypotheses.

If brightness/colour is still unclear, do not keep sending the same values. Change the candidate values and make the test easy for the user to score:

```text
- one known cell, 10 numbered channel/velocity candidates, 1-2 seconds each;
- print VALUE 1..10 with channel+velocity in the terminal;
- ask the user to count or video it and report the best number(s);
- then repeat the winning candidate across rows/cells to check consistency.
```

Record which destination/channel/note/velocity produces visible colour/brightness changes. If visible, narrow to exact RGB/velocity/channel map.

## Capture-first preference

When the user is physically present with the controller, prefer short direct MIDI captures over extended speculation or file-format reverse engineering:

```text
pads only, 30-60s
knobs/faders only, 30-60s
side/transport only, 30s
LED probe while user watches
```

This is especially important for Max: he prefers practical direct capture and button/LED tests over prolonged reverse-engineering when the hardware is in hand.

## Project artifact shape used in swarmy

```text
controllers/apc-mini-mk2.profile.json
controllers/apc-mini-mk2/README.md
controllers/apc-mini-mk2/captures/
```

Useful npm commands created in the session:

```sh
npm run apc-mk2:capture
npm run apc-mk2:led:test
```

These are project-specific command names, not universal, but the pattern is reusable.