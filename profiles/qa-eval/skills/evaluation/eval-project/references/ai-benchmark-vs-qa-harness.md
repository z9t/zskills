# AI benchmark vs operational QA harness

Use this reference when a project evaluation involves model/agent/scanner capability claims, live-domain sweeps, generated artifacts, or evaluation packs.

## Core distinction

An operational QA harness can validate:
- crash/timeout containment
- schema and parse validity
- safety invariants
- source/artifact leakage
- deterministic run reporting
- integration handoff contracts

It cannot, by itself, support claims about:
- accuracy
- false-positive / false-negative rates
- AI capability
- statistically meaningful regression
- comparative quality

If there is no frozen corpus, golden labels, and baseline comparator, call it a QA/smoke harness, not a benchmark.

## Minimum credible benchmark ingredients

BLOCKER: no frozen corpus
- Live domains or mutable external systems are useful for robustness smoke tests, but not reproducible benchmarks.
- Freeze inputs as HTML/assets/headers/redirect metadata and replay them from a local fixture server or equivalent hermetic environment.

BLOCKER: no golden labels
- Without expected outputs, do not report precision, recall, F1, FP/FN, or accuracy.
- Manual spot checks are calibration/adjudication, not primary metrics, unless the sample is statistically justified and annotated with protocol.

BLOCKER: no baselines
- Raw scores have weak meaning without a comparator.
- Add at least one trivial/static baseline and one plausible strong baseline where relevant.

WARNING: no annotation protocol
- Prefer at least two annotators per row plus adjudication.
- Track inter-rater reliability, e.g. Cohen's kappa target >= 0.7 before treating labels as stable.

WARNING: no leakage/surprise split
- Tag common/public examples separately from synthetic, internal, or surprise subsets.
- Report surprise-set results separately when memorization or data leakage is plausible.

WARNING: no longitudinal ledger
- Store run metrics and compare against the last blessed run.
- Report deltas, newly missing expected outputs, newly introduced false positives, latency/cost drift, and confidence calibration drift.

## Recommended milestone ladder

M0: QA harness
- Safety/schema/crash/source-leakage gates pass.
- Claims limited to operational readiness.

M1: benchmark prototype
- 50 frozen examples.
- Labels exist.
- At least one baseline and the candidate system run on identical fixtures.
- Metrics include precision/recall/F1 or task-appropriate equivalents.

M2: annotation protocol
- 150-300 examples.
- Two annotators per row, adjudication, disagreement taxonomy.
- Inter-rater reliability reported.

M3: serious benchmark
- 500-1000 examples or statistically justified sample size.
- Fixed train/dev/test/surprise splits.
- Baseline deltas and regression thresholds.

M4: ongoing eval
- CI smoke subset on every change.
- Nightly/weekly full benchmark.
- Run index and trend report.

## Language guardrail

Use precise names:
- "operational QA harness" for safety/schema/crash/integration checks without labels.
- "live robustness sweep" for mutable real-world input sampling.
- "capability benchmark" only when frozen inputs, golden labels, and baselines exist.
