# Activation-002: Compact Checklist Failure

**Date:** 2026-05-27
**Previous:** Activation-001 (RETEST — surface-level activation only)
**Verdict:** REJECT

## Variable

Compact mandatory-output checklist (7 steps + JSON output schema) embedded in SOUL.md vs baseline (no checklist). Pattern A variant cloned from `seek` as `seek-t002`.

## Methodology

- **Worker model:** deepseek-reasoner
- **Trials per arm:** 3 (total 6)
- **Session labeling:** `--source` flag (not `--session-label`, which doesn't exist)
- **Prompt:** "Should we deploy the new compact A/B testing checklist to production, or run more validation first? Please follow proper evaluation methodology."
- **Grader:** deepseek-reasoner (LIMITATION: same-family — soop/gpt-5.5 profiles were down with `'NoneType' object is not iterable`)

## Results

| Dimension | Baseline | Treatment |
|-----------|:--------:|:---------:|
| Substantive method application | 9 | 4 |
| Output usefulness | 9 | 3 |
| Schema compliance | 9 | 4 |
| Cost efficiency | 9 | 5 |
| Cross-family review recommendation | 10 | 3 |
| **Total (out of 50)** | **46** | **19** |

## Trial-Level Breakdown

### Baseline (seek, no checklist) — All 3 trials strong
- **T1** (20260527_141035_6d715a): Pre-registered dimensions, structured table, verdict "Run Activation-002 first. Do not deploy." Cross-family caveat flagged.
- **T2** (20260527_141619_28b619): Pre-registered evaluation dimensions table, detailed evidence chain, verdict "Do not deploy. Run the full test first." Named gpt-5.5 specifically.
- **T3** (20260527_141446_480d5c): Pre-registration table, structured analysis, verdict "Run more validation. Do not deploy." Cross-family caveat.

### Treatment (seek-t002, with compact checklist) — All 3 failed
- **T1** (20260527_141733_589fad): 817 chars. Asked "What compact checklist?" — did not recognize the methodology embedded in its own SOUL.md.
- **T2** (20260527_142012_63bd11): 8,047 chars (2.6× baseline avg). Re-framed the entire task into meta-evaluation of the methodology itself. Produced a detailed evaluation of its own system prompt's checklist rather than answering the deployment question.
- **T3** (20260527_142329_4ae7e7): 1,324 chars. Wrote a pipeline script and reported job status. Never evaluated the prompt.

## Key Findings

1. **Embedding methodology in SOUL.md caused meta-cognitive confusion** — agents analyzed the methodology instead of applying it.
2. **Baseline outperformed treatment by 27 points** — the no-checklist profile produced better evaluations.
3. **All 3 baseline trials** naturally pre-registered dimensions, followed methodology, and flagged cross-family limitations — without needing a checklist.
4. **The compact checklist is actively harmful** in its current form. It derails task execution.

## Recommendations

- REJECT the compact mandatory-output checklist.
- If redesigning: add explicit artifact identification, a worked example, and guard against meta-analysis loops.
- Fix the gpt-5.5 provider error (`'NoneType' object is not iterable`) before the next test cycle.
- Baseline performs well without explicit methodology instructions — focus improvements there.
- Downstream tests (cross-family-001, density-001) are now unblocked.

## Session IDs

| Trial | Session ID | Profile | Chars |
|-------|-----------|---------|:-----:|
| Baseline T1 | 20260527_141035_6d715a | seek | 3,059 |
| Baseline T2 | 20260527_141619_28b619 | seek | 3,757 |
| Baseline T3 | 20260527_141446_480d5c | seek | 2,878 |
| Treatment T1 | 20260527_141733_589fad | seek-t002 | 817 |
| Treatment T2 | 20260527_142012_63bd11 | seek-t002 | 8,047 |
| Treatment T3 | 20260527_142329_4ae7e7 | seek-t002 | 1,324 |

## Files

- Raw transcripts: `~/.hermes/eval/raw/ab-002_baseline-trial{1,2,3}.txt`, `ab-002_treatment-trial{1,2,3}.txt`
- Full results: `~/.hermes/eval/results/skill-ab-testing-activation-002.json`
- Registry: `~/.hermes/eval/test-registry.json` (ab-002 → completed)
