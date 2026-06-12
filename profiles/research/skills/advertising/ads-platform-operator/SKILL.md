---
name: ads-platform-operator
description: >
  Platform-specific paid ads operator skill for Google, Meta, LinkedIn, TikTok, and
  Reddit. Covers launch QA, API/UI workflows, safe write discipline, report pulls,
  platform-native diagnostics, and execution handoffs.
version: 1.0.0
metadata:
  hermes:
    tags: [advertising, operator, google-ads, meta-ads, linkedin-ads, tiktok-ads, reddit-ads, launch-qa]
---

# Ads Platform Operator

Use this skill when the user needs platform-specific execution, QA, exports, campaign setup, account checks, or safe operational recommendations for Google, Meta, LinkedIn, TikTok, or Reddit ads.

This skill does not bypass platform policies, security, CAPTCHAs, account protections, or approvals. It is an operator and QA layer, not a reckless spend machine.

## Universal operating rules

1. Read before writing.
   Pull or inspect the current account/campaign state before proposing changes.

2. Confirm before mutation.
   Any spend-impacting, delivery-impacting, or irreversible action requires explicit confirmation.

3. Post-check every mutation.
   After a confirmed change, verify that the platform state actually changed.

4. Log everything.
   Maintain: timestamp, platform, entity, before, after, rationale, operator, confirmation.

5. Launch paused by default unless the user explicitly confirms live launch.

6. Screenshots or exports beat memory.
   When using UI automation, capture evidence of critical settings.

7. Version and identity matter.
   Record API version, account ID, business manager/customer ID, campaign/ad set/ad group IDs, timezone, currency, and attribution setting for every export or mutation handoff.

8. Policy categories are gates, not footnotes.
   Before drafting or launching in regulated/sensitive areas, check platform special-ad-category, political, health, finance, employment, housing, credit, AI-generated-content, and personalization rules. If policy status is unclear, stop at draft/report mode.

## Universal launch QA checklist

- account/currency/timezone correct
- campaign objective correct
- budget and dates correct
- bid strategy correct
- conversion event correct
- attribution setting known
- UTM parameters present
- final URLs correct and live
- landing page mobile-ready
- audience/geo/language correct
- exclusions/suppression lists applied
- creative approved and matched to campaign
- naming convention followed
- tracking/pixel/CAPI/tag status checked
- frequency/brand safety/placements reviewed
- status intentionally paused/enabled

## Google Ads operator notes

Use for Search, Performance Max, Shopping, Display, YouTube.

Key checks:
- conversion actions and primary/secondary status
- GAQL report scope and monetary micros conversion
- search terms and negative keywords
- Quality Score components where available
- impression share lost to budget/rank
- Smart Bidding learning and conversion volume
- PMax asset groups, listing groups/feed, final URL expansion, brand exclusions if applicable

Safe actions:
- create draft/paused campaigns
- add negatives
- pull reports
- propose budgets/bids
- update paused entities after confirmation

Never:
- enable new ads/campaigns without confirmation
- make broad match expansions without guardrails
- treat PMax as a black box immune to QA

## Meta Ads operator notes

Use for Facebook/Instagram.

Key checks:
- pixel/CAPI health
- event match quality where available
- domain verification
- campaign objective
- learning phase
- budget pacing
- audience overlap
- frequency/fatigue
- breakdown effect
- creative format and placements
- comments/reactions for qualitative signal

Safe actions:
- create campaign/ad set/ad drafts paused
- pull breakdowns
- compile creative fatigue report
- propose consolidation or testing structure

Never:
- over-fragment ad sets without reason
- make demographic claims from tiny samples
- ignore delivery skew or regulated category constraints

## LinkedIn Ads operator notes

Use for B2B, account-based marketing, lead gen, role/company targeting.

Key checks:
- audience size
- company/job/seniority/function filters
- matched audience quality
- lead gen form friction
- Insight Tag/conversions
- CPL to qualified lead / pipeline
- frequency and saturation
- bidding and budget pacing

Safe actions:
- build campaign plans
- audit targeting and forms
- pull performance by audience/campaign/creative
- propose ABM segmentation

Never:
- optimize to cheap leads without quality review
- ignore sales-cycle lag
- benchmark like consumer social

## TikTok Ads operator notes

Use for TikTok discovery, creator-led ads, Spark Ads, UGC-style testing.

Key checks:
- pixel/events and attribution window
- objective and optimization event
- creative approval status
- hook/watch-through/hold metrics
- placement and audience settings
- creative fatigue and concept labels
- landing page mobile speed and TikTok-native message match

Safe actions:
- create creative test matrix
- pull video-level performance
- propose creator briefs and concept rotations
- diagnose hook vs click vs conversion failure

Never:
- recycle polished LinkedIn/Meta copy unchanged
- optimize only on CTR without retention/watch signals
- ignore comment sentiment and creator authenticity

## Reddit Ads operator notes

Use for community/context-based ads, niche audience tests, technical/dev audiences, category research.

Key checks:
- subreddit/community fit
- interest/community targeting choices
- ad copy authenticity
- comments and sentiment
- offer usefulness
- landing page credibility
- frequency and context performance
- brand safety and community sensitivity

Safe actions:
- create Reddit-native post/ad drafts
- map target communities
- propose test cells by community/context
- summarize comment objections for creative iteration

Never:
- astroturf
- fake being a community member
- use glossy corporate copy in skeptical communities
- ignore moderator/community norms

## Output format

For platform tasks:
- Platform and account/campaign scope
- Current state / evidence
- Issues found
- Recommended actions
- Actions requiring confirmation
- QA checklist status
- Post-check plan

## Verification checklist

Before finalizing:
- Did you inspect current state first?
- Did you separate recommendation from mutation?
- Did you request confirmation for writes?
- Did you include TikTok and Reddit platform-native differences?
- Did you propose evidence capture for UI/API actions?
