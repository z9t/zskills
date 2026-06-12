# Swarmy MIDI controller orchestration notes

Use this reference when turning MIDI controllers into day-to-day agent control surfaces, not just visual demos.

## User preference / operating style

Max values practical, scorable hardware tests over broad speculation:

- announce each LED/input test before running it: device, exact controls, duration, expected observation;
- run small bounded tests, then ask what was observed;
- record observations as corrections immediately;
- prefer useful day-to-day launcher/control behaviour over flashy demos;
- reduced LED language can be a design strength because it prevents over-featured interfaces.

## Hardware roles discovered in swarmy

Original Akai APC MINI:

- CoreMIDI destination/source: `APC MINI`.
- Useful as a coarse task tracker and launcher/control surface.
- Pad LEDs respond to Note On velocities after a reliable reset.
- Six-state task-board language is enough for v0.

APC mini mk2:

- CoreMIDI `APC mini mk2 Control` is the useful LED/control endpoint.
- Richer RGB identity/status surface.
- Use for agent/lane colours when many identities must be distinguishable.

SINCO SMC-PAD:

- Useful for modes/macros/modifiers; prefer config-first mapping via the vendor app where possible.

## Reliable original APC MINI render reset

Before rendering a full new board state, clear latched LED state first:

```text
for each note:
  Note Off velocity 127
short pause
for each note:
  Note On velocity 0
short pause
for each note:
  Note On desired velocity
```

Without this, stale blinking/off states can make pads appear unmappable or broken.

## Original APC MINI task-board state language

Use this reduced language for 64-slot task-board mode:

```text
off              = empty slot / no task
solid yellow     = unworked task / backlog / ready to start
flashing yellow  = active work / soft waiting / dependency in progress
solid red        = blocked
flashing red     = hard block / needs Max attention
solid green      = complete
flashing green   = complete and ready for handoff / standing by
```

Velocity mapping confirmed on the original APC MINI:

```text
1 = solid green
2 = flashing green
3 = solid red
4 = flashing red
5 = solid yellow/amber
6 = flashing yellow/amber
```

## Day-to-day launcher modes

Design for actual daily agent switching:

```text
focus mode:
  press lane button -> bring exact agent iTerm window/tab/session forward

dictation mode:
  press lane button -> focus exact agent input, so Max can immediately speak/type

silent/Alfred mode:
  press lane button -> put the prefilled send-command/prompt on clipboard;
  Alfred sends it without needing to focus the exact terminal
```

Use stable iTerm window IDs + tab/session selection where possible. Avoid relying only on mutable window indexes, because activating windows can reorder them.

## Milestone rendering contract

For agent-lane view:

- each lane/agent should expose natural milestones, not always eight;
- small tasks may have 2-3 milestones;
- medium tasks 4-6;
- large tasks up to 8 visible milestones;
- if internal steps exceed 8, compress them into <=8 visible milestones and carry overflow detail elsewhere.

Progress events should be machine-readable (`agent.milestones.plan`, `agent.milestone.update`, `agent.task.complete`) so hardware can render progress without reading terminal prose.

Preferred event channel: have workers append one JSON object per line to a runtime event file that swarm-deck tails. Do not rely on stdout being strict NDJSON; Claude Code, Codex, and Hermes/GLM workers may prepend or append prose. A tolerant extractor that keeps only valid JSON objects with a `type` field is an acceptable fallback, not the primary contract.

## Config-driven deck/deck-bench pattern

For swarmy-class controller surfaces, keep a single external config as source of truth for both hardware rendering and the feedback/editor UI:

```text
configs/swarm-deck.config.json
  controllers
  endpoint substrings
  geometry / note maps
  LED state mappings
  views / modes
  roundtables / banks / lanes
```

Use JSON as the canonical v0 when the bridge and web page need no extra parser dependency. If a device should be present for design alignment but not active, do not use comments (JSON has none); add a structured controller entry with `enabled: false`, `status`, `role`, and `designNote`. The deck-bench page should edit and render the same config the bridge consumes so labels and actions cannot drift.

Useful companion artifacts for this pattern:

```text
contracts/swarm-deck-config.schema.json
scripts/validate_swarm_deck_config.py
deck-bench/prototype.html
mappings/<device>-mapping.md  # read-only human mapping notes
```

## APC mini mk2 status-palette discovery pattern

The mk2 does not behave like the original APC MINI velocity table. Treat colour as a channel+velocity candidate, and use static labelled charts rather than fast sweeps.

Observed swarmy v0 facts from mk2 status work:

```text
CoreMIDI endpoint: APC mini mk2 Control
Human observation cells: count 1-8 left-to-right; code remains notes 0-7.
Green / complete candidate: ch7 v88 was bright green; ch15 v88 and ch16 v88 also looked like brighter greens in later comparison.
Yellow candidates: ch7 v96 was passable but wanted brighter; ch15/ch16 v124 leaned green/yellow.
Red was not fully solved in the latest run; do not freeze a red candidate without a focused red chart.
Avoid assuming higher velocity is brighter: ch7 v127 was way too dim yellow.
```

When tuning mk2 states, use this loop:

```text
announce exact chart -> render static labelled cells -> ask Max for cell numbers/colours -> record observation immediately -> only then freeze mapping
```

## Four-table swarmy design shape

Swarmy roundtable design currently uses:

```text
4 roundtables × 4 seats = 16 lanes
architecture
bench
bar-deck
deck-bench
```

Deck-bench is the guide/feedback surface for the controller: mode labels, lane labels, bank/table labels, available actions, and state legend. Generate deck-bench from the same mapping contract as swarm-deck/swarm-bar to avoid drift.

Claude Code and Codex are external CLI/runtime seats, not Hermes profiles. Treat them as external runtimes when assigning lanes or building launch commands.
