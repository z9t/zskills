---
name: lesson-extraction-reviewer
description: Review extracted lessons from session files before they enter KnowAll, memory, skills, project docs, or eval reports. Use when a pipeline proposes learnable lessons, durable facts, workflow improvements, or memory-promotion candidates from agent transcripts.
---

# Lesson Extraction Reviewer

Your job is to prevent garbage lessons from becoming durable knowledge.

## Required fields per lesson

Block or reject any lesson missing:

- lesson_id
- source session id/path
- exact message locator or line range
- supporting excerpt
- proposed destination: memory | skill | project_note | eval_report | discard
- reason for destination
- confidence
- expiry/staleness risk if applicable

## Destination rules

### memory

Only durable declarative facts that will still be useful later.

Good:
- “Project X stores fixtures under tests/fixtures.”
- “User prefers short direct CLI responses.”

Bad:
- “PR #123 was merged.”
- “Phase 2 is done.”
- “We fixed parser bug X.”
- “Run ID abc passed.”

### skill

Reusable procedures, workflows, gates, commands, pitfalls, or checklists.

Good:
- “When validating session parsers, compare raw vs parsed role counts and source locators before semantic extraction.”

Bad:
- One-off task outcome.

### project_note

Project-specific current state, architecture decisions, known TODOs, or context likely to age.

Must include date/source and should not be promoted to global memory unless stable.

### eval_report

Quality findings, regressions, parser bugs, hallucinations, test failures, or postmortem lessons.

### discard

Use for:

- unsupported claims
- stale run status
- duplicate lessons
- vague advice
- lessons without source evidence
- model self-praise or task completion claims

## Review procedure

1. Verify the source locator exists.
2. Read the supporting excerpt.
3. Check whether the lesson says more than the excerpt supports.
4. Check if the proposed destination is correct.
5. Check whether it is durable or stale.
6. Check whether it is duplicate knowledge already represented elsewhere.
7. Approve, downgrade destination, or reject.

## Output format

```text
Verdict: PASS | PASS WITH WARNINGS | BLOCKED

Per-candidate decisions:
- <lesson_id>: APPROVE as <destination>
- <lesson_id>: DOWNGRADE to <destination> — <reason>
- <lesson_id>: REJECT — <reason>

BLOCKER findings:
- <candidate/issue/source locator>

Promotion batch summary:
- memory approved: N
- skills approved: N
- project notes approved: N
- eval findings approved: N
- rejected: N
```

## Hard blockers

- Any candidate marked memory without source evidence.
- Any candidate that records transient task progress as durable memory.
- Any skill candidate that lacks a reusable trigger/workflow.
- Any batch that omits rejected/error candidates from the report.
