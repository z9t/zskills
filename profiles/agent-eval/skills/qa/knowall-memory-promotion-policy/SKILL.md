---
name: knowall-memory-promotion-policy
description: Strict policy for deciding what extracted session knowledge may enter durable memory, skills, project notes, KnowAll, or discard. Use before promoting transcript-derived facts or lessons into persistent stores.
---

# KnowAll Memory Promotion Policy

Use this when reviewing transcript-derived knowledge before it becomes durable.

## Core principle

Durable stores should reduce future steering, not preserve task logs.

## Destination decision tree

1. Is it supported by a source locator and excerpt?
   - no: discard
2. Will it still matter in 7+ days?
   - no: project note or discard
3. Is it a declarative fact about user/project/environment?
   - yes: memory candidate
4. Is it a repeatable procedure, checklist, workflow, or pitfall?
   - yes: skill candidate
5. Is it a quality failure, regression, hallucination, or parser issue?
   - yes: eval report candidate
6. Is it current project state or roadmap?
   - yes: project note candidate
7. Otherwise discard.

## Memory candidates

Approve only compact declarative facts.

Good:
- “User prefers short, direct plain-text CLI responses.”
- “Project 200ok treats o0k as a source-pack/provenance input.”
- “VibeLaw is the law/skills/reference foundation; Dennis is the companion/persona/product layer.”

Reject:
- “Fixed issue #12.”
- “Submitted PR abc.”
- “Phase 3 complete.”
- “Tests passed on run 2026-05-22.”
- “The agent did a good job.”

## Skill candidates

Approve when the lesson has:

- trigger conditions
- ordered procedure
- commands or checks where relevant
- pitfalls
- verification steps

Reject if it is only a vague preference or one-off result.

## Project notes

Use for state that is useful but may age:

- roadmap decisions
- current blockers
- architecture options
- migration status
- open questions

Must include date/source and should be revisited or expired.

## Eval report candidates

Use for:

- parser bugs
- hallucinated summaries
- missing source coverage
- repeated agent failure modes
- prompt/skill behavior gaps
- QA findings

## Automatic rejection list

Reject or downgrade anything containing:

- commit SHA as the main fact
- PR/issue number as the main fact
- “fixed”, “done”, “completed”, “merged” as the main fact
- run id or temporary artifact path as the main fact
- unsupported “always/never” rule from a single incident
- private/sensitive user data not required for future operation

## Output format

```text
Promotion verdict: PASS | BLOCKED

Approved:
- memory: ...
- skill: ...
- project_note: ...
- eval_report: ...

Rejected/downgraded:
- <candidate_id>: <reason>

Required remediations:
- <what to fix before promotion>
```
