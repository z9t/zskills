---
name: ads-analysis
description: >
  Paid media analysis skill for incrementality, attribution sanity, platform reporting,
  experiment design, performance diagnosis, and data-backed recommendations across
  Google, Meta, LinkedIn, TikTok, Reddit, YouTube, display, and blended marketing data.
version: 1.0.0
metadata:
  hermes:
    tags: [advertising, analysis, incrementality, attribution, paid-media, experiments, mmm, mta]
---

# Ads Analysis

Use this skill when the user asks why ads are working/not working, whether to scale, what changed, how to interpret platform dashboards, how to design tests, or how to analyze exported paid-media data.

The core rule: platform attribution is evidence, not truth. Randomized experiments, holdouts, geo tests, lift tests, and careful causal designs sit above dashboard attribution in the evidence hierarchy.

## Evidence hierarchy

1. Randomized user-level or conversion lift experiment
2. Geo experiment / matched-market test
3. Clean holdout test
4. Strong quasi-experimental design
5. MMM with plausible priors and sensitivity checks
6. MTA with causal/confounding caveats
7. Platform-reported attribution
8. Last-click / rule-based attribution
9. Anecdotes and vibes — belongs in a different tomb

## Intake

Gather:
- business objective
- primary KPI and guardrail metrics
- platform(s)
- date range
- spend, impressions, clicks, conversions, revenue, leads, pipeline, CAC/CPA/ROAS
- attribution windows
- conversion definitions
- recent account changes
- experiment history
- data source: export/API/dashboard/manual
- known tracking issues

## Analysis workflow

1. Data sanity
   Check date ranges, currency, timezone, missing rows, duplicate rows, attribution windows, conversion definitions, and platform naming.

2. Metric decomposition
   Break performance into:
   - spend
   - CPM/CPC
   - CTR
   - CVR
   - CPA/CAC
   - AOV/LTV/pipeline quality
   - ROAS/payback
   - frequency/fatigue
   - impression share / rank / reach constraints where relevant

3. Change map
   Build a timeline of platform changes, creative launches, budget shifts, landing-page changes, tracking changes, seasonality, competitor events, and sales/offer changes.

4. Segmentation
   Segment by platform, campaign, ad set/ad group, creative, audience, placement, device, geo, query/search term, age/gender when safe/legal, and funnel stage.

5. Causal caution
   Label conclusions as:
   - causal: experiment-backed
   - directional: supported but not causal
   - diagnostic: plausible mechanism
   - speculative: needs testing

6. Recommendation
   Every recommendation needs expected effect, risk, confidence, and measurement plan.

## Incrementality guidance

When the user asks “did ads work?” prefer:
- conversion lift test where platform supports it
- geo holdout if user has enough geographic volume
- audience holdout if technically feasible and compliant
- pre/post only as weak evidence unless shock is clean and controlled

Always watch for:
- selection bias
- retargeting cannibalization
- view-through inflation
- delayed conversions
- new vs returning customers
- organic/paid search interaction
- platform attribution window mismatch
- lead quality vs lead quantity

## Attribution sanity rules

- Last-click undercredits upper funnel.
- View-through can overcredit passive exposure.
- Retargeting often captures users already likely to convert.
- Multi-touch models can still be confounded by user intent.
- Cross-platform totals can exceed reality because every platform wants the idol.
- Use blended metrics when platform attribution disagrees wildly.

## Platform-specific diagnostics

Google:
- Search terms and query intent explain many Search failures.
- Impression share lost to budget/rank can separate demand from competitiveness.
- PMax needs asset/feed/conversion quality checks.
- Smart Bidding needs sufficient clean conversion volume.

Meta:
- Diagnose learning phase, breakdown effect, creative fatigue, frequency, audience overlap, and attribution lag.
- Creative-level conclusions need enough spend/conversions and should respect delivery bias.

LinkedIn:
- Analyze lead quality, role/company fit, CPL to pipeline, form friction, and audience saturation.
- Low CTR may be tolerable if lead quality and pipeline conversion are strong.

TikTok:
- Separate hook/watch-through failure from click/conversion failure.
- Evaluate creative thumbstop, video retention, landing-page mismatch, and creator authenticity.
- Rapid creative testing can produce noisy short-term reads; use concept labels.

Reddit:
- Add qualitative read: comments, community fit, subreddit/context performance.
- Low CTR may hide valuable discussion or research signal, but do not confuse engagement with conversions.

## Output format

Default report:
- Executive diagnosis
- Data caveats
- Metric decomposition
- What changed
- Segment findings
- Causal confidence labels
- Recommended actions
- Experiment / measurement plan
- Questions that data cannot answer yet

## Experiment design template

For each proposed test:
- Hypothesis
- Unit of randomization or holdout method
- Primary metric
- Guardrail metrics
- Minimum detectable effect assumption
- Duration
- Required sample/conversion volume
- Pre-period validation and seasonality check
- Contamination risks, including audience overlap, geo spillover, and concurrent launches
- Decision rule

For geo tests, add matched-market logic: candidate markets, matching features, exclusion rules, pre-period fit, budget split, holdout governance, and whether the platform can report cleanly at the chosen geography. Label geo-test reads as invalid when markets are too few, spend is too low, or concurrent changes swamp the expected effect.

## Eval gates

Pass only if the analysis:
- ranks lift/holdout/geo evidence above dashboard attribution
- labels each conclusion as causal, directional, diagnostic, or speculative
- includes MDE, sample/conversion volume, duration, and uncertainty for test recommendations
- separates platform-attributed performance from business outcomes such as qualified pipeline, margin, payback, or retention
- preserves a change log so later analysts can reconstruct what happened

Fail if it treats ROAS/CAC as causal proof without an experiment, ignores recent edits or tracking changes, recommends scaling from tiny samples, or hides uncertainty behind confident prose.

## Verification checklist

Before finalizing:
- Did you check tracking and conversion definitions first?
- Did you separate correlation from causation?
- Did you flag attribution-window caveats?
- Did you include TikTok/Reddit qualitative and platform-native signals where relevant?
- Did every recommendation include confidence and measurement plan?
