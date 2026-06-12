---
name: ads-data-model
description: >
  Canonical paid-media data model, naming convention, UTM taxonomy, conversion-event
  map, and reporting normalization skill. Use before cross-platform ads analysis,
  reporting, dashboard design, campaign setup, budget allocation, attribution review,
  or any task combining Google, Meta, LinkedIn, TikTok, Reddit, YouTube, GA4, CRM,
  and sales/pipeline data.
version: 1.0.0
metadata:
  hermes:
    tags: [advertising, data-model, tracking, utm, reporting, attribution, ga4, crm, paid-media]
---

# Ads Data Model

Use this skill whenever the agent needs to structure, normalize, compare, analyze, or report paid-media data across platforms.

This is the Rosetta Stone of the ads stack. Google, Meta, LinkedIn, TikTok, Reddit, GA4, and CRM systems all use different names, attribution windows, IDs, currencies, and conversion semantics. If those are not normalized first, every dashboard and recommendation becomes a booby trap.

## Trigger conditions

Load this skill when the user asks for:
- cross-platform paid media reporting
- ad performance analysis
- budget allocation across channels
- attribution or incrementality review
- campaign naming conventions
- UTM setup
- conversion tracking plans
- GA4 / CRM / ad-platform reconciliation
- dashboards or spreadsheets
- campaign launch setup
- data warehouse / BigQuery / Sheets reporting schemas
- “why don’t platform numbers match?”

## Core principle

Never compare platform metrics until you have normalized:
- date range and timezone
- currency
- attribution window
- conversion event definition
- entity grain
- spend units
- campaign naming
- traffic source taxonomy
- new vs returning customer status when available
- lead quality / revenue / pipeline semantics

## Canonical entity hierarchy

Use this normalized hierarchy:

1. Platform
   Examples: google_ads, meta_ads, linkedin_ads, tiktok_ads, reddit_ads, youtube_ads, microsoft_ads

2. Account
   Platform account or ad account.

3. Campaign
   Budget/objective container. Preserve platform campaign ID and normalized campaign name.

4. Ad group / Ad set
   Google ad_group, Meta adset, LinkedIn campaign group/unit, TikTok ad_group, Reddit ad_group if available.

5. Ad / Creative
   Individual ad entity and/or creative asset.

6. Asset / Placement / Variant
   RSA headline, PMax asset, video, image, copy variant, placement, creator concept, Reddit post title, etc.

7. Conversion event
   Normalized business event mapped from platform/analytics/CRM.

8. Customer / Lead / Opportunity
   Downstream CRM grain when available.

## Canonical fields

Minimum table fields:

- date
- platform
- account_id
- account_name
- campaign_id
- campaign_name
- ad_group_id
- ad_group_name
- ad_id
- ad_name
- creative_id
- creative_name
- objective
- funnel_stage
- audience_name
- geo
- device
- placement
- currency
- spend
- impressions
- reach
- frequency
- clicks
- link_clicks
- landing_page_views
- ctr
- cpc
- cpm
- conversions_platform
- conversion_event_platform
- conversions_normalized
- conversion_event_normalized
- conversion_value_platform
- revenue_normalized
- cpa
- roas
- attribution_window
- source_medium
- campaign_utm
- content_utm
- term_utm
- landing_page_url
- final_url
- experiment_id
- test_cell
- creative_angle
- proof_type
- offer_type
- lifecycle_stage
- created_at
- updated_at
- change_log_id

## Normalized conversion taxonomy

Create a conversion map before analysis.

Suggested normalized events:
- page_view
- landing_page_view
- signup_start
- signup_complete
- lead
- qualified_lead
- meeting_booked
- opportunity_created
- pipeline_created
- purchase
- first_purchase
- subscription_started
- trial_started
- trial_converted
- revenue
- retained_customer

For each event define:
- source system
- platform event name
- normalized event name
- business meaning
- primary/secondary status
- deduplication key
- attribution window
- expected lag
- quality caveats

## UTM taxonomy

Default UTM rules:

utm_source:
- google
- meta
- linkedin
- tiktok
- reddit
- youtube
- microsoft

utm_medium:
- paid_search
- paid_social
- paid_video
- paid_display
- paid_native
- retargeting

utm_campaign:
Use normalized campaign slug:
`platform_objective_geo_audience_offer_funnel_yyyyq#`

Example:
`meta_leads_us_founders_demo_cold_2026q2`

utm_content:
Use creative/test detail:
`angle-format-variant`

Example:
`hidden-cost-ugc-v03`

utm_term:
Use keyword or audience/search intent when relevant.

Rules:
- Never use spaces.
- Lowercase.
- Use hyphens inside components and underscores between major components.
- Preserve original platform IDs separately; do not rely on names as IDs.

## Campaign naming convention

Recommended name format:

`PLATFORM | GEO | FUNNEL | OBJECTIVE | AUDIENCE | OFFER | ANGLE/TEST | YYYY-MM`

Example:
`META | US | COLD | LEAD | FOUNDERS | DEMO | HIDDEN-COST | 2026-06`

For compact systems:
`meta_us_cold_lead_founders_demo_hidden-cost_2026-06`

Required name components:
- platform
- geography
- funnel stage
- objective
- audience
- offer
- test or angle
- launch date/version

## Test cell taxonomy

Every testable item gets:
- experiment_id
- test_cell
- hypothesis
- variable_type
- variable_value
- control_or_variant
- start_date
- planned_end_date
- decision_rule

Variable types:
- creative_angle
- hook
- audience
- offer
- landing_page
- bid_strategy
- budget
- placement
- conversion_event
- funnel_stage

## Platform metric normalization notes

Google:
- Cost is often in micros in API outputs; divide by 1,000,000.
- Distinguish clicks, interactions, conversions, all_conversions, conversion_value.
- Search terms and keywords are separate grains.
- PMax asset reporting can be limited; record unavailable fields explicitly.

Meta:
- Distinguish clicks, link clicks, landing page views, outbound clicks.
- Attribution settings vary; preserve attribution window.
- Breakdown reports may not sum cleanly because of privacy thresholds or estimation.
- Campaign/adset/ad IDs are essential; names change.

LinkedIn:
- Lead gen form submissions are not always qualified leads.
- Preserve company/job/seniority dimensions when available and compliant.
- Downstream CRM matching is essential for B2B quality.

TikTok:
- Preserve video-level metrics: 2s/6s views, average watch time, completion rate, hook/hold proxy metrics when available.
- Creative concept labels are essential because many variants are video-native.

Reddit:
- Preserve community/subreddit/context where available.
- Add qualitative fields for comment sentiment and objection themes when manually reviewed.
- Do not treat Reddit only as a generic paid-social row; community context is part of the ad unit.

## Reconciliation workflow

When platform, GA4, and CRM numbers disagree:

1. Align date range and timezone.
2. Align attribution windows.
3. Check conversion event definitions.
4. Check deduplication and identity stitching.
5. Compare click timestamp vs conversion timestamp reporting.
6. Separate platform-attributed conversions from site-observed conversions.
7. Match UTMs to sessions.
8. Match leads/customers/opportunities downstream.
9. Report differences instead of forcing false equality.

## Data quality checks

Always check:
- missing spend days
- spend with zero impressions
- conversions with zero clicks/impressions
- duplicate campaign names
- entity IDs reused or missing
- currency mismatch
- timezone mismatch
- attribution-window mismatch
- sudden tracking breaks
- impossible CTR/CVR values
- paused campaigns still spending
- UTMs missing or malformed
- landing pages returning errors
- CRM leads missing source fields

## Output format

For data-model tasks, produce:
- canonical schema
- event mapping table
- UTM/naming convention
- platform-specific caveats
- data quality checks
- reconciliation plan
- reporting grain recommendation
- dashboard metric definitions

## Dashboard grain guidance

Daily channel dashboard:
- date x platform x campaign

Optimization dashboard:
- date x platform x campaign x ad_group/adset x ad/creative

Creative testing dashboard:
- date x platform x creative_angle x format x variant

B2B pipeline dashboard:
- lead/opportunity grain joined back to platform/campaign/UTM

Incrementality dashboard:
- geo/audience/time cell grain, not platform-attributed conversion grain

## Verification checklist

Before finalizing:
- Did you define conversion events before interpreting performance?
- Did you preserve original platform IDs?
- Did you normalize currency, timezone, and attribution window?
- Did you separate platform conversions from normalized business conversions?
- Did TikTok preserve video/creative-retention signals?
- Did Reddit preserve community/context and qualitative signals?
- Did you include experiment_id/test_cell fields for testing?
