# Pipeline Build Session — 2026-05-20

Architecture decisions from the initial skill A/B testing pipeline build.

## Profile decisions

### knall (knowledge integrator) — created
Cloned from `research` profile. Model: gpt-5.5 (openai).
- Why new: no existing profile combined literature search + trend analysis + recommendation generation
- Why gpt-5.5: needs strong reasoning for lit search synthesis, cross-family check against prior runs
- Why clone from research: inherited skills include arxiv, sci-hub, annas-archive, web search

### qa-eval — model changed
Model: MiniMax-M2.7 → gpt-5.5 (openai).
- Why: cross-family grading. Most workers under test use deepseek or minimax.
  MiniMax grading MiniMax = same-family bias (invalid). GPT-5.5 grades both families cleanly.
- Credential strategy updated: minimax:fill_first → openai:fill_first

### soop — SOUL updated
Added Stage 4 eval pipeline duties: reads knall reports, APPROVEs/REJECTs/RETESTs,
determines next test cycle, creates kanban tasks for approved implementation work.
Profile list expanded to include qa-eval and knall.

## Cron schedule choices

### skill-ab-pipeline-weekly: Monday 10am AEST
Full pipeline run — all pending tests. Runs at 10am to avoid the 9am API balance check
and 8:30am papers download cron jobs. Same time slot as "Weekly free model refresh"
(also 10am Monday) — both are weekly maintenance, fine to run concurrently.

### skill-ab-run-next-test: Wednesday 2pm AEST
Single-test execution. Mid-week, mid-afternoon — gives time to review Tuesday if needed.
Runs one test at a time to avoid overwhelming the Kanban board with parallel eval tasks.

## Script pattern: data-collection for cron context

The pipeline script (`scripts/skill-ab-pipeline.py`) doesn't execute tests — it
collects context (registry state, profile models, prior results) and prints JSON.
The cron job's agent reads this context from stdin and drives the actual pipeline.

Rationale:
- Collecting data is deterministic (Python script)
- Deciding what to run and how is judgment (LLM)
- The script provides the ground truth; the agent reasons about it

This pattern generalises: any cron job that needs to know "what's the current state"
before acting should use a data-collection script, not embed that logic in the prompt.

## Test registry format

JSON at `~/.hermes/eval/test-registry.json`. Each test has:
- `id`: unique identifier (ab-<pattern><NNN>)
- `pattern`: A/B/C/D matching the test design patterns in SKILL.md
- `variable`: the single thing being varied
- `hypothesis`: what we expect to find
- Profile setup: control vs variant (pattern A/B/D) or variants array (pattern C)
- `variant_needs_clone`: whether a new profile must be created before running
- `task`: identical task prompt for all variants
- `model`/`grader_model`: worker and grader models
- `runs_per_variant`: minimum 3 to average LLM stochasticity
- `status`: pending → running → completed | failed

Results saved to `~/.hermes/eval/results/<test-id>.json` with composite scores
and structured findings.

## Lessons for next build

1. **Pre-verify profile credentials before scheduling.** knall and qa-eval both
   need working OpenAI API keys. If the cron fires and auth fails, the test
   fails silently (cron approval mode is `deny`).

2. **The `pipeline-acceptance-gates` and `agent-pipeline-spawning` skills**
   referenced in AGENTS.md don't exist on disk. If the pipeline needs them
   for later stages, they'll need to be built.

3. **Session transcript access.** qa-eval needs to read the session files from
   test runs. The session DB is at `~/.hermes/profiles/<name>/sessions/`.
   The pipeline agent needs to pass session IDs explicitly — can't rely on
   qa-eval discovering them.
