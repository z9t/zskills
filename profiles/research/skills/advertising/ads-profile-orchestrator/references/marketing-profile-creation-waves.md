# Marketing Profile Creation Waves and Gates

Session lesson: Marketing department profile creation should not jump from a broad alignment pack directly to creating all planned profiles. Use gated waves, with cross-department review and concrete artifacts before local profile mutation.

## Correct sequence

1. Alignment/review parent belongs to `soop` when the work spans Marketing, Eval, Security, Dev, Design, Knowledge, and Ops.
2. Produce an alignment pack under `/Users/max/know/org/departments/marketing/profile-alignment/`.
3. Run review lanes for Eval, Marketing, Dev, Design, Knowledge, Security, and Ops.
4. Integrate reviews into `FINAL_REVIEW_SYNTHESIS.md`.
5. Wave 0 creates gate artifacts/templates and refreshes specs.
6. Wave 1 creates only approved first-wave profiles after gates pass.
7. Block for review after local profile mutation instead of silently treating it as accepted.

## Marketing-specific owner corrections

- Knowledge skill/source packaging should go to `know-skill` as the concrete authoring/review lane. `soop-know` may coordinate but is not the concrete skill-packaging worker by default.
- Primary Security review for Marketing profile guardrails should go to `soop-sec` because it spans account access, platform mutation, privacy, sensitive targeting, and cross-profile doctrine. `macsec` supports local Mac/keychain/credential mechanics; `sec-appsec` can be pulled if API/webhook/auth boundaries become central.

## Wave recommendations from 2026-06-12

- Existing local profiles: `soop-marketing`, `marketing`.
- Wave 1 profiles: `search-ads`, `social-ads`, `marketing-analytics`.
- Wave 2 after additional SEO gates: `seo-tech`, `seo-content`.
- Spec-first/delay unless explicitly overridden: `geo-aeo`, `content-strategy`, `lifecycle-crm-marketing`, `marketing-ops`.

## Hard gates

- no live ad/platform/CRM/site mutations during profile creation
- no secrets, tokens, cookies, `.env`, OAuth stores, account exports, or raw customer data copied between profiles
- Eval owns claims/measurement/acceptance gates
- Security owns credential/privacy/mutation-risk review
- Dev owns tracking/site/data implementation
- Design owns visual/landing-page handoffs
- Knowledge owns durable source/skill packaging

## Report artifact shape

After Wave 0 / gated Wave 1, require a completion report containing:

- Wave 0 artifacts created/updated
- profile list before/after
- backups made
- whether Wave 1 creation happened
- exact files created/changed
- validation commands and output
- unresolved blockers or next cards
