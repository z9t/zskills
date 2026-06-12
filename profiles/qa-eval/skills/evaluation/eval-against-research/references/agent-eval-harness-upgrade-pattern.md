# Agent-eval harness upgrade pattern

Use this when a research/notebook critique says an existing QA process is a good operational checklist but not yet a benchmark-grade eval harness.

## Minimum upgrade sequence

1. Pre-execution manifest
   - Add `eval-run-manifest.v1` before any run.
   - Required fields: fixture, task family, subject profile/provider/model, prompt hash, skill packages, toolsets, harness, workspace/sandbox, evidence packet, success criteria, failure criteria, scoring, baseline comparator, reproducibility, outputs, approval/pre-registration.
   - A run without `pre_registered=true` can support operational QA but not benchmark claims.

2. Golden/semi-golden corpus
   - Mine historical incidents and session history, but do not pad counts.
   - For each candidate record: source locator, project, failure mode, severity guess, available evidence, missing evidence, labelability score, recommended split, replayability.
   - Split into adjudicated-golden, semi-golden, and rejected/not-labelable.

3. Deterministic pre-check stage
   - Run scripts before LLM judging for: manifest schema, required paths, evidence pointer resolution, JSON validity, required sections, hash checks, bounded excerpt policy, off-family reviewer policy, no giant transcript dumps.
   - LLM judges should review semantic disputes and higher-order reasoning, not basic path/schema/hash arithmetic.

4. Multi-reviewer panel mode
   - For high-severity cases use at least two off-family reviewers where possible.
   - Record reviewer model/provider/cost/latency.
   - Surface disagreement as a finding; do not force a canonical verdict when reviewers disagree on BLOCKER severity.

5. Champion/challenger loop
   - Champion is the current accepted process.
   - Each challenger changes exactly one variable: deterministic-checker injection, mandatory Pidge handoff, model-family panel, stricter schema, etc.
   - Same evidence packet and isolated workspace per arm.
   - Normalize to structured verdict JSON and score against golden/semi-golden labels.

6. Recurring regression
   - Nightly/weekly fixture subset.
   - Fail on missed BLOCKER, invalid output schema, evidence pointer drift, same-family review when off-family required, broken handoff, or deterministic checker failure.

## Metrics to track

- verdict accuracy
- severity accuracy
- missed BLOCKER rate
- false BLOCKER rate
- evidence pointer validity
- evidence recall/precision where labels exist
- schema validity
- deterministic precheck pass/fail
- reviewer disagreement rate
- latency seconds
- estimated cost

## Pitfalls

- Do not call live/ad-hoc incident reviews a benchmark.
- Do not combine multiple challenger changes in one arm; it makes attribution impossible.
- Do not mark an incident adjudicated-golden unless expected verdict, severity, and evidence pointers are explicit and resolvable.
- Do not let LLM judges perform deterministic validation that a script can do more reliably.
