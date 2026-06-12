# Swarmy agent milestones and 64-slot task-board pattern

Session-derived pattern for using APC-class MIDI controllers as a day-to-day agent launcher, progress board, and task capture surface.

## Two board views

### 1. Agent lane view

Use when Max is actively directing agents.

```text
8 agents / lanes
× up to 8 visible milestones per current run
```

Flow:

```text
press/select agent lane
→ dictate or send task
→ agent publishes a <=8 milestone plan
→ board cells update as milestones move pending → active/waiting/attention/blocked/done
```

This gives progress visibility without inspecting terminal logs.

### 2. 64-slot task board view

Use for bigger-picture task management.

```text
8×8 grid = 64 task slots
```

Flow:

```text
blank slot press
→ create/open a prefilled Apple Notes task card
→ note/card contains required task metadata
→ confirm/press again when ready
→ slot becomes a live task on the board
```

Apple Notes is a good low-friction capture layer for Max: the note is human-readable/syncs across devices, while swarmy mirrors a machine-readable state file.

## Milestone contract

Each agent/run should expose no more than 8 visible milestones.

If a real task has more than 8 subtasks, compress into rollups:

```text
1. Understand/context
2. Plan/contract
3. Implement core path
4. Integrate dependencies
5. Verify/test
6. Fix/iterate
7. Document/handoff
8. Final/acceptance
```

Use overflow metadata for details; do not spill past the 8 physical cells.

Example event shapes:

```json
{
  "kind": "agent.milestones.plan",
  "agentId": "seek",
  "runId": "2026-05-28T...",
  "taskTitle": "Build APC launcher POC",
  "visibleMilestones": [
    { "index": 1, "title": "Context", "state": "pending" },
    { "index": 2, "title": "Bridge", "state": "pending" },
    { "index": 3, "title": "Verify", "state": "pending" }
  ],
  "updatedAt": "2026-05-28T00:00:00Z"
}
```

```json
{
  "kind": "agent.milestone.update",
  "agentId": "seek",
  "runId": "2026-05-28T...",
  "milestoneIndex": 2,
  "state": "active",
  "summary": "Patching iTerm focus bridge",
  "updatedAt": "2026-05-28T00:00:00Z"
}
```

Canonical milestone states:

```text
pending
active
waiting
attention
blocked
review
passed / done
failed
cancelled
```

## Original APC MINI task-board LED language

The original APC MINI has limited/coarse colours, but that helps constrain the conceptual model. After the reliable reset sequence, Max confirmed the standard six states work on the grid:

```text
velocity 1 = solid green
velocity 2 = flashing green
velocity 3 = solid red
velocity 4 = flashing red
velocity 5 = solid yellow/amber
velocity 6 = flashing yellow/amber
```

Canonical v0 task-board mapping:

```text
off
  empty slot / no task

solid yellow (velocity 5)
  default unfinished task; captured/unworked/backlog/ready-to-start

flashing yellow (velocity 6)
  working, early stage, or soft dependency; waiting on another in-progress task; not a hard block

solid red (velocity 3)
  blocked; real blocker but not necessarily urgent/user-needed

flashing red (velocity 4)
  hard block / needs Max attention

solid green (velocity 1)
  complete / accepted / no action needed

flashing green (velocity 2)
  complete and ready for next handoff; standing by for relay/user/downstream task
```

This gives seven visible slot states including off.

## Original APC MINI reset-before-render

The original APC MINI can latch LED states. Before full-board renders, do:

```text
for each target note: Note Off velocity 127
short pause
for each target note: Note On velocity 0
short pause
for each target note: Note On desired velocity
```

This fixed false exceptions where notes 0,1,2 and 61 appeared not to respond; after reset, velocity 6 made the full grid flash yellow uniformly.

## Apple Notes task-card idea

Task-board slot creation can use Apple Notes as the human-facing task card.

Prefilled note/card should include:

```text
title
task summary
agent/lane assignment tag or folder
board slot id
state
created timestamp
source controller/profile
optional acceptance criteria
optional overflow/detail path
```

Example note body:

```markdown
# Swarmy Task: <short title>

slot: A1
agent: seek
state: draft
#swarmy-task #agent-seek

## Task

<dictated/requested task>

## Acceptance

- [ ] ...

## Board metadata

runId:
createdAt:
```

Machine-readable mirror should live in a swarmy runtime file/Pidge/ACP event stream, not only inside Notes.

## Day-to-day launcher modes

Physical controller mode buttons should switch between:

```text
focus mode:
  lane button focuses exact iTerm window/tab/session

dictation mode:
  lane button focuses the agent terminal/chat input, then Max can speak

silent / Alfred mode:
  lane button puts a prefilled silent-send command/prompt on clipboard; Alfred sends without needing exact terminal focus
```

For iTerm, use stable window IDs where possible, not mutable window indexes. Selecting by window index can jump to the wrong session when activation reorders windows.

## Roundtable integration

Swarm-deck must be part of swarmy design iteration, not just an output device.

Use three coordinated roundtables:

```text
architecture/contracts/backend
swarm-bench web Workbench
swarm-bar + swarm-deck native/controller interaction
```

A design iteration should pass only if the shared state can be rendered by both web and deck. If a roundtable/agent/task state cannot map to the APC MINI six-state language or the mk2 identity/status palette, it is not ready.

## Test workflow preference

For hardware visual tests with Max:

```text
announce exact test before running
run one bounded/scorable test
ask for observation
record the observation before the next test
```

Prefer static charts or labelled/countable sequences over rapid sweeps when brightness/colour is ambiguous.
