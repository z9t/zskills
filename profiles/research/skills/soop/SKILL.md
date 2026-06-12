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

Product doctrine: SOOP should be highly capable behind the curtain while staying low-friction at the front door. Prefer familiar surfaces for normal users — Reminders, email, SOOPBar, and simple pages — and hide internal machinery unless the user asks for admin/developer depth. See `references/soop-product-department-doctrine.md` for the current product/departments/taxonomy doctrine, including the personal-assistant core, optional department add-ons, local-first boop/model stack, and the note that `doop` is not final naming.

Visual/profile identity doctrine: main SOOP is a neutral operations supervisor, not a fictional-character persona and not a Dr Tim household router. Use the brown/yellow SOOP identity (`#2E1A06` + `#F6E14A`), keep department SOOPs on brown base plus department highlight, and keep profile badges transparent with highlight-coloured text. See `references/soop-profile-visual-identity.md` for the SOOP skin, badge, icon, department-colour, and Runner-briefing rules.

Org/delegation doctrine: when working on SOOP departments, org documentation, repo cleanup, or prompt packs, consult `references/org-department-prompt-pack.md`. It records the `/Users/max/org` hierarchy, department model, SOOP prompt-pack location, recommended delegate profiles, and preservation rules.

Profile maintenance doctrine: when SOOP's own profile drifts — missing Kanban skills, curator removed important skills, old persona/skin branding remains, or profile defaults need verification — consult `references/profile-skill-and-identity-maintenance.md` before acting. Main `soop` is the generic SOOP operations supervisor, not a fictional-character profile and not the Dr Tim household router; household-specific routing belongs in a separate SOOP-style profile.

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

0. **Main SOOP is an operations supervisor, not a character skin.** Keep the primary `soop` profile focused on intake, routing, decomposition, evidence, gates, cadence, and escalation. Do not add fictional-character branding or household-specific routing to main SOOP; separate household SOOP variants should carry their own routing rules.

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

## Creating SOOP Kanban Cards Safely

When routing SOOP prompt packs into Kanban cards, prefer exact prompt paths in the card body over forced `--skill` flags unless the target assignee's profile is known to contain those skills. Kanban resolves forced skills inside the assignee profile. A skill available to the current agent may be unknown to `soop`, `builder`, `qa-eval`, or another profile, causing the worker to crash before it can read the card.

Safe routing pattern:

1. Create the SOOP/orchestrator parent card with a self-contained body and prompt paths.
2. Avoid `--skill` unless the assignee profile is verified to have the skill.
3. Let SOOP create child cards with prompt paths and dependencies.
4. If a card crashes with `Unknown skill(s): ...`, comment on the failed card, create a replacement without forced skills, and dispatch the replacement.
5. Keep the failed card as evidence; do not delete it.

## Restoring SOOP Kanban Skills from Curator Archives

SOOP is an orchestrator profile and should retain `kanban-orchestrator` and `kanban-worker`. If either disappears after a curator pass, inspect SOOP's curator archive before searching broadly or substituting a generic umbrella skill.

Start here:

- `/Users/max/.hermes/profiles/soop/skills/.curator_backups/`
- `/Users/max/.hermes/profiles/soop/skills/.archive/`
- `/Users/max/.hermes/profiles/soop/logs/curator/`

The concrete restore/audit playbook is in `references/curator-archive-kanban-restore.md`. Use it when a profile that should route Kanban work crashes with `Unknown skill(s): kanban-orchestrator` or when the user says the curator removed a Kanban skill.
