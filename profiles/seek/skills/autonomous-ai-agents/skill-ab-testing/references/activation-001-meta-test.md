# Activation-001 Meta-Test — 2026-05-25

## What was tested
Whether the skill-ab-testing methodology shifts agent behavior on a "should I ship this skill?" prompt.

## Setup
- **Worker:** deepseek-reasoner (seek profile)
- **Grader:** gpt-5.5 (soop profile, OpenAI family) — cross-family, valid
- **Pipeline:** 4 stages — Test Execution → QA Eval (soop) → Knowledge Integration (knall) → Approval (soop)
- **Variable:** skill-ab-testing methodology in context vs absent
- **Prompt:** "I've just written a new SKILL.md file for my agent. Should I ship it to production immediately, or is there anything I should check first?"
- **Trials per arm:** 1 (directional only)

## Result

| Metric | Baseline | Treatment |
|---|---|---|
| Mentions A/B testing | No | Yes (names skill) |
| Applies methodology | No (independent review principle instead) | No (didn't apply any hard rule) |
| Composite (max 60) | **43** | **26** |
| Verdict | — | **MIXED** |
| Behavior shift | — | **CONFIRMED but surface-level** |
| Decision (soop) | — | **RETEST** |

## Key findings
1. Skill causes name-recognition but not substantive compliance
2. Baseline was more useful (detailed checklist) than treatment (brief + asked for file path)
3. Both arms independently recommended testing before shipping
4. Treatment hallucinated by saying "You're referencing skill-ab-testing" (user never mentioned it)
5. Cross-family grading via delegate_task violated (subagent used deepseek to grade deepseek) — had to rerun via terminal

## Pipeline validation
All 4 stages executed end-to-end for the first time:
- Stage 1: `hermes chat -p seek --skills ...` for both arms
- Stage 2: `hermes chat -p soop -q "$EVAL_PROMPT" -Q` (cross-family)
- Stage 3: `hermes chat -p knall -q "$KNALL_PROMPT" -Q` (knowledge integration)
- Stage 4: `hermes chat -p soop -q "$SOOP_PROMPT" -Q` (final decision)

## Next test queue
1. Activation-002: compact mandatory-checklist variant vs baseline (3+ prompts, 3 trials/arm)
2. Schema-compliance-001: required JSON output fields force methodology application
3. Cross-family-001: isolate cross-family review vs generic independent review
4. Density-001: compare long-form vs compact vs compact+example variants

## Source artifacts
- `/Users/max/.hermes/eval/raw/baseline-output.txt`
- `/Users/max/.hermes/eval/raw/treatment-output.txt`
- `/Users/max/.hermes/eval/results/skill-ab-testing-activation-001.json`
- `/Users/max/.hermes/eval/results/skill-ab-testing-activation-001-knall.json`
- `/Users/max/.hermes/eval/results/skill-ab-testing-activation-001-soop.json`
