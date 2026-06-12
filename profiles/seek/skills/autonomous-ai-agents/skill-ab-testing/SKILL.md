---
name: skill-ab-testing
description: Validate that a new skill, rule, or AGENTS.md edit actually shifts agent behavior. Distilled from empirical A/B testing methodology.
version: 1.0.0
platforms: [linux, macos]
metadata:
  hermes:
    tags: [evaluation, testing, quality, meta]
    related_skills: [agent-usage-audit, prompt-distillation]
---

# Skill A/B Testing

## The core rule

**Vary one thing. Identical setup otherwise. Cross-family review.**

The model that grades the result must be from a *different model family* than
the model that produced the work. Self-review is worthless — every model thinks
its own output is fine. Cross-family review is the only signal.

## When to use

- Before deploying any new AGENTS.md rule, skill, or behavior gate
- When testing whether a prompt change actually improves quality
- After distilling prompts — validate the new modules work
- When a profile is behaving poorly and you want to test a fix
- Before promoting a "v2" skill to replace a "v1"

## Test design patterns

### Pattern A: SOUL.md phrasing

Test whether different phrasings of the same instruction produce different behavior.

**Setup:**
- Clone the target profile: `hermes profile create <name>-variant --clone --clone-from <name>`
- Change ONE paragraph in the variant's SOUL.md
- Both profiles get the same task, same model

**Measure:**
- Task completion rate
- Error/hallucination rate
- Tool call efficiency (fewer calls = better, if same quality)
- Output quality score (cross-family grade)

### Pattern B: Skill loading

Test whether loading a specific skill improves outcomes.

**Setup:**
- Same profile, same model, same task
- Run A: without the skill
- Run B: with the skill loaded
- Minimum 3 runs each to average out variance

**Measure:**
- Correctness score
- Time-to-completion
- Hallucination rate
- Whether the skill's guidance was actually followed (trace tool calls)

### Pattern C: Model comparison

Test which model performs best for a specific profile × task combination.

**Setup:**
- Same profile, same task
- Run across 2-3 candidate models
- Minimum 3 runs per model

**Measure:**
- Quality score (cross-family grade)
- Cost per task
- Latency
- Consistency (variance across runs)

### Pattern D: Prompt module effectiveness

Test whether a prompt-distillation module actually changes behavior.

**Setup:**
- Same profile, same model, same task
- Run A: base SOUL.md only
- Run B: base SOUL.md + prompt module injected
- The module is ONE specific behavior (e.g., adversarial review, structured output)

**Measure:**
- Whether the behavior manifested (binary: yes/no per run)
- Task quality difference
- Side effects (did the module cause over-correction?)

## The evaluation pipeline

```
Test execution → qa-eval grades → knall integrates → soop approves
```

### Stage 1: Test execution
A cron job spawns 2-4 profile variants to perform identical tasks.
Session transcripts are saved for later audit.

### Stage 2: QA evaluation (qa-eval profile)
qa-eval scans session files, checks for:
- Correctness: did it do what was asked
- Completeness: anything missing
- Hallucination: invented facts, cases, APIs
- Edge cases: failure handling
- Regression: anything break
- Quality: is the output actually good

Output: structured findings with BLOCKER/WARNING/NOTE severity.

### Stage 3: Knowledge integration (knall profile)
knall reads qa-eval findings and:
- Checks against prior eval runs (trend analysis)
- Searches for relevant sci-papers (arXiv, semantic scholar)
- Integrates into knowledgebase
- Provides actionable recommendations

### Stage 4: Orchestrator approval (soop profile)
soop considers all data and:
- Approves/rejects recommendations
- Decides what to test next cycle
- Routes approved changes to builder for implementation

## Running a test

### Quick ad-hoc test (manual)

```bash
# Clone profile for variant
hermes profile create <profile>-variant --clone --clone-from <profile>

# Edit SOUL.md for the variant (modify ONE paragraph)
# Use the `patch` tool for targeted replacement

# Run same task on both (label sessions with --source for later retrieval)
hermes -p <profile> chat -q "<identical task prompt>" --source "baseline-<testid>" -Q
hermes -p <profile>-variant chat -q "<identical task prompt>" --source "treatment-<testid>" -Q

# Grade with cross-family model
hermes -p qa-eval chat -q "grade these two sessions for the skill-ab-test, sessions: baseline, treatment" -Q
```

Note: `--session-label` does NOT exist in this Hermes version. Use `--source <label>` instead.
Use `-Q` (quiet mode) to suppress banner and spinner — critical for programmatic/cron use.
The `-q` flag is the query itself, `-Q` is quiet mode. Different flags.

### Scheduled pipeline (cron)

The pipeline is driven by `scripts/skill-ab-pipeline.py` in the skill directory.
Schedule it:

```bash
hermes cron create \
  --name "skill-ab-weekly" \
  --schedule "0 9 * * 1" \
  --prompt "Run the full skill A/B test pipeline: execute tests, qa-eval review, knall integration, soop approval. Load skill-ab-testing first." \
  --skills skill-ab-testing \
  --deliver telegram
```

## Test registry

Maintain a test registry at `~/.hermes/eval/test-registry.json`:

```json
{
  "tests": [
    {
      "id": "ab-001",
      "name": "builder SOUL adversarial phrasing",
      "pattern": "A",
      "profiles": ["builder", "builder-adversarial"],
      "task": "implement a rate limiter in Python with tests",
      "model": "deepseek-v4-pro",
      "grader_model": "gpt-5.5",
      "runs_per_variant": 3,
      "created": "2026-05-20",
      "status": "pending"
    }
  ]
}
```

## Pitfalls

- **Same-family grading is noise.** If builder uses DeepSeek and qa-eval uses DeepSeek, the grade is worthless. Always cross families.
- **One run isn't enough.** LLM output is stochastic. Minimum 3 runs per variant to average out variance.
- **Don't change multiple things.** If you edit SOUL.md AND switch models AND change the task, you've learned nothing. One variable.
- **The task must be identical.** Same prompt, same context, same workspace. Everything except the thing you're testing.
- **Session transcripts are the evidence.** Never grade from memory or summary. Always work from the actual session files.
### Cross-profile session export

When running trials across different profiles (e.g., control on `seek`, treatment on `seek-t002`), each profile has its own SQLite session store. Use `-p <profile>` to export sessions from a non-default profile:

```bash
hermes -p seek-t002 sessions export --session-id <id> /tmp/treatment-trial.txt
```

Without `-p <profile>`, `hermes sessions export` reads only the current/default profile's session store.

### Known failure patterns (from Activation-001, 2026-05-25)

- **Surface-level activation without compliance.** The skill itself was the variable under test. Treatment agents name-dropped "skill-ab-testing" but did not substantively apply isolated workspaces, pre-registered dimensions, cross-family review, or cost tracking. Counting "it named the skill" as a passing result is wrong — naming without applying is a failure condition.
- **Treatment hallucinates injected context.** When methodology is added to the prompt, agents may misattribute it: "You're referencing X" when the user never did. Mitigate by prefixing with: `Reference methodology (internal context): ---[content]---`.
- **Unregistered local skills rejected by `--skills`.** A SKILL.md in the profile's skills directory isn't loadable via `--skills` unless registered via `hermes skills install`. Workaround: inject skill content into the treatment arm's prompt directly.
- **SOUL.md-embedded methodology can trigger meta-cognitive confusion.** Activation-002 (2026-05-27) tested embedding a compact mandatory-output checklist directly in the treatment profile's SOUL.md. This backfired: treatment agents either (a) failed to recognize the embedded artifact and asked for clarification, (b) re-framed the task into meta-evaluation of the methodology itself, or (c) reported pipeline status instead of evaluating. Baseline agents without the checklist performed significantly better (46/50 vs 19/50). The checklist derailed task execution by triggering analysis loops about methodology rather than application of it. If embedding methodology in SOUL.md, include explicit artifact identification and guard against meta-cognitive drift.
- **Cross-family grader may be unavailable.** All gpt-5.5 profiles (soop, qa-eval, builder, default) failed with `'NoneType' object is not iterable` on 2026-05-27, blocking the 4-stage pipeline at stage 2. As of 2026-06-01, qa-eval and soop (gpt-5.5 via OpenAI) are functional again — the 2026-05-27 outage was transient. However, **knall** remains broken for a different reason: its config uses `openai-codex` provider (base_url: `https://chatgpt.com/backend-api/codex`) with missing `access_token`, not the standard `openai` provider. When this happens, the cron agent may have to skip Stage 3 (knowledge integration) or perform same-family grading as a directional fallback (with explicit caveat). Create a ticket to fix the provider before the next cycle.
- **Ambiguous skill name in multi-copy setups.** If the same SKILL.md exists in both the profile's skills directory AND in a synced location (e.g., `~/.hermes/skills-synced/`), `skill_view('skill-ab-testing')` will refuse with "Ambiguous skill name" and demand the full categorized path. Agents in cron jobs calling bare `skill-ab-testing` will hit this. Mitigation: use the full path (`autonomous-ai-agents/skill-ab-testing`) or prune the duplicate.
- **Cron job path must match skill directory layout.** The pipeline script lives at `skills/autonomous-ai-agents/skill-ab-testing/scripts/skill-ab-pipeline.py`, not `scripts/autonomous-ai-agents/...`. Cron jobs referencing the wrong path prefix will fail with "Script not found". Verify: `ls ~/.hermes/profiles/seek/skills/autonomous-ai-agents/skill-ab-testing/scripts/skill-ab-pipeline.py`.

## References

- `references/test-design-library.md` — catalog of specific test designs
- `references/eval-criteria.md` — detailed grading rubric used by qa-eval
- `references/pipeline-build-20260520.md` — architecture decisions from the initial pipeline build session
- `references/activation-001-meta-test.md` — worked example: meta-test where the skill itself was the variable under test (revealed surface-level activation without compliance)
- `references/activation-002-compact-checklist-failure.md` — worked example: embedding methodology in SOUL.md caused a 27-point regression (meta-cognitive confusion)
- `references/activation-002-condensed-results.md` — condensed composite scores, failure modes per trial, and root-cause analysis from ab-002 (for trend-analysis ingestion by knall)
- `references/academic-backing.md` — arXiv papers supporting the methodology (Agent-as-a-Judge, Pass^k, bootstrap resampling, multi-agent evaluation)
- `scripts/skill-ab-pipeline.py` — the pipeline driver script
