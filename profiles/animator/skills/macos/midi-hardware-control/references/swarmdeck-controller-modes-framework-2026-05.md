# SwarmDeck controller modes framework (2026-05 session detail)

Use this as the condensed session-specific reference for Swarmy / SwarmDeck controller state work.

## Meaning of SWAMDEC

Max may say `SWAMDEC` when referring to the Swarmy / SwarmDeck controller system: APC MINI original, APC mini mk2, SINCO SMC-PAD, and the deck-bench/iPad/phone companion surface.

## Canonical workspace and artifacts

```text
/Users/max/Documents/Code/swarm-suite/
```

Current framework artifacts created in-session:

```text
contracts/swarmdeck-controller-modes-framework.md
configs/swarmdeck-lighting-states.json
scripts/validate_swarmdeck_framework.py
runtime/swarmdeck-framework-validation-2026-05-31.md
```

The main config also points at these under `framework`:

```text
configs/swarm-deck.config.json
```

## Modes to preserve

Framework covers these mode classes:

```text
focus
dictation
silent_alfred
agent_lane
task_board
freestyle
roundtable
bank_table_navigation
deck_bench
mode_macro_surface
identity_palette
soft_companion
audio_meter
```

Important nuance: older session language sometimes said three-roundtable, but the current consolidated Swarmy design is 4 roundtables x 4 seats = 16 lanes:

```text
architecture  lanes 1-4   bank A
bench         lanes 5-8   bank A
bar-deck      lanes 9-12  bank B
deck-bench    lanes 13-16 bank B
```

Claude Code/Codex are external runtime seats, not Hermes profiles.

## Canonical status vocabulary

Keep this exact state set aligned across docs/config/validators:

```text
empty
unworked
soft_waiting
blocked
hard_blocked
complete
ready_handoff
```

Original APC MINI mapping:

```text
empty          velocity 0  off
unworked      velocity 5  solid yellow
soft_waiting  velocity 6  flashing yellow
blocked       velocity 3  solid red
hard_blocked  velocity 4  flashing red
complete      velocity 1  solid green
ready_handoff velocity 2  flashing green
```

APC mini mk2 six-state mapping:

```text
empty          ch7  v0    off
unworked      ch7  v96   solid yellow
soft_waiting  ch15 v96   flashing yellow
blocked       ch7  v120  solid red-ish
hard_blocked  ch15 v120  flashing red-ish
complete      ch7  v88   solid green
ready_handoff ch15 v88   flashing green
```

Durable mk2 rule:

```text
channel 7  = solid/static states
channel 15 = flashing variants
v127       = too dim/avoid for status
```

## Framework validation pattern

When updating this class of work, run:

```sh
cd /Users/max/Documents/Code/swarm-suite
python3 scripts/validate_swarm_deck_config.py configs/swarm-deck.config.json
python3 scripts/validate_swarmdeck_framework.py

cd /Users/max/Documents/Code/swarm-suite/swarm-deck
npm run check
```

For a bounded physical mk2 six-state validation:

```sh
cd /Users/max/Documents/Code/swarm-suite/swarm-deck
swift controllers/apc-mini-mk2/scripts/apc_mk2_six_state_v0.swift 'APC mini mk2 Control'
```

Then clear the mk2 test lights:

```sh
cd /Users/max/Documents/Code/swarm-suite/swarm-deck
npm run apc-mk2:led:control-off
```

## Phone camera validation lesson

The iPhone Continuity Camera capture can verify the physical controller is visible and which solid LEDs are visible, but a single still may miss flashing cells if captured during their off phase. Report that limitation explicitly; do not claim flashing timing from one still.

Example validated capture from the session:

```text
runtime/aeyes-swarmdeck-validate-20260531-111652/captures/phone.jpg
```

Observed in that still:

```text
controller/grid visible
solid yellow-ish cell visible near bottom-row cell 2
solid red/pink cell visible near bottom-row cell 4
solid green/cyan cell visible near bottom-row cell 6
flashing cells not all visible in the still
```

Use prior hardware observation for flashing behaviour unless you capture video or multiple timed stills.

## Design rules

- Keep identity colours separate from status colours.
- Deck-bench/iPad/phone soft surfaces are not separate sources of truth; generate labels/actions from the same config and live runtime state.
- Audio/EQ/voice-meter modes must use real analysed audio/TTS data only. Do not create fake EQ demos.
- SMC-PAD remains a config-first mode/action/macro surface; do not wire arbitrary factory mappings as app truth.
