# Swarmy deck-bench and four-roundtable controller model

Session learning from APC MINI/APC mini mk2 swarmy design work.

## Durable interaction model

Swarmy now has four roundtables with four seats each:

```text
4 roundtables × 4 seats = 16 lanes/seats
2 banks × 8 active hardware channels = 16 physical lane targets
```

Tables:

```text
1. architecture / contracts
2. swarm-bench / web Workbench
3. swarm-bar + swarm-deck / native + hardware control
4. deck-bench / controller feedback guide
```

The fourth table is not “more builders”. It is the deck-bench: a companion feedback/guide surface that tells the user what the controller currently means.

## Deck-bench purpose

Deck-bench should be a low-friction memory trigger:

```text
- current mode: focus / dictation / silent / task-board / agent-lane
- current bank: A or B
- current table: 1-4
- lane labels: 1-16 and agent/profile names where known
- button legend: what modeh/modev/grid/faders do now
- available actions: select, focus, dictate, clipboard-send, create note, promote task
- state legend: off/yellow/flashing-yellow/red/flashing-red/green/flashing-green
```

It may run on phone/iPad or as another page in swarm-bench. It should help the user navigate the physical deck until the mappings are familiar.

## Sync rule

Deck-bench is not the primary source of truth. Generate it from the same mapping/state contracts used by swarm-deck and swarm-bar.

Avoid separately hand-authored labels that can drift from the real MIDI/action mapping.

## Hardware views

```text
Agent-lane view:
  selected table = 4 seats × up to 8 milestones
  8-agent/8-milestone mode remains useful for current active work

Task-board view:
  64 physical task slots
  Apple Notes can act as a low-friction human task-card capture/edit layer

Launcher/control view:
  focus mode: lane button focuses exact iTerm tab/window
  dictation mode: lane button focuses exact target/input then starts dictation path
  silent/Alfred mode: lane button puts prefilled send command/prompt on clipboard
```

## Original APC MINI six-state task-board language

After reliable reset-before-render, the original APC MINI grid supports:

```text
velocity 1 = solid green
velocity 2 = flashing green
velocity 3 = solid red
velocity 4 = flashing red
velocity 5 = solid yellow/amber
velocity 6 = flashing yellow/amber
```

Canonical task states:

```text
off              empty slot
solid yellow     captured/unworked task
flashing yellow  active / soft dependency / not-hard-blocked waiting
solid red        blocked
flashing red     hard block / needs Max attention
solid green      complete
flashing green   complete and ready for next handoff / standing by
```

Reliable reset sequence before full renders:

```text
for each target note: Note Off velocity 127
short pause
for each target note: Note On velocity 0
short pause
for each target note: Note On desired velocity
```

## Testing discipline

For hardware visual work, use announce → run → ask → record:

```text
1. Announce exact test, duration, and where to watch.
2. Run bounded test only.
3. Ask for observation immediately.
4. Record the observation against the correct test.
```

If the user says they were still describing a previous test, correct the record immediately and do not attach the observation to the most recent command.
