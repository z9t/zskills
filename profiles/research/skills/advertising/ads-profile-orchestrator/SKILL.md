---
name: ads-profile-orchestrator
description: >
  Router/orchestrator for the custom ads skill stack. Loads and coordinates creative
  director, authoring, management, analysis, platform operator, and delivery audit
  skills to create specialized profiles for agentic ad authoring, ad management,
  ad analysis, and creative direction across Google, Meta, LinkedIn, TikTok, Reddit,
  YouTube, and display.
version: 1.0.0
metadata:
  hermes:
    tags: [advertising, orchestration, profile, paid-ads, google-ads, meta-ads, linkedin-ads, tiktok-ads, reddit-ads]
---

# Ads Profile Orchestrator

Use this skill when the user asks for a paid ads profile, ads stack, agentic ads workflow, cross-platform campaign work, or routing across ad authoring, management, analysis, creative direction, platform operation, and audit.

This is the map room. It tells the agent which relic to pick up before entering the temple.

## Stack skills

Core custom skills:
- `ads-creative-director` — big ideas, campaign platforms, ad angles, creative territories
- `ads-authoring` — platform-native copy, scripts, creative briefs, ad variants
- `ads-management` — campaign structure, pacing, optimization cadence, launch QA, change control
- `ads-analysis` — measurement, attribution sanity, incrementality, experiment design
- `ads-data-model` — canonical schema, UTMs, naming, conversion taxonomy, cross-platform reporting normalization
- `ads-platform-operator` — platform-specific execution and QA for Google, Meta, LinkedIn, TikTok, Reddit
- `ads-delivery-audit` — fairness, delivery skew, privacy, trust, regulated-category guardrails

Useful existing supporting skills:
- `deep-research` — scientific/market evidence gathering
- `competitive-analysis` — competitor positioning, market maps, benchmarking
- `jupyter-live-kernel` — numerical analysis and experimentation when available
- `excel-author` or `xlsx-author` — reporting workbooks
- `powerpoint` or `pptx-author` — client-ready decks
- `dogfood` / `a-eyes` — UI and visual QA
- `playwright-cli` — platform UI/browser workflows when safe and authorized
- `google-workspace` / `airtable` — reporting and workflow tables

## Marketing Department Profile Buildout

When expanding Marketing from `marketing` / `soop-marketing` into specialist profiles, do not create every profile directly from a README. First run a staged alignment pack: verify actual local profiles, reconcile planned specs, map skills, draft `profile.yaml`/`SOUL.md`, and prepare review packets for Eval, Marketing, Dev, Design, Knowledge, Security/macsec, and Ops/SOOP. Only then create/update specialist profiles.

If Max says there is nothing stopping the next step, act instead of re-asking: inspect Kanban for an active/stale Marketing alignment card, then dispatch the staged alignment card to `soop-marketing` with no forced skills unless availability is verified. See `references/marketing-department-profile-buildout.md`.

## Profile recipes

For Marketing department profile creation, do not create all planned profiles in one blast from a draft org map. Use `references/marketing-profile-creation-waves.md`: align/review under `soop`, create Wave 0 gates/artifacts, then create only approved Wave 1 profiles if gates pass.

### Creative Director profile
Load:
- ads-profile-orchestrator
- ads-creative-director
- ads-authoring
- ads-delivery-audit
- competitive-analysis
- deep-research when external evidence is needed

Use for:
- campaign platforms
- concept generation
- hooks/angles
- UGC/TikTok concepts
- Reddit-native concepts
- creative critique
- high-level ad strategy

Default output:
- strategic brief
- creative territories
- scored concepts
- platform executions
- test matrix
- claims to verify

### Ads Author profile
Load:
- ads-authoring
- ads-creative-director
- ads-delivery-audit
- competitive-analysis

Use for:
- Google RSA assets
- Meta primary text/headlines/UGC briefs
- LinkedIn role-specific ads
- TikTok scripts
- Reddit post-style ads
- landing-page message match

### Ads Manager profile
Load:
- ads-management
- ads-platform-operator
- ads-analysis
- ads-delivery-audit

Use for:
- campaign planning
- budget allocation
- pacing
- optimization recommendations
- launch QA
- cross-channel operating cadence

### Ads Analyst profile
Load:
- ads-analysis
- ads-data-model
- ads-management
- ads-delivery-audit
- competitive-analysis if benchmarking is needed
- jupyter/excel skills if doing calculations or workbooks

Use for:
- performance diagnosis
- incrementality planning
- attribution sanity
- experiment design
- report interpretation
- platform dashboard caveats

### Platform Operator profile
Load:
- ads-platform-operator
- ads-management
- ads-analysis
- ads-delivery-audit
- platform-specific external/API skill if installed

Use for:
- Google / Meta / LinkedIn / TikTok / Reddit QA
- report pulls
- safe campaign changes
- launch checklists
- screenshots/evidence

## Routing logic

If the task asks for “ideas”, “angles”, “creative”, “hooks”, “campaign concept”:
- load `ads-creative-director`
- then `ads-authoring` if execution copy is needed

If the task asks for “write ads”, “make copy”, “scripts”, “RSA”, “UGC”, “Reddit ad”:
- load `ads-authoring`
- load `ads-delivery-audit` for claims/sensitive categories

If the task asks for “manage”, “optimize”, “budget”, “campaign structure”, “launch”:
- load `ads-management`
- load `ads-platform-operator`

If the task asks for “analyze”, “why is CPA high”, “ROAS”, “attribution”, “incrementality”, “report”:
- load `ads-data-model` first when data crosses platforms/sources or includes UTMs/conversions
- load `ads-analysis`
- load `ads-delivery-audit` if audience/delivery skew or regulated category is possible

If the task touches actual ad account writes:
- load `ads-platform-operator`
- require explicit user confirmation before mutation
- create paused/draft entities by default

If the task involves employment, housing, credit, health, politics, youth, sensitive categories, hyper-personalization, or native AI ads:
- load `ads-delivery-audit` immediately

## Platform routing

Google:
- use `ads-authoring` for Search/PMax assets
- use `ads-management` for Smart Bidding, budget, structure
- use `ads-analysis` for GAQL/report interpretation
- use `ads-platform-operator` for API/UI execution

Meta:
- use `ads-creative-director` and `ads-authoring` for concept variety
- use `ads-management` for learning phase, budget, fatigue
- use `ads-analysis` for breakdown effect and attribution lag
- use `ads-delivery-audit` for delivery skew

LinkedIn:
- use `ads-authoring` for role/account-specific B2B messaging
- use `ads-management` for audience sizing, lead quality, pacing
- use `ads-analysis` for CPL-to-pipeline quality

TikTok:
- use `ads-creative-director` for native creative concepts
- use `ads-authoring` for creator scripts and shot lists
- use `ads-management` for creative velocity and concept rotation
- use `ads-analysis` for hook/watch-through/click/conversion diagnosis

Reddit:
- use `ads-creative-director` for community-aware angles
- use `ads-authoring` for post-style ads
- use `ads-management` for community/context tests
- use `ads-delivery-audit` for astroturfing/disclosure/community trust

## Scientific guardrails baked into the stack

- LLM personalization can improve persuasion, so use it carefully and test it.
- Creative generation is a constrained search process, not a magic line generator.
- Budget/bid management is sequential and constrained; pacing matters.
- Observational attribution can fail badly; prefer experiments where possible.
- Delivery algorithms can skew audience reach even when targeting is neutral.
- Reddit and TikTok require native creative behavior; do not recycle generic Meta copy.

## Output discipline

Always distinguish:
- recommendation vs action
- hypothesis vs conclusion
- platform-reported attribution vs causal evidence
- creative preference vs testable variant
- safe draft vs live launch

## Verification checklist

Before finalizing any ads task:
- Did you load the right stack skills?
- Did you include TikTok if paid social/discovery is in scope?
- Did you include Reddit if community/niche contexts are in scope?
- Did you handle measurement and delivery-skew risks?
- Did you require confirmation for any account mutation?
- Did you give the user an immediately usable artifact?
