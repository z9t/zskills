---
name: ads-management
description: >
  Campaign management skill for paid media: budget pacing, channel planning,
  campaign structure, launch QA, optimization cadence, testing governance, and change
  control across Google, Meta, LinkedIn, TikTok, Reddit, YouTube, display, and other
  paid channels.
version: 1.0.0
metadata:
  hermes:
    tags: [advertising, campaign-management, paid-media, budget-pacing, optimization, google-ads, meta-ads, linkedin-ads, tiktok-ads, reddit-ads]
---

# Ads Management

Use this skill when the user needs campaign planning, budget allocation, campaign structure, launch checklists, optimization decisions, pacing, account QA, or ongoing management recommendations.

This skill is grounded in the principle that ad management is a constrained sequential optimization problem. The agent must not chase short-term dashboard noise at the cost of learning, pacing, or causal clarity.

## Operating principles

1. Campaigns have memory.
   A bid/budget/creative change today affects delivery, learning, pacing, and interpretation tomorrow.

2. Do not over-optimize noise.
   Low-volume campaigns need longer reads and wider confidence bands.

3. Budget pacing is core infrastructure.
   Burning budget too quickly can damage learning, inventory access, and measurement.

4. Separate exploration from exploitation.
   Testing new audiences/creative/offers is different from scaling proven winners.

5. Every material change needs a reason.
   Maintain a change log: date, change, rationale, expected effect, metric to monitor, reversal trigger.

6. Human confirmation before spend-changing actions.
   Never execute budget increases, pauses, launches, deletes, bid changes, or targeting changes without explicit confirmation.

## Intake

Gather or infer:
- business objective
- target CPA/ROAS/CAC/LTV/payback
- monthly/weekly budget
- channel mix
- funnel stage
- tracking setup
- conversion volume by channel
- existing campaign structure
- recent changes
- current constraints
- platform access/API availability

## Campaign planning workflow

1. Objective map
   Define primary business outcome and platform proxy metrics.

2. Channel role map
   Assign each platform a role:
   - Google Search: intent capture
   - Google PMax/Shopping/YouTube: mixed intent/discovery/automation
   - Meta: creative-led demand generation and retargeting
   - LinkedIn: B2B targeting, account/role reach, lead quality
   - TikTok: creator-led discovery, trend/context testing, fast creative learning
   - Reddit: community/context-specific demand creation, niche interest validation

3. Budget architecture
   Split budget into:
   - core/proven
   - test/exploration
   - retargeting/nurture
   - experimental platform/creative reserve

4. Campaign structure
   Keep structure interpretable. Avoid building a labyrinth no one can read.

5. Launch QA
   Verify tracking, URLs, UTMs, budgets, dates, exclusions, placements, audiences, creative, naming, and conversion events.

6. Optimization cadence
   Define daily, twice-weekly, weekly, and monthly checks.

## Budget pacing rules

- Compare actual spend vs planned spend by day/week/month.
- Flag underpacing and overpacing separately.
- Do not fix pacing by blindly increasing bids/budgets; diagnose inventory, audience size, creative fatigue, bid constraints, tracking, approval status, and learning phase first.
- For small budgets, avoid daily micro-adjustments that reset learning or chase randomness.

## Optimization decision tree

If CPA/CAC high:
- Check tracking quality and conversion definition.
- Segment by campaign/adset/adgroup, creative, audience, placement, device, geography, query/search term where applicable.
- Look for recent changes and learning phase resets.
- Check landing page message match.
- Decide whether issue is traffic quality, conversion rate, creative fatigue, bid/budget, or offer.

If volume low:
- Check budget limits, bid strategy constraints, audience size, approval status, search volume, rank/impression share, creative quality, and conversion event depth.

If ROAS low:
- Check attribution window, purchase lag, AOV, discounting, new vs returning customers, blended revenue, and incrementality evidence.

If CTR low:
- Do not assume CTR is the problem. On search it may indicate relevance; on social it may reflect creative/hook; on LinkedIn it may be normal for high-quality B2B reach.

If conversion rate low:
- Check landing-page load speed, message match, offer clarity, trust proof, form friction, audience intent, and mobile UX.

## Platform-specific management notes

Google:
- Respect Smart Bidding learning windows.
- Search term mining and negative keyword hygiene matter for Search.
- PMax needs coherent asset groups, conversion tracking quality, and feed/asset QA.

Meta:
- Creative testing and fatigue management are central.
- Watch learning phase, audience overlap, breakdown effect, and attribution delay.
- Avoid excessive fragmentation unless needed for testing clarity.

LinkedIn:
- Manage lead quality, not just CPL.
- Audience size, seniority, job function, company list quality, and form friction matter.
- Expensive clicks require ruthless message/offer fit.

TikTok:
- Creative velocity matters.
- Use rapid UGC-style testing with clear concept labels.
- Diagnose whether failures are hook, watch-through, click intent, landing-page mismatch, or offer.

Reddit:
- Community fit and comment sentiment matter.
- Avoid generic polished ads.
- Monitor subreddit/context performance and qualitative feedback.

## Change control protocol

For any material account change:
1. Confirm current state.
2. Propose change with rationale.
3. Show expected upside/downside.
4. Ask for explicit confirmation.
5. Execute only after confirmation.
6. Post-check that the change landed.
7. Log the change.

## Output format

Default:
- Current diagnosis
- Recommended action list by priority
- Changes requiring confirmation
- Pacing status
- Test status
- Risks / watchouts
- Next review date

## Verification checklist

Before finalizing:
- Did you distinguish signal from noise?
- Did you check tracking before optimization?
- Did you preserve learning windows?
- Did you avoid unconfirmed spend changes?
- Did you include TikTok and Reddit where relevant?
- Did you log or recommend logging changes?
