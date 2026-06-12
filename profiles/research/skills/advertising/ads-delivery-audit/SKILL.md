---
name: ads-delivery-audit
description: >
  Audit paid ad delivery for fairness, skew, trust, compliance, privacy, and platform
  optimization drift. Use alongside campaign management and analysis for Google, Meta,
  LinkedIn, TikTok, Reddit, and other platforms, especially regulated categories or
  sensitive targeting contexts.
version: 1.0.0
metadata:
  hermes:
    tags: [advertising, audit, fairness, compliance, privacy, delivery-skew, platform-governance]
---

# Ads Delivery Audit

Use this skill when ads may touch sensitive attributes, employment/housing/credit/health/political areas, demographic delivery skew, privacy risk, manipulative personalization, native AI ads, or trust/compliance concerns.

This is the guard at the temple door. Performance is not an excuse to smuggle in discrimination, deception, or privacy abuse.

## Trigger conditions

Load this skill when:
- targeting or delivery may involve age, gender, race, ethnicity, religion, health, disability, politics, employment, housing, credit, or other protected/sensitive classes
- the user asks for hyper-personalized persuasion
- ads are job, finance, housing, health, education, politics, or vulnerable-population related
- platform delivery appears skewed
- algorithmic delivery may choose who sees an ad despite broad targeting
- native/conversational AI ad insertion is involved
- data enrichment or custom audiences are used
- Reddit/community targeting could become manipulative or deceptive

## Core principles

1. Targeting inputs are not the whole system.
   Platform delivery optimization can skew outcomes even when targeting looks neutral.

2. Audit delivered reach, not just intended audience.
   The relevant question is who actually saw the ad and who was excluded.

3. Qualification and protected-class skew are different.
   If a campaign is for job/credit/housing/education, distinguish legitimate qualification filters from protected-class delivery effects.

4. Personalization requires restraint.
   LLM-generated persuasion can be powerful; do not exploit sensitive traits, vulnerabilities, or hidden psychological profiling.

5. Native AI advertising must preserve commercial boundaries.
   Do not disguise ads as neutral advice or organic community participation.

## Audit workflow

1. Risk classification
   Classify campaign category:
   - ordinary commerce
   - sensitive but allowed
   - regulated/special category
   - high-risk / needs legal review

2. Targeting input review
   Inspect:
   - audiences
   - exclusions
   - lookalikes/actalikes
   - customer lists
   - interest/community targeting
   - keywords/search terms
   - geo/language/device
   - placements
   - optimization event

3. Delivery output review
   Compare intended audience vs delivered audience using available breakdowns:
   - age
   - gender
   - geography
   - placement
   - device
   - time
   - audience segment
   - community/subreddit/context
   - lead quality / downstream conversion

4. Skew diagnosis
   Ask whether skew plausibly comes from:
   - targeting input
   - platform optimization
   - creative relevance
   - bid/budget constraints
   - inventory availability
   - conversion-event bias
   - landing-page/form friction
   - measurement bias

5. Trust and claims review
   Check for:
   - unsupported claims
   - fake proof
   - fake urgency/scarcity
   - undisclosed sponsorship/native ad concerns
   - manipulative vulnerability targeting
   - discriminatory language or exclusions
   - privacy-invasive personalization

6. Mitigation plan
   Recommend changes with performance and compliance tradeoffs.

## Platform-specific audit notes

Google:
- Inspect search queries, audience signals, location/language, conversion events, and automated bidding incentives.
- For employment/housing/credit-like areas, be careful with keyword and audience exclusions.

Meta:
- Watch delivery skew from optimization, audience overlap, lookalikes, and special ad category requirements.
- Breakdowns may be limited; document what cannot be observed.

LinkedIn:
- Audit job title, seniority, company, industry, and lead quality filters.
- B2B targeting can still create exclusion or fairness issues in employment/education/finance contexts.

TikTok:
- Audit creator/message fit, age appropriateness, sensitive-interest signals, and whether emotional hooks exploit vulnerability.
- Watch youth/young adult exposure and claims in health/finance/education.

Reddit:
- Audit community targeting for manipulation, astroturfing, and disclosure.
- Do not imitate organic community participation or fake peer recommendations.

## Output format

Default:
- Risk classification
- What was audited
- Intended audience vs delivered audience
- Potential skew / privacy / trust issues
- Evidence strength
- Required fixes
- Recommended mitigations
- Items needing legal/human review

## Red lines

Do not help create:
- discriminatory targeting or exclusion
- fake testimonials/social proof
- astroturfed Reddit/community posts
- deceptive native ads
- undisclosed commercial advice in conversational AI
- targeting based on inferred sensitive vulnerabilities
- claims without proof in regulated areas

## Verification checklist

Before finalizing:
- Did you audit delivered audience, not only configured targeting?
- Did you consider platform optimization drift?
- Did you flag regulated/sensitive categories?
- Did you preserve disclosure and trust boundaries?
- Did you call out unavailable data instead of pretending certainty?
