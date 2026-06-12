# Swarmy config-driven deck bench pattern

Use when turning MIDI hardware mappings into both a live controller bridge and a web/phone feedback/editor surface.

## Core lesson

For swarmy, the hardware bridge and the deck-bench web page must share one external config file. The page must not become a second source of truth with hand-written labels that drift from the MIDI bridge.

Recommended v0 source of truth:

```text
configs/swarm-deck.config.json
contracts/swarm-deck-config.schema.json
scripts/validate_swarm_deck_config.py
deck-bench/prototype.html
```

JSON first is preferable for v0 because Python and the browser can read/write it without dependencies, and JSON Schema validation is straightforward. YAML can be a human-friendly projection later, compiled back to JSON.

## Config sections

A useful config shape has:

```text
stateFiles
  runtime state, milestone event file, selected target file.

hardware
  which controller owns each role: task board, identity surface, mode/macro surface.

controllers
  CoreMIDI endpoint substrings, geometry, note maps, LED velocity/state language.

views
  agent-lane, task-board, launcher, deck-bench.

roundtables
  4 tables x 4 seats = 16 lanes, banks A/B.

modes
  focus, dictation, silent-Alfred, agent-lane, task-board.

deckBench
  editable fields, generated fields, and anti-drift rules.
```

## Deck-bench role

The deck-bench page is both:

```text
feedback tool
  shows what mode/bank/lane/options currently mean.

configuration editor
  edits labels, mode meanings, lane assignments, endpoint substrings.
```

It should be a memory trigger and navigation aid, not a fine-grained dashboard. It may include small live state, but it should be generated from the same mapping contract used by swarm-deck and swarm-bar.

## Anti-drift rule

Bad:

```text
HTML hardcodes “button 1 = focus seek” while bridge maps button 1 elsewhere.
```

Good:

```text
HTML reads lane/action/mode from config; bridge reads the same config; validator checks both.
```

## Bridge refactor path

If the MIDI bridge is currently hardcoded, avoid a rewrite. Add config incrementally:

```text
1. add --config configs/swarm-deck.config.json
2. load endpoint substrings + controller geometry
3. load task-board velocity/state mapping
4. dry-run render from config
5. only then switch live MIDI rendering to config
6. expose resolved mapping JSON for deck-bench
```

## Related worker-event lesson

Do not depend on worker stdout being clean NDJSON. Claude Code, Hermes/GLM, and Codex may emit prose. Prefer file-channel events:

```text
worker appends one JSON object per line to runtime/<task>-events.jsonl
swarm-deck tails/reads that file
stdout is only human narration
```

Fallback: use a tolerant extractor that keeps only valid JSON object lines with a `type` field.
