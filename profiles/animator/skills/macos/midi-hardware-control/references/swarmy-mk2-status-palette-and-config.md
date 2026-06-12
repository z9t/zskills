# Swarmy mk2 status palette + config-driven deck notes

Session-derived notes for swarmy hardware/controller work.

## External config as source of truth

Swarm-deck should be driven by an external config file, initially JSON rather than YAML:

```text
configs/swarm-deck.config.json
contracts/swarm-deck-config.schema.json
scripts/validate_swarm_deck_config.py
deck-bench/prototype.html
```

Use JSON first because Python and browser code can read/write it without dependencies and JSON Schema validation is straightforward. YAML can be a later human-editing projection compiled back to JSON.

The same config should drive:

```text
MIDI bridge rendering
controller endpoint substrings
controller geometry/note maps
LED status language
roundtables/banks/lanes
launcher modes
deck-bench feedback/editor page
swarm-bar labels/mode hints
```

Anti-drift rule:

```text
If a label or mapping is shown on deck-bench, it must come from the same config field the bridge uses for MIDI/action routing.
```

Do not hardcode explanatory labels in the web page that can diverge from the actual hardware mapping.

## Disabled/planned devices in JSON

JSON has no comments. To keep future devices in the design without activating them, add structured entries:

```json
{
  "enabled": false,
  "status": "planned-mode-macro-surface",
  "designNote": "..."
}
```

This was used for:

```text
apc-mini-mk2         planned identity/RGB surface
sinco-smc-pad        planned mode/action/macro surface
osc-ipad-soft-surface planned deck-bench/soft fallback surface
```

## Original APC MINI six-state baseline

Original APC MINI task-board language:

```text
empty          velocity 0  off
unworked       velocity 5  solid yellow
soft_waiting   velocity 6  flashing yellow
blocked        velocity 3  solid red
hard_blocked   velocity 4  flashing red
complete       velocity 1  solid green
ready_handoff  velocity 2  flashing green
```

Always use reset-before-render for original APC MINI:

```text
Note Off velocity 127
Note On velocity 0
short pause
Note On desired velocity
```

## APC mini mk2 status mapping discovery

Do not assume mk2 uses the original APC MINI velocity-only LED mapping. The mk2 status palette depends strongly on MIDI channel + velocity.

Verified/observed candidates from the session:

```text
ch7 v88  = bright green; good complete candidate
ch7 v96  = yellow; passable but wanted brighter
ch7 v120 = red; passable but wanted brighter
ch7 v127 = too dim yellow; avoid as “max brightness”
```

Later static 64-127 photo charts refined this:

```text
channel 7, values 64-127:
  v88  row 4 cell 1 = strong green; best complete candidate
  v96  row 5 cell 1 = usable yellow/amber, not very bright
  v120 row 8 cell 1 = weak red-ish candidate

channel 15, values 64-127, photographed during flashing/on phase:
  v88  row 4 cell 1 = strong green candidate
  v94  row 4 cell 7 = green/lime alternative
  v96  row 5 cell 1 = usable yellow/amber candidate
  v112 row 7 cell 1 = pale yellow alternative
  v70  row 1 cell 7 = best visible red-looking candidate in photo
  v120 row 8 cell 1 = weaker red/pink alternative
  v122 row 8 cell 3 = pink/red attention/review alternative
```

Updated mk2 behaviour/channel rule from focused static tests:

```text
ch7  = static/solid status palette
ch15 = flashing/behaviour palette
```

This was discovered after a supposedly "static" ch15 comparison kept flashing all cells. Re-running the same candidates on ch7 made them static. Do not treat channel as only colour/brightness on APC mini mk2; channel can encode behaviour.

Current mk2 six-state parity mapping candidate:

```text
empty          = off
unworked       = ch7  v96   solid yellow/passable
soft_waiting   = ch15 v96   flashing yellow/passable
blocked        = ch7  v120  solid red-ish/passable, still wants better red if available
hard_blocked   = ch15 v120  flashing red-ish/passable
complete       = ch7  v88   solid bright green
ready_handoff  = ch15 v88   flashing green
```

Caveat: red is the weakest of the three colours. Earlier photo extraction suggested ch15 v70 looked red-ish, but focused testing showed ch15 flashes and ch7/ch15 v120 may be the simpler v0 blocked/hard-blocked pair until a better static red is proven.

Important lessons:

```text
Higher velocity is not necessarily brighter on mk2.
Channel choice can dominate brightness/colour.
Use full-grid static charts for palette bands, then a small final comparison chart for candidates.
```

A first six-state mk2 chart using old yellow/red candidates showed only four dim cells: yellow/flashing yellow and red/flashing red; green was not useful until switched to channel 7 velocity 88.

Use static, labelled candidate charts for palette work:

```text
bottom row cells 1-8 = one candidate each
row 1 = bottom row; row 8 = top row
ask for brightest / best colour by human cell number 1-8 left-to-right
record user observations immediately
```

Keep human-facing references as 1-8 (left-to-right; rows bottom-to-top) even when code uses 0-7 note offsets.

Avoid fast sweeps for palette decisions. If a test is flashing or moving, ask for a photo captured when lights are on and treat the extraction as approximate until confirmed with a static comparison chart.

## Flashing on mk2

Do not assume flashing must be software-emulated. In the current APC mini mk2 tests, channel behaviour mattered:

```text
ch7  produced static/solid versions of candidate values
ch15 produced flashing versions of candidate values
```

Use this as the v0 native blink strategy for the known status palette. Only fall back to software on/off toggling if a future palette colour has no matching flashing channel/behaviour.

## Mapping file pattern

For stable design handoff, output read-only mapping notes under:

```text
mappings/apc-mini-original-mapping.md
mappings/apc-mini-mk2-mapping.md
mappings/sinco-smc-pad-mapping.md
```

Set permissions:

```sh
chmod 0444 mappings/*-mapping.md
```

These files should describe mapping logic only, not mutable runtime state.

## Claude/Codex runtime clarification for swarmy roundtables

For swarmy agent seat allocation:

```text
Claude Code CLI and Codex CLI are external CLI/runtime seats.
They are not Hermes profiles and not Hermes models.
```

This matters when designing controller/roundtable mappings: label them as external seats (`claude-code-cli`, `codex-cli`) rather than trying to focus or configure them as Hermes profiles.
