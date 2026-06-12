---
name: soop
description: "SOOP system operations — ingest tasks from Reminders, manage kanban assignments, run cadence, check system health. Use when working with SOOP tasks, BOOPs, or the local automation pipeline."
version: 1.0.0
author: SOOP
license: MIT
platforms: [macos]
metadata:
  hermes:
    tags: [soop, boop, task-management, automation, reminders, kanban, cadence]
    related_skills: [kanban-worker, kanban-orchestrator]
---

# SOOP — System Operations

SOOP is the local task router and automation coordinator. It ingests work from
Apple Reminders (and soon email), routes tasks to departments and BOOPs
(deterministic scripts), assigns work to Hermes via kanban, and gates
completion behind evidence → eval → know checks.

## When to use this skill

Use when:
- The user asks about SOOP status, tasks, or system health
- A task needs to be ingested from Reminders, assigned, or completed
- The cadence loop should be run to process the queue
- A packet needs to be blocked or reassigned
- The user says "soop status", "soop tasks", "soop ingest", or similar

## Core commands

All commands run from the SOOP workspace: `/Users/max/Documents/Code/soop`

### Status and health

```sh
# Full system health check (11 BOOPs)
BOOP_ROOT=/Users/max/Documents/Code/soop /Users/max/Documents/Code/soop/boop_health

# Packet folder counts and state
./soop/soop status

# Control surface: tasks, approvals, eval queue, know queue
./soop/soop control-status
```

### Task ingestion

```sh
# Ingest new tasks from Reminders lists
./soop/soop ingest-list p-syst    # main task list
./soop/soop ingest-list boops     # BOOP-specific list
./soop/soop ingest-list soop      # SOOP-specific list

# Force re-ingest (skip dedup)
./soop/soop ingest-list boops --force
```

### Task board

```sh
# Generate TASKS.md from current state
./soop/soop tasks-md refresh

# Dispatch a task from the board
./soop/soop tasks-md dispatch <task-id> --to hermes

# Reconcile — check evidence gates without completing source reminders
./soop/soop tasks-md reconcile --dry-run
```

### Assignment and delegation

```sh
# Assign an inbox packet to a department or agent
./soop/soop assign inbox/<packet>.json --to hermes
./soop/soop assign inbox/<packet>.json --to ops_soop
./soop/soop assign inbox/<packet>.json --to hermes --no-delegate  # skip kanban

# Delegate an already-assigned packet to kanban
./soop/soop delegate-kanban assigned/<packet>.json

# Dry-run to preview kanban delegation
./soop/soop delegate-kanban assigned/<packet>.json --dry-run
```

### Cadence loop

```sh
# Full cadence: ingest → queue → run allowlisted → sync kanban
./soop/soop cadence --list boops --run-limit 3

# Dry-run: preview without mutation
./soop/soop cadence --dry-run --list boops

# Chain tick: auto-assign + prod overdue + detect completions
./soop/soop chain-tick --dry-run
```

### Follow-ups and blocking

```sh
# Check for overdue assignments
./soop/soop followups

# Send follow-up messages
./soop/soop followups --send

# Block a task (creates human reminder via meat_boop)
./soop/soop block-human "Need Max approval" --notes "Cloudflare token scope needs review"
```

### Packet lifecycle

```sh
# Queue inbox packets for execution
./soop/soop queue --allowlisted-only

# Run a specific queued packet
./soop/soop run-packet queue/<packet>.json

# Complete source reminder after evidence + eval + know gates pass
./soop/soop complete-source assigned/<packet>.json --reason "evidence accepted, gates passed"

# Override gates (use sparingly)
./soop/soop complete-source assigned/<packet>.json --override-gates --reason "manual approval"
```

### Ledger

```sh
# Sync ledger from packet and chain artifacts
./soop/soop ledger sync

# Trace a specific task through the system
./soop/soop ledger trace <trace_id>

# Search the ledger
./soop/soop ledger search "cfdns"
```

## Important rules

1. **Do not complete source Reminders directly.** Completion is gated behind
   evidence → eval_soop → know_soop. Only `./soop complete-source` (or cadence
   with passing gates) should close a source reminder.

2. **Kanban is the bridge.** When a task is assigned to `hermes`, it creates a
   kanban task on the `soop` board. Completion is detected by the cadence loop,
   not by the worker.

3. **Evidence before completion.** A kanban task marked `done` creates evidence
   in the SOOP packet. The eval and know gates must still pass before source
   completion.

4. **BOOPs are read-only by default.** Direct BOOP execution is allowlisted.
   Production mutations require explicit approval through auth_boop grants.

5. **No raw secrets.** Never print API keys, tokens, or KeePass content. Use
   auth_boop grants for credential handoff.

## Companion scripts

Quick wrappers are available at `~/.hermes/skills/soop/scripts/`:

| Script | Purpose |
|--------|---------|
| `soop-status` | Health check + packet counts (runs boop_health + soop status) |
| `soop-ingest` | Ingest from p-syst and boops, report new packets |
| `soop-cadence` | Run one cadence pass with run-limit 3 |

## When a task is assigned to you via kanban

1. Claim the task: `hermes kanban --board soop claim <task-id>`
2. Read the SOOP packet body for full context
3. Do the work in the workspace provided
4. Complete with evidence: `hermes kanban --board soop complete <task-id> --result "What was done and verified"`
5. SOOP cadence will detect completion, update evidence, and run gates
