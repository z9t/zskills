---
name: australian-legal
description: >
  Australian legal skills adaptation — load when adapting US/UK legal skills
  for Australian jurisdiction, reviewing Australian business/internet law
  compliance, or working with the legal_au skill library. Covers key legislation,
  regulators, terminology differences, defamation risk, and the adaptation
  workflow.
version: 1.0.0
metadata:
  hermes:
    tags: [legal, australian, compliance, business, internet, defamation, privacy]
---

# Australian Legal Skills

Adaptation workflow and reference for working with Australian legal skills.
Use when adapting US-centric legal prompts/skills to Australian jurisdiction,
reviewing Australian business or internet law compliance, or building
Australian-specific legal skills.

## Reference Material

The canonical Australian legal reference lives in the VibeLaw repo (GitHub: `github.com/z9t/vibelaw`).

- **VibeLaw repo:** `/Users/max/Code/vibelaw/` — skills, reference corpus, Dennis profile, install scripts, Docker support
- **Reference corpus:** `/Users/max/Code/vibelaw/au/reference/` — 13 structured files:
  - `AUSTRALIAN_LEGAL_REFERENCE.md` — system overview, regulators, AU/US differences, vernacular
  - `BUSINESS_COMMERCIAL.md` — Corporations Act, ACL, contracts, unconscionable conduct
  - `CONSUMER_LAW.md` — ACL — consumer guarantees, s18, remedies, ACCC enforcement
  - `STRATA_TITLE.md` — State strata legislation, OC duties, by-laws, NCAT/VCAT disputes
  - `VCAT_STRATA.md` — Victorian strata litigation — precedents, 5-tier system, causes of action
  - `INTERNET_DIGITAL_PRIVACY.md` — Privacy Act, spam, online safety, defamation
  - `INTELLECTUAL_PROPERTY.md` — Copyright (fair dealing), trade marks, patents, designs
  - `EMPLOYMENT_WORKPLACE.md` — Fair Work Act, unfair dismissal, WHS, superannuation
  - `LITIGATION_DISPUTES.md` — Court hierarchy, costs, limitation periods, LPP, discovery, Calderbank, appeals
  - `PERSONAL_INJURY_NEGLIGENCE.md` — Council liability, footpath injuries, Victorian cases
  - `AUSTRALIAN_CASE_CITATIONS.md` — 26 foundational HCA cases with AustLII links
  - `COURT_HIERARCHY.md` — Federal + state courts, citation abbreviations
  - `LEGAL_RESEARCH_GUIDE.md` — Research methodology, free resources, LawCite
- **Dennis profile:** Separate distribution at `github.com/z9t/dennis` — install via `hermes profile install`
- **SkillMD mirror:** `/Users/max/Code/skillmd/library/legal_au/` — synced via `sync.sh`
- **Original US library:** `/Users/max/Code/skillmd/library/legal/` — 151 skills for further adaptation
- **Gap-filling plan:** `/Users/max/Code/vibelaw/docs/GAP_PLAN.md` — priority build order, per-area PLAN.md files with AU context and skill lists

## Adaptation Workflow

When adapting a US legal skill to Australian jurisdiction:

1. **Load the reference** — `AUSTRALIAN_LEGAL_REFERENCE.md`
2. **Identify US-specific elements** in the source skill — regulators, legislation
   cites, jurisdiction assumptions, terminology, procedural references
3. **Replace with Australian equivalents:**
   - SEC → ASIC, FTC → ACCC, CFIUS → FIRB
   - Delaware → Corporations Act 2001 (Cth), no state corporate codes
   - GDPR → Privacy Act 1988 / APPs, CCPA → APPs
   - FRCP → Federal Court Rules / UCPR (Uniform Civil Procedure Rules)
   - s230 CDA → s31A Defamation Act (narrower, newer, less tested)
   - "complaint" → "statement of claim", "deposition" → "examination"
   - "attorney" → "solicitor" or "barrister" depending on context
4. **Remove what doesn't apply:**
   - Jury trial references (civil trials are judge-alone)
   - Punitive damages (generally unavailable)
   - State corporate law (all federal — Corps Act)
   - First Amendment / constitutional speech defences (don't exist)
   - Public figure doctrine in defamation (doesn't exist)
5. **Add what's missing:**
   - GST (10%) pricing requirements
   - Consumer guarantees (non-excludable under ACL)
   - Unfair contract terms (applies to small business + consumers)
   - Mandatory superannuation (11.5%)
   - Costs follow the event (loser pays — changes risk calculus)
   - eSafety Commissioner obligations (unique to Australia)
   - Implied freedom of political communication (narrow, High Court only)

## Key Traps When Adapting

1. **s18 ACL (misleading or deceptive conduct)** — much broader than US
   equivalents. No intent required, strict liability, silence can breach.
   Every product/marketing skill needs an s18 check.

2. **No s230 equivalent** — platforms are liable for user content. Australia's
   s31A digital platform defence is narrower and newer. Any skill involving
   user-generated content must address defamation exposure.

3. **Defamation is plaintiff-friendly** — no public figure doctrine, truth
   is a defence but publisher bears the burden, forum shopping by global
   plaintiffs. Skills involving content, reviews, or publishing need this.

4. **Constitution has no Bill of Rights** — no codified freedom of speech,
   no constitutional privacy right. The implied freedom of political
   communication is narrow. Don't invoke US constitutional defences.

5. **Loser pays costs** — changes the risk calculus for litigation threats.
   A demand letter or cease-and-desist has more weight in Australia.

6. **Split profession** — solicitor (transactional/advisory) + barrister
   (court advocacy). Don't use "attorney" as the catch-all term.

## Australian Business Structures

| Structure | Key Features |
|---|---|
| Pty Ltd | ≤50 non-employee shareholders, most common private company |
| Public company (Ltd) | Can list on ASX |
| Sole trader | Individual ABN, unlimited liability |
| Trust | Discretionary/family, unit trust |
| ABN | Australian Business Number (11 digits) |
| ACN | Australian Company Number (9 digits) |

## Key Legislation Quick Reference

| Area | Legislation | Regulator |
|---|---|---|
| Companies | Corporations Act 2001 (Cth) | ASIC |
| Consumer | Competition and Consumer Act 2010 (Sch 2 = ACL) | ACCC |
| Privacy | Privacy Act 1988 (Cth) — 13 APPs | OAIC |
| Data breaches | NDB scheme (Privacy Act Part IIIC) | OAIC |
| Spam | Spam Act 2003 (Cth) | ACMA |
| Online safety | Online Safety Act 2021 (Cth) | eSafety Commissioner |
| Employment | Fair Work Act 2009 (Cth) | Fair Work Ombudsman, FWC |
| Foreign investment | Foreign Acquisitions and Takeovers Act 1975 | FIRB |
| Defamation | Uniform Defamation Laws (state-based, 2005/2021/2024) | Courts |
| IP | Patents Act, Trade Marks Act, Copyright Act, Designs Act | IP Australia |
| Electronic transactions | Electronic Transactions Act 1999 (Cth) | — |
| Competition | Competition and Consumer Act 2010 Part IV | ACCC |
| Strata | State-based: SSMA 2015 (NSW), OCA 2006 (Vic), BCCMA 1997 (Qld) | NCAT, VCAT, QCAT |

## Built Skills (93 skills, 16 practice areas, 2 tiers)

### Human-Facing Skills
| Practice Area | Skills |
|---|---|
| `commercial_au/` | `nda-review`, `saas-review`, `vendor-review`, `contract-review`, `proposal-review` |
| `privacy_au/` | `privacy-review`, `dpa-review`, `pia-generation`, `dsar-response` |
| `product_au/` | `launch-review`, `quick-check`, `marketing-review`, `feature-risk` |
| `employment_au/` | `worker-classification`, `hiring-review`, `termination-review`, `wage-hour-qa`, `policy-drafting`, `internal-investigation`, `leave-tracker`, `handbook-updates` |
| `corporate_au/` | `board-minutes`, `written-consent`, `entity-compliance` |
| `infrastructure_au/` | `vibelaw-onboard`, `vibelaw-customize`, `matter-workspace`, `abn-validator` |
| `consumer_au/` | `acl-review` |
| `strata_au/` | `strata-disputes` |
| `litigation_au/` | `matter-intake`, `matter-briefing`, `demand`, `chronology`, `claim-chart`, `legal-hold`, `subpoena-triage` |
| `ip_au/` | `tm-clearance`, `ip-clause`, `ip-infringement`, `ip-demand` |
| `regulatory_au/` | `regulator-response`, `submission`, `reg-watch` |
| `ai-governance_au/` | `ai-inventory`, `ai-impact-assessment`, `vendor-ai-review`, `ai-policy` |
| `law-student_au/` | `aglc4-citation`, `case-brief`, `priestley-contracts`, `priestley-torts`, `priestley-constitutional` |
| `legal-clinic_au/` | `client-letter`, `self-help-guide`, `form-helper` |
| `publishing_au/` | `copyright-publishing`, `defamation-publishing`, `vilification-hate-speech`, `protecting-content`, `ai-legal-writing`, `copyright-tech` |
| `traffic_au/` | `traffic-offences`, `parking-fines`, `drink-drug-driving`, `fights-assault`, `car-accidents` |
| `research_au/` | `case-law-search`, `legal-search`, `federal-law-search` |
| `writing_au/` | `session-deep-parse` |

### Agent-Facing Skills (Two-Tier Architecture)
| Practice Area | Skills |
|---|---|
| `publishing_au_agent/` | `copyright-scan`, `defamation-scan`, `vilification-scan`, `copyright-tech-scan`, `content-protection-scan` |
| `traffic_au_agent/` | `traffic-scan`, `parking-scan`, `drink-driving-scan`, `fights-scan` |
| `employment_au_agent/` | `employment-scan`, `termination-scan`, `award-classification-scan` |
| `corporate_au_agent/` | `corporate-compliance-scan`, `director-duties-scan` |
| `consumer_au_agent/` | `acl-scan` |
| `strata_au_agent/` | `strata-scan` |
| `litigation_au_agent/` | `litigation-risk-scan`, `privilege-scan` |
| `ip_au_agent/` | `ip-contract-scan` |
| `regulatory_au_agent/` | `regulatory-risk-scan` |
| `ai-governance_au_agent/` | `ai-compliance-scan` |

### Architecture
Skills use a **two-tier architecture**: human-facing skills explain the law
(educational reference with case citations); agent-facing mirror skills
(`-scan` suffix) are operational scanning protocols that the AI executes.
Every agent skill includes a mandatory disclaimer: not legal advice, AI is
not a solicitor, liability stays with the human. See `two-tier-skill-architecture`
skill for the full pattern.

### Citation Requirement
All legal skills are sourced with Australian case law via AustLII
(https://www.austlii.edu.au). Key cases cited across the library include
Dow Jones v Gutnick, Eatock v Bolt, IceTV v Nine Network, Mabo v Queensland
(No 2), Lange v ABC, Zecevic v DPP, and 25+ others. The `ai-legal-writing`
skill enforces the rule: every AI-generated case citation must be verified
on AustLII before use — hallucinated cases are career-ending.

The full US library (151 skills) at `library/legal/` is available as templates
for further adaptation using this skill's workflow.

## Skill-Building Methodology

Absorbed from the now-archived `australian-legal-skills`. When building new Australian legal skills:

### Two-Tier Architecture (Mandatory)

Every practice area gets TWO sets of skills:

**Tier 1 — Human-facing** (`<area>_au/skills/<name>/SKILL.md`): Educational reference. Explains the law, context, options, and risks. Written in conversational, accessible language with case citations and statutory references. The "Vibe" section covers unwritten rules and practical reality.

**Tier 2 — Agent-facing** (`<area>_au_agent/skills/<name>/SKILL.md`): Operational scanners and checklists. Step-by-step scanning protocols. Tells the AI what to actually DO. Structured output formats.

**Tier 3 — Research tools** (`research_au/skills/`): Search protocols for finding and verifying case law. No human mirror needed.

### Human-Facing Skill Structure

```
---
name: <skill-name>-au
description: >-
  [Australian context. What it does. When to load it.]
---

# <Title> (Australia)

## The Vibe
[Conversational intro — what this area of law feels like in practice]

## Quick Reference: [Can I Do X?]
[Table: situation | legal position | practical risk | what to do]

## [Topic sections explaining the law]
[Detailed but accessible. Case citations inline. Statutory references.]

## What Actually Works (The Real Talk)
[What tends to succeed in the real world vs what the law technically says]
```

### Agent-Facing Skill Requirements

Every agent skill MUST start with:
```markdown
⚠️ **IMPORTANT DISCLAIMER:** This tool provides AI-generated legal guidance
and is NOT a substitute for independent legal advice. You should ALWAYS
consult a qualified Australian legal practitioner before acting on any
output generated by this tool. This tool does not create a
solicitor-client relationship between you and any person. Your use of
this tool is at your own risk.
```

### Jurisdiction Adaptation Workflow (AU-specific)

Absorbed from the now-archived `legal-skills-adaptation`. General method for adapting any non-AU skill:

1. Identify jurisdiction-specific elements (regulators, legislation, terminology)
2. Replace with AU equivalents (SEC→ASIC, FRCP→UCPR, attorney→solicitor/barrister)
3. Remove what doesn't apply (jury trials, punitive damages, First Amendment, public figure doctrine)
4. Add what's missing (GST, consumer guarantees, unfair contract terms, mandatory superannuation, costs follow the event)
5. Review for s18 ACL exposure, s230 CDA equivalent gap, and defamation risk

The key differences from US/UK:
- **No constitutional speech protections** — implied freedom of political communication is narrow
- **Platform liability** — no s230 CDA equivalent, s31A is narrower
- **Defamation** — truth is a defence but publisher bears the burden, no public figure doctrine
- **Costs** — loser pays, changes litigation strategy
- **Consumer law** — s18 ACL is strict liability (no intent required), non-excludable guarantees
