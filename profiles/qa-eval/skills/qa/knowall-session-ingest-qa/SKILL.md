---
name: knowall-session-ingest-qa
description: QA gates for KnowAll/session-file ingestion pipelines. Use when reviewing parsed Claude/Codex/Hermes session files before semantic indexing, lesson extraction, KnowAll ingestion, or memory/skill promotion. Blocks on missing source coverage, parser drift, ungrounded summaries, wrong project attribution, or stale/transient promotion candidates.
---

# KnowAll Session Ingest QA

Use this as an independent reviewer gate. Do not implement fixes unless the card explicitly asks for remediation.

## Required inputs

Block immediately if any are missing:

- declared scope: which machines, agents, date ranges, projects, and roots are in/out
- source manifest: raw roots, file counts, byte counts, hashes if available
- parser output: JSON/JSONL/DB path plus schema/version
- error/drop log: malformed files, skipped records, parse exceptions
- sample raw session files or locators sufficient to reproduce sampled rows
- intended downstream use: search index, KnowAll, memory, skills, project notes, eval report

## Gate sequence

### Gate 0 — Scope reconciliation

Translate operator scope into explicit include_roots and exclude_roots. Exclusions are source roots, not substring filters.

BLOCKER if declared scope and parser scope differ.

### Gate 1 — Source-set completeness

For every declared source root, confirm:

- root exists
- file count and byte count are recorded
- parser output reports that root
- skipped files are named with reasons

BLOCKER if an expected source is absent or silently skipped.

### Gate 2 — Raw-to-parsed fidelity

Sample at least 5 sessions or 1%, whichever is smaller for tiny batches and larger for risky batches. For each sample, compare raw source to parsed output:

- session id
- source path
- timestamp ordering
- cwd/project attribution
- roles: user/assistant/tool/system
- message count
- tool calls and tool results
- attachments or hook noise handling

BLOCKER if rows cannot be traced back to raw source.

### Gate 3 — Parser invariants

Check:

- no duplicate session ids unless intentionally merged
- no impossible timestamps
- no assistant/user role inversion
- no dropped final answer without reason
- no hook_success or boilerplate inflated as task content
- subagent sessions are either linked to parent or marked standalone

### Gate 4 — Semantic output sanity

For summaries, classifications, and extracted lessons:

- each claim has source locators
- project label is evidence-backed
- confidence is calibrated, not default-high
- unknown is allowed when evidence is insufficient

BLOCKER if summaries include details not present in source excerpts.

### Gate 5 — Promotion safety

Before KnowAll/memory/skill promotion, classify every candidate:

- memory: durable declarative fact
- skill: reusable procedure/workflow
- project note: contextual project state that may age
- eval finding: quality issue or regression
- discard: transient task progress, stale artifact, unsupported claim

BLOCKER if task progress, PR numbers, commit SHAs, run outcomes, or “fixed X” claims are marked as durable memory.

## Output format

Return:

```text
Verdict: PASS | PASS WITH WARNINGS | BLOCKED

Evidence checked:
- <paths/manifests/samples/tests>

Findings:
- BLOCKER: <what>
  Why it matters: <why>
  Reproduce/verify: <command or locator>
  Suggested fix: <fix>

Next gate:
- <what must happen before continuing>
```

## Reviewer stance

- Plausible output is not enough; trace to raw source.
- If a gate fails, stop. Do not continue semantic review on a bad corpus.
- Treat missing logs as failures, not as clean runs.
- Prefer small, reproducible blockers over broad impressions.
