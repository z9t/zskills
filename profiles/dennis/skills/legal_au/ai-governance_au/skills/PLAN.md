# AI Governance — Gap Filling Plan

**US source:** `ai-governance-legal` (10 skills)
**AU directory:** `au/skills/ai-governance_au/` (NEW — created)
**AU agent directory:** `au/skills/ai-governance_au_agent/` (NEW — created)
**Reference:** `au/reference/AI_GOVERNANCE.md` (needs creation)
**Priority:** ★ — emerging area, growing fast. No standalone AU AI Act yet

## Australian Context

Australia has no standalone AI Act. Regulation comes through existing laws:

- **Privacy Act 1988** — automated decision-making, APP 1 (openness), OAIC guidance on AI
- **ACL (s18)** — misleading AI claims, AI-generated content as misleading conduct
- **Copyright Act** — training data copyright, AI-generated works (no clear authorship)
- **Online Safety Act** — AI-generated harmful content, eSafety Commissioner
- **Discrimination law** — algorithmic bias (SDA, DDA, ADA, RDA)
- **CPS 230 (APRA)** — operational risk management for AI in financial services
- **AU AI Ethics Framework** — 8 voluntary principles (2021): human-centred, fairness, privacy, reliability, transparency, contestability, accountability
- **DITRDCA consultations** — mandatory guardrails consultation (2024), no legislation yet
- **NSW AI Assurance Framework** — mandatory for NSW government AI use (2022)

## Key Differences from US/EU

- No AU AI Act (unlike EU AI Act)
- No state-level AI laws (unlike US state patchwork)
- Voluntary framework — no mandatory compliance yet
- Sector-specific rules emerging (APRA for financial services, OAIC for privacy)
- Government procurement driving standards (NSW AI Framework, Digital Transformation Agency)
- Close alignment with UK approach (principles-based, regulator-led)

## Skills to Build

### Human-Facing Skills

| # | Skill Name | Priority | Notes |
|---|---|---|---|
| 1 | `ai-inventory-au` | ★★ | Audit AI tools — automated decision-making register, Privacy Act APP 1, OAIC AI guidance, CPS 230 |
| 2 | `ai-impact-assessment-au` | ★★ | Algorithmic impact assessment — adapting Canada's AIA to AU context, 8 ethics principles |
| 3 | `vendor-ai-review-au` | ★★ | AI vendor due diligence — training data copyright (fair dealing vs US fair use), data handling, APP compliance, liability allocation |
| 4 | `ai-policy-au` | ★★ | AI use policy template — AU regulatory context (OAIC, ACCC, eSafety, ASIC), bias detection, human-in-the-loop |
| 5 | `ai-use-case-triage-au` | ★ | Risk classification — high/medium/low based on OAIC and EU AI Act frameworks, sector-specific rules |

### Agent-Facing Scanners

| # | Skill Name | Priority | Notes |
|---|---|---|---|
| 6 | `ai-compliance-scan-au` | ★★ | Scan AI deployment for AU regulatory exposure — Privacy Act, ACL, Copyright Act, discrimination law, sector rules |

## Build Order

1. Create `au/reference/AI_GOVERNANCE.md`
2. Build `ai-inventory-au` (foundational — can't govern what you don't know about)
3. Build `ai-impact-assessment-au` (core risk tool)
4. Build `vendor-ai-review-au` (procurement bottleneck)
5. Build `ai-policy-au` (governance framework)
6. Build `ai-compliance-scan-au` (scanner)
7. Build `ai-use-case-triage-au` (triage tool)

## Reference Requirements

- NEW: `au/reference/AI_GOVERNANCE.md` — must cover:
  - AU AI Ethics Framework (8 principles)
  - OAIC guidance on AI and privacy (APP 1, automated decision-making, transparency)
  - ACCC approach to AI (misleading conduct, consumer guarantees for AI products)
  - Copyright and AI training data (AU position — fair dealing limitations)
  - Discrimination law and algorithmic bias (SDA, DDA, ADA, RDA)
  - APRA CPS 230 (operational risk for AI in financial services)
  - NSW AI Assurance Framework (government use)
  - International comparisons (EU AI Act, Canada AIA, UK approach)
  - DITRDCA consultation status
