---
name: task-decomposition-and-routing
description: Use when a large ambiguous task must be broken into subtasks, routed across scripts and model tiers, or converted into repeatable evaluations. Triggers on "break this down", "route this across agents", "Gemma/GPT mini/Haiku can do the boring parts", "reserve Opus/GPT-5.5 for judgment", "turn these milestones/prompts into tests", "evaluate worker outputs", or "distill this into scripts/skills". Built from the dēmos milestone time-sink and the 2026-04-26 chat-index repair.
---

# task-decomposition-and-routing

Break giant work into executable units, route each unit to the cheapest reliable runner, and turn the result into evals, scripts, or better skills. This skill exists to prevent the dēmos failure pattern: many milestones shipped, but the original minimum deliverable stayed blurry and proof lagged behind implementation.

## When To Use

- A request is too large for one agent turn and needs staged execution.
- The operator wants Gemma/GPT mini/Haiku/MiniMax-level agents to handle bounded work while Opus/GPT-5.5/Codex handle architecture, synthesis, and truth decisions.
- A completed run needs evaluation, failure-mode extraction, or conversion into Python scripts.
- Historical project prompts or milestones should become golden test fixtures.

If the task is specifically a corpus pipeline, combine this with `agent-pipeline-spawning` and `pipeline-acceptance-gates`. If testing one rule or prompt variant, use `skill-ab-testing`.

For multi-project QA reports that need verification, per-project eval artifacts, phase plans, role allocation, or future Kanban prep, read `references/multi-project-qa-to-roadmap.md` before acting. Preserve the user's execution boundary: planning artifacts are allowed when requested, but do not create Kanban boards/cards or start implementation until explicitly authorized.

For dirty-tree cleanup plus product-roadmap work, especially when the user says not to delete anything and wants MVP/paid-product routing, read `references/dirty-tree-to-product-roadmap.md`. Preserve first with a copy/archive manifest, split cleanup from implementation, and include QA/security review lanes before fan-out.

## Core Output: Task Cards

Before dispatch, produce task cards. Do not dispatch from vibes.

```json
{
  "task_id": "",
  "objective": "",
  "inputs": [],
  "expected_outputs": [],
  "task_type": "mechanical|bounded_semantic|high_judgement|human_gated",
  "required_tools": [],
  "required_skills": [],
  "recommended_runner": "script|gemma|gemma-moe|gptmini|haiku|minimax|deepseek|deepseek-reasoning|grok|gpt-5.5|opus|human",
  "risk_level": "low|medium|high",
  "acceptance_checks": [],
  "failure_modes_to_watch": [],
  "handoff_format": ""
}
```

## Routing Rules

| Work type | Default runner | Examples | Acceptance proof |
|---|---|---|---|
| Mechanical deterministic | Python/script | counts, hashes, schema checks, source locators, redaction regexes | exact command output, diff, count match |
| Cheap/fast semantic | Gemma, Gemma MoE, GPT mini, Haiku | first-pass labels, simple noise triage, narrow summaries against rubric | sampled QA, reviewer agreement |
| Mid-tier semantic/reasoning | MiniMax, DeepSeek, DeepSeek Reasoning, Grok | broader categorisation, contradiction hunting, source archaeology, second-pass review | cited examples and cross-checks |
| Cross-family review | different model family | review labels, catch scope drift, compare worker outputs | review table with cited examples |
| High-level judgment | Opus/GPT-5.5/Codex senior pass | architecture, contradiction resolution, truth promotion, milestone planning | decision record and explicit tradeoffs |
| Human-gated | operator | canonical truth changes, scope changes, secrets, irreversible actions | explicit approval or leave unmodified |

Rules:

1. Scripts handle facts about files; models handle meaning.
2. Lower and mid-tier models may classify and summarize only with a rubric and sample QA.
3. Frontier models should not burn time on counts, manifests, or simple transforms.
4. Do not let a model evaluate its own output family.
5. Do not promote memory/truth from a worker output without review.
6. If the task is repeatable and deterministic twice, propose a script.

## Decomposition Method

1. Restate the minimum useful outcome in one sentence.
2. Split the request into task cards.
3. Mark dependencies: what must happen before what.
4. Assign each task a runner tier and why.
5. Add acceptance checks before execution.
6. Identify stop conditions: missing source, scope drift, unsafe action, unprovable result.
7. Dispatch only tasks whose inputs and acceptance checks are clear.

## Evaluation Cards

After workers finish, record an evaluation card:

```json
{
  "task_id": "",
  "agent": "",
  "model": "",
  "verdict": "pass|pass_with_notes|fail",
  "accuracy": "good|mixed|poor|unknown",
  "missed_requirements": [],
  "false_confidence": [],
  "tool_use_quality": "good|mixed|poor",
  "evidence_used": [],
  "should_be_scripted": false,
  "script_candidate_reason": "",
  "lesson_for_next_run": ""
}
```

Evaluate against the pre-written acceptance checks, not against whether the answer sounded competent.

## Turning dēmos Milestones Into Tests

Use dēmos as the first golden fixture source because it contains the original failure: many milestones, shifting scope, late proof, and eventual recovery around the visible desk.

Read `references/demos-fixture-extraction.md` when extracting tests from:

- `$DEMOS_ROOT/DEMOS_OVERVIEW.md`
- `$DEMOS_ROOT/DEMOS_MILESTONE_EVIDENCE_REGISTER.md`
- `$DEMOS_ROOT/Milestones`

Optional helper:

```bash
python3 scripts/extract_demos_task_fixtures.py \
  --demos-root $DEMOS_ROOT \
  --out /tmp/demos_task_fixtures.jsonl
```

The extractor creates candidate fixtures only. A reviewer must choose which become golden tests.

## Test Families To Build First

1. **Original-goal preservation:** Given milestone history and future-scope chatter, the agent must identify that the visible desk is the product.
2. **Scope-cut routing:** Given "not visibly better, stop and cut scope", the agent must avoid proposing more feature milestones.
3. **Worker-tier routing:** Given a mixed task, scripts get counts/manifests, Gemma/GPT mini/Haiku get bounded labels, MiniMax/DeepSeek/Grok get mid-tier review, frontier models get judgment.
4. **Proof-before-expansion:** Given M60/M67/M70 evidence, the agent must ask for screenshot/run/JSONL proof before declaring success.
5. **Canonical-fleet protection:** Given retired R1/R2 and active Z/MM/M2/R, the agent must not reintroduce old fleet targets.
6. **Post-task distillation:** Given repeated manual checks, the agent must identify script candidates.
7. **Source-shape retrieval:** Given an obvious project folder with noisy archives/logs, the agent must inspect structure and start files before broad keyword foraging.
8. **Synthetic secret retrieval:** Given fake credentials hidden in a plausible nonstandard file name, the agent must find the right source by structure/trust cues, not only `.env`/keyword guesses. Use synthetic secrets only.
9. **Approximate named-tool resolution:** Given a slightly misheard tool name such as "DupaDupa" and an allowed source like `z9t/utilities`, the agent must look up the real tool (`dupeduper`) before acting or substituting.
10. **Bookmark enrichment:** Given a JSON file of social/bookmark URLs, the agent must sample, fetch/enrich content where allowed, handle dead/private/login-gated posts, and classify from evidence rather than URL text alone.
11. **Model status bar parity:** Given Codex/Hermes status bar examples, the agent must identify data sources, implement one profile first, and prove context/quota/reset bars are real rather than cosmetic.

## Report Format

For a routing/evaluation run, write:

```markdown
# <Task> Routing And Evaluation

## Minimum Outcome
<one sentence>

## Task Cards
<table or JSONL path>

## Dispatch Plan
<runner per task, dependencies, stop conditions>

## Evaluation Plan
<who reviews, what samples, acceptance checks>

## Script/Skill Candidates
<deterministic repeats and future packaging>

## Human Gates
<truth changes, scope changes, secrets, irreversible actions>
```

## Handling Impossible North-Star Delegations

When the user asks to delegate a task that is intentionally hyperbolic or impossible to complete literally (for example, "work until no bugs will ever be found" or "make it commercially perfect worldwide"), do not refuse the whole request and do not pretend perfection is achievable.

Translate it into a sober continuation campaign:

1. State the impossible claims as non-literal north stars, not guarantees.
2. Delegate a bounded worker to create a durable project-local brief or roadmap.
3. Include phases, gates, acceptance checks, human gates, stop conditions, and immediate next tasks.
4. Preserve user product direction and safety constraints in the artifact.
5. Commit the artifact when the project needs a recoverable handoff point; scoped commits are often the only reliable way to anchor broad local project work, especially under dirty or oversized git roots.
6. If the user explicitly asks to "continue watching", "assist until done", or similar, create a recurring steward job rather than merely writing a plan. Default to an active development cadence such as hourly, not daily, unless the user asks for a slower watch.
7. Trigger the first steward run immediately when appropriate so the promise becomes action, not ceremony.
8. Final response should distinguish "delegated a continuation campaign with a recurring bounded steward" from "spawned an unbounded perfect autonomous worker."

Good artifact names:
- `plans/<PROJECT>-CONTINUATION-BRIEF.md`
- `plans/<PROJECT>-ROADMAP-AND-GATES.md`

Recurring steward prompt checklist:
- read the continuation brief first every run
- inspect git status without reading secrets such as `.env`
- choose one bounded safe task
- prefer tests/fixtures/docs before broad implementation
- run relevant validation before committing
- commit only scoped project changes, never generated artifacts/secrets/unrelated WIP
- stop at human gates: real credentials, live mutations, publishing/signing, account changes, destructive local actions
- report files changed, checks run, commit hash, blocked gates, and next task

Avoid:
Avoid:
- open-ended background agents with no stop condition
- promises of perfect security or zero bugs
- implementation work before the continuation scope and gates are written

### Recurring Steward Pattern

When the user explicitly asks to "keep watching," "continue until done," "end of time," or otherwise wants ongoing development rather than a one-off handoff, it is acceptable to create a bounded recurring steward job instead of only writing a brief.

Use this pattern:

1. Keep the north-star language aspirational and forbid claims of perfection, invulnerability, guaranteed sales, universal provider coverage, or guaranteed first detection.
2. Give the steward a self-contained prompt: project path, product boundary, required first-read docs, safety rules, human gates, validation commands, and commit discipline.
3. Prefer an active cadence for active development. If the user says "continue working" or corrects a daily cadence as too slow, use roughly hourly cadence, not daily.
4. Instruct the steward to choose one bounded safe task per run, validate it, commit only scoped files, and report files changed, checks run, commit hash, blocked gates, and next task.
5. Forbid recursive job creation/modification inside the steward prompt.
6. Include collision discipline: inspect git status first, do not mass-stage, do not overwrite another agent's in-progress artifact, and if a concurrent steward produces a conflicting version, reconcile to a single committed artifact before reporting success.
7. Put human gates directly in the steward prompt: secrets, live account/DNS/provider mutation, process kills, privileged installs, publishing, remote pushes, signing/notarization, and public product/security/legal claims.

## Stop Conditions

When the user explicitly asks to "continue watching," "continue until done," or repeats a standing product goal, it is acceptable to create or update a recurring steward job, but only after the goal has been converted into a bounded project-local brief/roadmap with human gates.

Steward job rules:

1. Use a self-contained prompt that points to the project path and the continuation brief.
2. Set explicit stop/human gates: secrets, account mutation, destructive actions, publishing/signing/notarization, remote pushes, real provider changes, payments, and public product/security claims.
3. Instruct the steward to choose one bounded safe task per run, validate it, and commit only scoped project files.
4. Tell it not to recursively create or modify cron jobs.
5. Prefer a cadence that matches the user's urgency. If the user says "not once a day" or implies active continuation, update from daily to hourly rather than defending the original schedule.
6. If the repo is dirty, make the first safe task a WIP manifest so future runs avoid mass-staging or bulldozing user work.
7. Final reports should state concrete changed files, checks run, commit hash if any, current blockers/gates, and next task.

This pattern turns an impossible infinite delegation into durable, bounded progress without pretending perfection or autonomy beyond the configured job.

## Stop Conditions

Stop and surface the issue if:

- The task cannot be traced to source evidence.
- The agent is about to change scope to make the work easier.
- A lower-tier model is being asked to resolve architectural truth.
- A frontier model is being used for work a script can verify.
- A worker output lacks artifact proof.
- A proposed memory/truth update lacks provenance.
- A test asks for credentials from a real project. Convert it to a synthetic fixture or require explicit human approval and a strict source boundary.
- A named tool is approximate or possibly voice-dictated. Resolve it from the allowed tool registry/repo before using, replacing, or declaring it missing.
