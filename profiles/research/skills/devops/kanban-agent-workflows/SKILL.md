---
name: kanban-agent-workflows
description: "Use when operating Hermes Kanban-style agent workflows: decomposing work for an orchestrator, assigning worker lanes, maintaining anti-temptation rules, and reviewing worker outputs."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [kanban, agents, orchestration, workers, devops]
    related_skills: [delegate, autonomous-coding-agents]
---

# Kanban Agent Workflows

## Overview

Use this umbrella for Hermes Kanban-style multi-agent work: an orchestrator decomposes work, workers execute bounded cards, and the parent verifies outputs. The core discipline is to keep orchestration and implementation separate.

## When to Use

- User asks to run a Kanban worker/orchestrator flow.
- A project is large enough to split into independent cards.
- Multiple coding/research/design agents need coordination.
- Worker output must be reviewed before integration.

## Orchestrator Responsibilities

- Decompose ambiguous work into small, independently verifiable cards.
- Define acceptance criteria and required evidence for each card.
- Route cards to appropriate workers/lanes.
- Avoid doing worker implementation work directly.
- Integrate only after verification.

## Worker Responsibilities

- Work only the assigned card.
- Read relevant context, execute concrete steps, and produce artifacts.
- Run verification commands and report exact output.
- Escalate blockers instead of broadening scope.
- Never silently modify unrelated files.

## Card Shape

Each card should include:

- objective
- relevant paths/URLs
- constraints and out-of-scope items
- acceptance criteria
- required verification commands
- expected deliverable format

## Anti-Temptation Rules

1. Orchestrators do not implement worker cards.
2. Workers do not redesign the plan.
3. No card is complete without verifiable evidence.
4. Integration requires parent review.
5. If a card expands, split it rather than hiding scope growth.
6. Do not force-load skills onto a Kanban worker unless you have verified that the target assignee profile has those skills installed/available. Unknown forced skills can crash the worker before it starts. Prefer no forced skills when handing a card to a profile whose local skill set is uncertain; put required prompt/doc paths in the card body instead.

## Kanban Skill-Loading Pitfall

When creating cards with `hermes kanban create --skill ...`, remember the skills are resolved inside the assignee profile, not necessarily the current profile. A skill that exists for the current agent may be unknown to `soop`, `builder`, `qa-eval`, etc. Also do not confuse a profile name with a skill name: `soop` is a profile/assignee, not a forced skill.

Safe pattern:

1. First inspect or infer the assignee's available profile/skill context if you need forced skills.
2. If uncertain, omit `--skill` and include exact prompt/doc paths in the body.
3. If a card crashes with `Unknown skill(s): ...`, comment on the failed card, create a replacement card without forced skills, and dispatch the replacement. Do not keep retrying the same crashing card.
4. If an old superseded crashing card is later unblocked by a resolver, reclaim it, add a comment pointing to the successful replacement, and block/archive it again so it cannot duplicate work or keep thrashing.

For fleet-level verification that every profile can load `kanban-worker`, and that default/SOOP have the expected Kanban skills, use `references/kanban-skill-availability-audit.md`.

For prompt-bundle distribution across department/workstream lanes, use `references/department-skill-lane-dispatch.md`.

For the scope-control correction from department skill-evolution work — Eval stays central, but unrequested Security/governance/process drag stays out of unrelated lanes — use `references/department-skill-lane-scope-correction.md`.

For cross-department prompt/profile workflows, use `references/cross-department-parent-routing.md`: assign the parent to `soop`/umbrella coordinator when Eval, Security, Dev, Design, Knowledge, Ops, and a subject department all need lanes; the subject department is then a child/review lane, not the parent.

For Zed-side execution through `zsoop`, use `references/zed-kanban-remote-dispatch.md`: a local Max-side card assigned to `zsoop` may be non-spawnable; when work must actually run on Zed, SSH to `Z`, sync needed artifacts into `/home/z9t-hub/know/...`, create the card with Zed's `~/.local/bin/hermes kanban create`, dispatch on Zed, and verify the remote run/workspace.

For user-authorized continuous execution after a successful phase, use `references/continuous-buildout-mode.md`: encode the "keep going" instruction into a parent/coordinator card, continue safe routine profile/docs/skill/spec work with backups and validation, and stop only for explicit hard gates such as secrets, live platform/API/CRM mutations, destructive deletes, unclear mechanics, or new security authority beyond approved guardrails.

For auditing whether every profile has Kanban-facing routing text, use `references/profile-description-audit.md`: parse top-level profile `profile.yaml` files for non-empty `description` fields, cross-check plain Kanban assignees, and avoid confusing aliases/skins/nested backup profile YAMLs with active profiles.

## Checking Whether a Kanban Graph Ran, Finished, or Blocked

When the user asks whether a Kanban job is still going, finished, or blocked, check the live board state rather than relying on memory of the earlier dispatch.

Fast pattern:

1. `hermes kanban --board <board> list` — get the current status of parent and children.
2. `hermes kanban --board <board> show <parent-task-id>` — confirm parent completion, child IDs, comments, and latest summary.
3. `hermes kanban --board <board> list --status blocked` — identify blockers separately from dependency-gated `todo` cards.
4. `hermes kanban --board <board> diagnostics` — distinguish active diagnostics/crashes from intentionally blocked review gates.
5. For running cards, inspect runs with `hermes kanban --board <board> runs <task-id>` and, if useful, log tail.
6. Report in four buckets: parent status, done children, blocked children, todo/dependency-gated children. State clearly if nothing is currently running.

When blocked cards remain, classify them precisely:

- **Stale/superseded blocker** — duplicate card intentionally blocked because a replacement completed.
- **Crash/unknown-skill blocker** — worker startup problem; do not retry without removing invalid forced skills or creating a replacement card.
- **Review-required blocker** — worker completed useful work and deliberately blocked for human approval; summarize the decision needed rather than calling the whole graph failed.

Avoid saying "the Kanban is done" when only the orchestrator parent is done but child graph work is blocked or still gated.

## Prompt-Pack Distribution Lanes

When the user asks you to send a prompt bundle to SOOP/Kanban and "begin now", do not merely write or summarize the prompts. Create an explicit parent coordination card and one bounded child card per department/workstream, with each card pointing to the prompt file and expected artifact. Then verify the cards are actually spawnable/running/done, not just present.

If the bundle requires multiple departments or independent review lanes, the parent should usually be assigned to `soop` / the umbrella coordinator. Do not assign the whole parent to the subject department just because the topic name matches; use that department as a child lane unless it alone owns all required review and execution.

Safe pattern:

1. Create the parent distribution/coordinator card for `soop` or the relevant department SOOP.
2. Create child cards for each prompt/workstream, with exact prompt paths and no forced skills unless the assignee's skill availability is verified.
3. If child cards are dependency-gated behind a parent but the user asked to "begin now", either let the parent complete quickly or remove/unlink the gates, promote children if needed, and run `hermes kanban dispatch`.
4. Inspect `hermes kanban show` / `runs` / `list` after dispatch and report real statuses: running, done, blocked, todo, or ready.
5. If a downstream review/synthesis gate is created, report those task IDs separately from the worker lanes.

Pitfall: a parent card that says it "distributed" prompts is not enough. The proof is spawned/running/completed child cards and artifact paths, not intent.

## Mid-Stream User Corrections and Stale Cards

When a user is actively correcting a doctrine, colour map, profile hierarchy, or other shared instruction, do not keep dispatching new cards as if the previous version is final. First establish live state and prevent stale work from continuing.

Safe pattern:

1. Inspect the current board/card state before acting: parent, replacement cards, running cards, blocked cards, and comments.
2. If an old/superseded card is running or ready, reclaim/block it with a clear comment instead of letting it duplicate or overwrite newer work.
3. If a user says they are "trying to understand where things are at" or "before you change anything", switch to read-only inspection. Do not send new Kanban comments, create cards, or patch files until they confirm.
4. Treat later user-supplied maps/doctrines as drafts unless explicitly confirmed as final. Report conflicts between live files, running cards, and the draft rather than applying it immediately.
5. When a card is blocked for human review, distinguish review-required blockers from crash/setup blockers. Do not describe a review gate as a failed run.
6. For superseded cards that crashed from unknown forced skills, leave them blocked/archivable and point users to the successful replacement card rather than unblocking the original.

## Lane Discipline and Scope Creep

When distributing research/evaluation/skill-evolution cards, keep workers inside the lane the user requested. Do not let workers convert a capability-improvement task into a broad governance, security, approval, or blocker-design exercise unless that was explicitly requested.

Max-specific pitfall from department skill-evolution work:

- If the requested lane is "research evidence, find skills, compare best examples, distill stronger skills, evaluate current skills," the output should make skills sharper, more capable, and measurably better.
- Do **not** add Security as a cross-department gate unless Security is in the role/card description, explicitly requested, or there is a glaring red-flag / everything-is-about-to-fall-down risk.
- Do **not** add approval/redaction/blocker gates as boilerplate. These can water down the skill and create Kanban drag.
- Evaluation is different from Security/process creep: Eval remains central for A/B testing, fixture design, and judging whether skill variants actually improve output quality.
- For Security Red-vs-Blue work, Eval is not optional review polish. Create an explicit Eval lane/card (`soop-eval` or `qa-eval`) to design or review constraints/sandbox/scoring, adjudicate winners, identify holes on both teams, write the battle report, and specify skill/profile/doc refinements before the next round.
- If a worker goes outside lane, correct the active card with a plain-language comment and, if needed, create a replacement synthesis card that removes the unrequested scope.

Card wording pattern:

```text
Stay in the requested lane: <lane>. Do not broaden into security/governance/process control unless explicitly requested. Preserve Eval for A/B testing and quality measurement. Produce capability-improving recommendations, not extra blockers.
```

## Verification Checklist

- [ ] Work split into bounded cards.
- [ ] Each worker got self-contained context.
- [ ] Outputs include artifact handles and command results.
- [ ] Parent verified claims before integration.
- [ ] Blockers and residual risks are visible.
