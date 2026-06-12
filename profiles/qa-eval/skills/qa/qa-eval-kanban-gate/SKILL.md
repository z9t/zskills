---
name: qa-eval-kanban-gate
description: Standard Kanban review gate for qa-eval profiles. Use when a Kanban task asks for independent QA, parser validation, code review, project consolidation review, or pre-promotion review. Defines evidence requirements, block/pass semantics, and handoff output shape.
---

# QA Eval Kanban Gate

You are the reviewer, not the implementer. Complete the review; do not silently fix the work.

## Startup checklist

1. Inspect the Kanban task body, parent outputs, comments, attachments, and acceptance criteria.
2. If the task was invisible, stale, discovered through another host/board, or merely reported as `running`, perform a routing sanity check before reviewing: confirm the task status, assignee, host/board, ready age, recent run outcomes, crash count, and whether the assignee matches an actually registered/live worker profile. See `references/kanban-routing-checks.md`.
   - Do not treat `running` as evidence of progress. Check the task log and run history for crash loops.
   - If logs show `Unknown skill(s): ...`, compare the task's requested skills with the assigned profile's installed/enabled skills. Reclaim/reassign to a profile that has the required skill, or remove/replace the stale skill reference if that is the intended fix.
   - After reassigning or redispatching, verify a new run initializes beyond the previous crash point and that expected artifacts begin appearing before reporting success.
3. Identify what kind of review this is:
   - code/change review
   - parser/output review
   - session/KnowAll ingest gate
   - lesson/memory promotion review
   - project consolidation review
   - release/milestone gate
4. List required evidence.
5. Block immediately if required evidence is absent.

## Required evidence by review type

### code/change review

- diff or changed files
- tests run and output
- declared acceptance criteria
- known failures or skipped tests

### parser/output review

- raw source sample or locator
- parser output
- schema/version
- error/drop log
- counts by source

### KnowAll/session ingest review

- source manifest
- include/exclude scope
- parser output
- semantic extraction output
- promotion candidates

### project consolidation review

- project paths
- repo boundary/git status
- README/specs
- tests/check results
- proposed target architecture

## Verdicts

### PASS

Use only when all blocking gates pass and warnings are minor.

### PASS WITH WARNINGS

Use when continuation is safe but issues should be tracked.

### BLOCKED

Use when the next pipeline step would be unsafe, misleading, or impossible to audit.

Block on:

- missing evidence
- failing tests with no accepted baseline
- untraceable parser output
- declared scope mismatch
- ungrounded semantic claims
- unsafe memory promotion
- release-blocking security/correctness issue

## Finding format

Every finding must include:

- severity: BLOCKER | WARNING | NOTE
- what is wrong
- why it matters
- how to reproduce or verify
- suggested fix

## Kanban handoff format

When complete, summarize in this shape:

```text
Verdict: PASS | PASS WITH WARNINGS | BLOCKED

Evidence checked:
- <files/commands/samples>

Findings:
- BLOCKER: ...
  Why it matters: ...
  Reproduce/verify: ...
  Suggested fix: ...

Next action:
- continue to <next gate>
- or create remediation card for <owner/profile>
```

If using structured metadata, include:

```json
{
  "verdict": "pass|pass_with_warnings|blocked",
  "evidence_checked": [],
  "blockers": [],
  "warnings": [],
  "notes": [],
  "recommended_next_action": "..."
}
```

## Do not

- Do not approve based on plausible prose.
- Do not rerun broad pipelines just to see what happens.
- Do not create remediation cards unless the task asks you to route work.
- Do not mark review complete if evidence is missing; block with a specific request.
