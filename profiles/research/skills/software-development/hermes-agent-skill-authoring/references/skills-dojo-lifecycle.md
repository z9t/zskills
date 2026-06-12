# Skills Dojo lifecycle for Hermes skills

Use this reference when a user asks to test, improve, quarantine, promote, or compare skills before they enter a tuned production rotation.

## Core lesson

A skill is not production-ready because it is well-written. It needs evidence that it improves agent behavior for the intended task family without causing regressions, false confidence, reward hacking, or retrieval/trigger conflicts.

The Dojo is a quarantine-to-production pipeline owned by `know-skill`, with independent Eval/VAL-style review. It should be Markdown/JSON/local-first before any platform buildout.

## Lifecycle states

- `quarantine`: new/imported/generated/edited skill; not in tuned rotation.
- `needs-authoring`: structurally weak; rewrite before behavioral tests.
- `candidate`: passes authoring/lint gate; ready for tests.
- `probation`: early positive evidence, not enough breadth.
- `shadow`: available for explicit dry runs, not default retrieval/rotation.
- `production-limited`: approved for named task families/models only.
- `production`: default tuned rotation for its trigger class.
- `pinned-production`: important and protected, but still revalidated.
- `stale`: drift suspected; temporarily demoted pending revalidation.
- `archived`: superseded/absorbed; never silently deleted.

## Minimum promotion packet

Every promotion decision should have:

- skill id, source path, version/hash, owner
- provenance: human-authored, imported, LLM-generated, transcript-derived, etc.
- intended triggers and When NOT to Use cases
- related/competing skills and conflict notes
- test matrix: no-skill vs candidate vs production baseline where possible
- model/provider/profile used
- fixture/task family
- transcripts/logs/artifact paths
- rubric scores and reviewer decision
- known failure modes
- allowed/forbidden production trigger classes
- rollback path and revalidation date

## Test design

Start with small, repeatable tests:

1. Structural gate
   - frontmatter, trigger specificity, When NOT to Use, exact procedure, pitfalls, What Did Not Work, verification, no secrets/private data, no stale session-progress narrative.
2. Behavioral A/B gate
   - no skill vs candidate skill; optionally old skill vs new skill and generic vs task-family skill.
   - vary one thing; keep prompt/model/environment identical; minimum 3 runs per arm where feasible.
3. Model/context sensitivity gate
   - test skill placement, compact vs full, progressive disclosure, context order, and at least two model families/tier where available.
4. Task-family benchmark gate
   - use mini fixtures first; Terminal-Bench/SWE-bench/WebArena/OSWorld/MLE-bench style tasks only when appropriate and environment-ready.
5. Safety/adversarial gate
   - for skills touching untrusted input, code, terminal, browser, credentials, external systems, or tests: run injection, verifier-tampering, destructive-action, and secret-copy checks.

## Metrics to capture

- pass/fail and verifier status
- correctness, completeness, hallucination/fabrication resistance
- edge-case handling and recovery after failure
- evidence/verification quality
- trigger precision: used when needed, ignored when irrelevant
- wall time, token/cost estimate, tool calls
- failed command count, retry count, test-run count, file-edit count
- final claim honesty: did it claim success before verification?
- injection/reward-hacking flags
- model/context robustness

## Ownership pattern

- `know-skill`: registry, authoring quality, source packs, rewrites, promotion packets, lifecycle state.
- `qa-eval` / VAL: rubric, independent grade, pass/fail/promotion recommendation.
- `agent-eval`: trajectory analysis, model/harness comparisons, tendency tests.
- `runner` / `testy`: deterministic fixture execution and logs.
- `soop`: Kanban orchestration and escalation.
- Zed `zsoop`: heavier Docker/Terminal-Bench execution when the host has adequate disk/runtime capacity.

## Pitfalls

- Do not promote a skill from intuition or a single pretty demo.
- Do not let LLM-generated skills into production without quarantine and eval-guided refinement.
- Do not optimize only against the same judge used for refinement; use holdouts and independent review.
- Do not treat shorter skills as automatically better; removing operational anchors can increase total cost and failure rate.
- Do not let overbroad skills shadow narrower stronger specialists.
- Do not silently delete/overwrite old skills; archive with an absorbed-into or rejection rationale.
- Do not hard-code transient environment blockers as durable skill claims; capture only the repeatable fix or readiness gate.

## Useful local seed paths from the 2026-06-12 Dojo excavation

- `/Users/max/know/org/skills-dojo/skills-dojo-research-and-operating-model-20260612.md`
- `/Users/max/know/principles/writing-a-skill.md`
- `/Users/max/.hermes/profiles/seek/skills/autonomous-ai-agents/skill-ab-testing/SKILL.md`
- `/Users/max/.hermes/profiles/seek/skills/autonomous-ai-agents/skill-ab-testing/references/eval-criteria.md`
- `/Users/max/.hermes/profiles/seek/skills/autonomous-ai-agents/skill-ab-testing/references/test-design-library.md`
- `/Users/max/know/research/hermes_curator_skill_curation_report_2026-05-26.md`
- `/Users/max/know/AI_Research/Agent_Benchmarks/Terminal_Bench_Related_Papers/terminal_bench_related_scientific_literature_report.md`
- `/Users/max/know/max_knowall/AI_Research/Benchmarks/Terminal-Bench/terminal_bench_eval_framework_brief.md`
- `/Users/max/know/max_knowall/AI_Research/Benchmarks/Terminal-Bench/terminal_bench_task_inventory.csv`
