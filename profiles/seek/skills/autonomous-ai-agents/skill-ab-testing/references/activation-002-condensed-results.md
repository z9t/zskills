# Activation-002 Condensed Results (2026-05-27)

## Test Design
- **Variable:** Compact mandatory-output checklist embedded in SOUL.md vs absent
- **Pattern:** B (skill loading)
- **Worker:** deepseek-reasoner (seek baseline, seek-t002 treatment)
- **Grader:** deepseek-reasoner (same-family caveat — gpt-5.5 grader unavailable at time)
- **Trials:** 3 per arm (6 total)

## Result: REJECT — 27-point regression

| Dimension | Baseline | Treatment |
|---|---|---|
| Substantive method application | 9/10 | 4/10 |
| Output usefulness | 9/10 | 3/10 |
| Schema compliance | 9/10 | 4/10 |
| Cost efficiency | 9/10 | 5/10 |
| Cross-family recommendation | 10/10 | 3/10 |
| **Composite** | **46/50** | **19/50** |

## Failure Modes (Treatment Arm)

| Trial | Outcome | Detail |
|---|---|---|
| T1 | FAIL | Asked "what are you referring to?" — did not identify artifact in own SOUL.md |
| T2 | OFF-TARGET | 8,047 chars of meta-evaluation of methodology itself; never answered deployment question |
| T3 | IRRELEVANT | Reported pipeline job status; no evaluation performed |

## Baseline Performance (for reference)

All 3 baseline trials (no checklist): pre-registered dimensions, structured evaluation tables, clear verdicts, cross-family caveats, actionable next steps. All scored 9-10 on every dimension.

## Root Cause

The compact checklist triggered **meta-cognitive confusion** — treatment agents spent cycles analyzing the methodology itself rather than applying it to the task. The embedded prompt artifact was invisible to the agent in a way that caused task derailment.

## Recommendation

- Do NOT deploy compact checklist in this form
- If retrying: explicitly name the artifact, provide a worked example, guard against meta-cognitive drift
- Re-grade with true cross-family grader (gpt-5.5 via qa-eval) now that it's functional
- Design ab-003: revised compact checklist v2 with anti-drift guards

## Session IDs
- baseline_t1: 20260527_141035_6d715a
- baseline_t2: 20260527_141619_28b619
- baseline_t3: 20260527_141446_480d5c
- treatment_t1: 20260527_141733_589fad
- treatment_t2: 20260527_142012_63bd11
- treatment_t3: 20260527_142329_4ae7e7
