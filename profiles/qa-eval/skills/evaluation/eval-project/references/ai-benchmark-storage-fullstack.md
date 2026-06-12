# AI benchmark storage and full-stack pipeline planning

Use this reference when a QA/eval task is about turning a live-system smoke harness into a credible AI/product benchmark.

## Core distinction

A crash/schema/safety harness is valuable, but it is not a capability benchmark unless it has:
- frozen/replayable inputs
- golden labels
- at least one baseline comparator
- metric definitions that map outputs to labels
- longitudinal regression ledger

Do not claim accuracy, precision, recall, F1, false-positive rate, or false-negative rate from live unlabelled sweeps.

## Prefer full product-path tests

When the user is evaluating a pipeline, test the path users actually care about, not only the easiest component.

Example pattern:

```text
frozen fixture
  -> scanner/detector
  -> scanner output validation
  -> downstream context/generation/transformation layer
  -> downstream schema/source-safety validation
  -> optional handoff/dry-run payload validation
  -> golden-label and baseline scoring
```

Score stages separately so failures are attributable: fixture, scanner, downstream transformer, scorer, environment.

## Corpus tiering

Use large source lists as a candidate universe, not necessarily as frozen corpus.

Recommended tiers:
- candidate universe: all known URLs/labels/provenance, labels only
- pilot: 50 full-stack sites to measure storage, latency, cap-hit rate, scorer behavior
- primary benchmark: ~500 adjudicated sites
- expanded benchmark: ~2,000 sites if label quality and storage support it
- long-tail canary: ~5,000 lean captures or sampled live robustness
- heavy debug subset: 50-100 hard/disagreement sites with richer artifacts

Do not take the first N. Stratify by label confidence, number of technologies, source-list count, technology family, page type, TLD/geography if relevant, and expected difficulty.

## Label confidence

Multi-list or multi-tech appearance is a strong seed signal, not automatically golden truth.

Use explicit confidence levels:
- seed: source list says the tech exists, not reviewed
- verified-positive: reviewed and confirmed present
- adjudicated-golden: two annotations plus conflict resolution
- negative-confirmed: reviewed and expected absent

Only adjudicated-golden rows should feed headline precision/recall/F1.

## Storage planning

Always run disk estimates before capture. Use a capped pilot first.

Rule of thumb for N sites at cap MB/site:

```text
corpus GiB = N * cap_MB / 1024
operating budget GiB = corpus GiB * 2.2
```

Operating budget includes corpus, working copies, run outputs, indexes, reports, failed partial captures, and safety margin.

Reference scenarios:
- 500 sites @ 50 MB cap: ~24 GiB corpus, ~54 GiB ops budget
- 500 sites @ 200 MB cap: ~98 GiB corpus, ~215 GiB ops budget
- 2,000 sites @ 50 MB cap: ~98 GiB corpus, ~215 GiB ops budget
- 2,000 sites @ 200 MB cap: ~391 GiB corpus, ~859 GiB ops budget
- 5,000 sites @ 50 MB cap: ~244 GiB corpus, ~537 GiB ops budget
- 50,000 sites @ 50 MB cap: ~2.4 TiB corpus, ~5.2 TiB ops budget

Even with a large external drive, do not run uncapped crawlers. One pathological site can consume the corpus.

## Capture policy

Capture what the product needs, not the entire web.

Typical include:
- final root HTML after redirects
- status and response headers
- redirect chain
- same-origin JS/CSS linked from root page
- known marker paths used by the product
- HAR/MHTML/screenshot only when browser replay/debugging is part of the benchmark

Typical exclude by default:
- videos
- large images
- fonts unless detection-relevant
- PDFs/documents
- third-party ad/analytics payloads
- authenticated/session-specific content
- crawling beyond root-linked resources unless explicitly allowlisted

Every exclusion should be manifest-recorded with reason: too_large, blocked_type, third_party, over_site_cap, timeout, auth_required, etc.

## Baselines

Minimum credible comparators:
- trivial/static baseline, e.g. regex detector over frozen HTML/headers/assets
- strong-ish baseline, e.g. zero-shot LLM pass on frozen input where cost permits
- previous blessed product version for regression tracking

Report deltas against baselines, not raw scores alone.

## Cadence

Every PR:
- schema/safety checks
- 10-site fixture smoke
- downstream source-safety smoke

Nightly:
- 50-site full-stack benchmark
- compare against last blessed run

Weekly/pre-release:
- 500-site primary benchmark
- baseline comparison
- regression report

Manual/occasional:
- 2,000+ expanded benchmark
- heavy replay subset
- adjudication audit
