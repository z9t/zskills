# Marketing Department Profile Buildout Pattern

Use this reference when Marketing is being expanded from a broad `marketing`/`soop-marketing` setup into specialist profiles.

## Durable lesson

Do not jump straight from a department README to creating every specialist profile. Marketing profiles touch live spend, attribution claims, ad platform credentials, customer data, SEO/GEO claims, creative systems, and cross-department handoffs. The safe/capable sequence is staged:

1. Verify current local Hermes profiles under `/Users/max/.hermes/profiles`.
2. Compare actual local profiles with planned department specs under `/Users/max/org/departments/marketing`.
3. Build an alignment pack before profile creation.
4. Include review packets for Eval, Marketing, Dev, Design, Knowledge, Security/macsec, and Ops/SOOP.
5. Only after alignment/review, create or update specialist profiles.

## Typical current/planned split

A common state is:

- Existing local profiles: `soop-marketing`, `marketing`.
- Planned specialists: `search-ads`, `social-ads`, `marketing-analytics`, `seo-tech`, `seo-content`, `geo-aeo`, `content-strategy`, `lifecycle-crm-marketing`, `marketing-ops`.

Always verify live state; do not rely on this list as current truth.

## Alignment pack deliverables

The alignment pack should include:

- source inventory
- current local profile inventory
- intended profile list
- role research summaries for every intended profile
- responsibilities / non-responsibilities per profile
- suggested `profile.yaml` descriptions
- suggested `SOUL.md` drafts
- tags and colours from the shared profile colour config
- profile-to-skill matrix
- missing skills/specs backlog
- review packets for Eval, Marketing, Dev, Design, Knowledge, Security/macsec, Ops/SOOP
- proposed recipients
- open questions for Max
- next-phase profile creation prompt draft
- safety checklist for profile creation

Place durable outputs in `/Users/max/know/org/departments/marketing/...`, not the root hallway.

## Review ownership

- Eval owns claims, measurement, evidence labels, quality, and acceptance gates.
- Dev owns tracking, site/data implementation, technical SEO implementation, analytics plumbing, and platform/tool feasibility.
- Design owns creative systems, visual execution, landing-page design, and creative handoffs.
- Knowledge owns durable source banks, skill extraction, notebooks, profile documentation consistency, and reusable learnings.
- Security/macsec owns credentials, account access, privacy, consent, sensitive targeting, live platform mutation risk, and no-secret-copying review.
- Ops/SOOP owns routing, Kanban ownership, aliases, escalation paths, and local vs remote coordination.

## Kanban dispatch pattern

When Max says there is nothing stopping the next step, act: inspect the board for active/stale cards, then dispatch the staged alignment card if none is running.

Safe card shape:

- assignee: `soop-marketing`
- no forced skills unless availability is verified
- workspace: usually `dir:/Users/max`
- body points to the alignment prompt/context pack
- deliverable path under `/Users/max/know/org/departments/marketing/profile-alignment/`
- explicit non-goals: do not create profiles yet, do not mutate live ad accounts, do not patch live skins, do not copy secrets

## Pitfalls

- Treating Marketing as only ad copy.
- Creating all specialist profiles before role boundaries and skill loadouts are aligned.
- Letting Marketing self-approve measurement/claims; Eval remains independent.
- Adding boilerplate security drag to unrelated Marketing work, while forgetting the genuinely necessary macsec review for credentials, consent, live account mutation, and sensitive targeting.
- Dumping alignment artifacts into `/Users/max/know` root instead of a categorized Marketing folder.
