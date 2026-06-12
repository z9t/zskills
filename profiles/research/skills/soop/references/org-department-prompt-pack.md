# SOOP Org / Department Prompt Pack

Session-derived reference for future SOOP organisation work.

## Core doctrine

SOOP is a local-first assistant operating system with a low-friction front door and a capable back office.

Front door:
- Reminders
- email forwarding
- SOOPBar menu icon
- simple web/client pages
- natural-language tasks

Back office:
- sooper / department soops
- boops and scripts
- local lightweight models where sufficient
- specialist Hermes profiles/agents when needed
- frontier models only for high-judgment/specialist work
- Eval gates
- Knowledge capture

Normal users, especially older/non-technical users, should not need to understand departments, agents, queues, packets, or boops.

## Current org map

Org documentation lives at:

- `/Users/max/org/README.md`
- `/Users/max/org/shared/ORG_DOCTRINE.md`
- `/Users/max/org/shared/GLOSSARY.md`
- `/Users/max/org/shared/INTERFACES.md`
- `/Users/max/org/departments/README.md`
- `/Users/max/org/departments/PROFILE_SKILL_MATRIX.md`

SOOP delegation prompts live at:

- `/Users/max/org/departments/ops/profiles/soop/prompts/README.md`
- Start with: `/Users/max/org/departments/ops/profiles/soop/prompts/soop-master-org-delegation.md`

## Department model

Current departments:
- Ops: flow, routing, cadence, escalation, supervision.
- Knowledge: truth, research, source curation, documentation, memory, reusable skills.
- Evaluation: independent quality authority, QA, evidence checks, benchmarks, red-team, acceptance gates.
- Marketing: demand, positioning, ads, SEO/GEO/AEO, content, analytics.
- Design: UX, interaction, visual systems, web/app/product design, AI product UX.
- Dev: requirements, architecture, implementation, tests, frontend/mobile/backend, shipping.
- Sales: CRM, lead qualification, proposals, closing support, customer handoff.
- Security: credentials, auth boundaries, security review, safe operations.

Evaluation is horizontal. QA belongs institutionally under Evaluation, while departments perform local self-checks.

## Taxonomy

- `soop` = supervisor/sup.
- `sooper` = cross-department or department-level coordinator/router.
- `boop` = deterministic script, skill, tool, or small executable unit.
- `booper` = wrapper/operator around a family of boops or semi-deterministic tool shell.
- Retired/archive = inactive/dropped/no-longer-routed work. The user has fallen out of love with the word `doop`; preserve the function, not necessarily the word.

## Existing prompt pack

Prompts created under `/Users/max/org/departments/ops/profiles/soop/prompts/`:

- `soop-master-org-delegation.md`
- `builder-soop-repo-cleanup.md`
- `qa-eval-cleanup-review.md`
- `know-skill-preserve-soop-learnings.md`
- `know-skill-org-profile-curation.md`
- `marketing-department-buildout.md`
- `research-marketing-evidence.md`
- `know-skill-marketing-skills.md`
- `qa-eval-marketing-review.md`
- `designer-department-buildout.md`
- `architect-soop-runtime-independence.md`
- `swiftui-soopbar-frontdoor.md`
- `macsec-runtime-security-review.md`
- `qa-eval-org-docs-review.md`

## Delegation pattern

For a large SOOP/org task, route rather than execute everything directly:

- `soop` owns orchestration.
- `builder` handles repo/file cleanup and implementation.
- `qa-eval` independently reviews cleanup/docs/skills.
- `know-skill` preserves durable knowledge and builds skills.
- `research` supplies evidence/source banks.
- `marketing` builds marketing department structure.
- `designer` builds design department structure.
- `architect` maps runtime/design architecture.
- `swiftui` handles SOOPBar/Mac front-door planning.
- `macsec` reviews auth/secrets/security boundaries.

Always discover current profiles before creating Kanban tasks. Do not invent assignees.

## Safety and preservation

- Do not delete source material, transcripts, sessions, exports, old code attempts, or unknown files.
- No secrets in `/Users/max/org`.
- Do not symlink `.env` into org docs.
- Use markdown links/paths unless a symlink is clearly safe and non-secret.
- Generated junk can be removed only after listing/dry-run and if safely regenerable.
- Treat old seed plans as background strata, not gospel.
