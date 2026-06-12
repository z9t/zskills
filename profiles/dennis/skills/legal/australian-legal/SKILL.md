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

The canonical Australian legal reference doc, adapted skills, and original
US legal library live in the SkillMD repo:

- **Reference:** `/Users/max/Code/skillmd/library/legal_au/AUSTRALIAN_LEGAL_REFERENCE.md`
  — legislation, regulators, terminology, key differences from US law
- **Adapted skills:** `/Users/max/Code/skillmd/library/legal_au/{area}_au/skills/`
  — Australian-adapted NDA review, privacy review, product launch review
- **Original US library:** `/Users/max/Code/skillmd/library/legal/`
  — 151 skills from `anthropics/claude-for-legal` for further adaptation
- **Index:** `/Users/max/Code/skillmd/library/legal_au/README.md`

Always load the reference doc alongside any Australian legal work.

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

## Built Skills (24 skills, 7 practice areas, 2 tiers)

### Human-Facing Skills
| Practice Area | Skills |
|---|---|
| `commercial_au/` | `nda-review` |
| `privacy_au/` | `privacy-review` |
| `product_au/` | `launch-review` |
| `publishing_au/` | `copyright-publishing`, `defamation-publishing`, `vilification-hate-speech`, `protecting-content`, `ai-legal-writing` |
| `traffic_au/` | `traffic-offences`, `parking-fines`, `drink-drug-driving`, `fights-assault` |

### Agent-Facing Skills (Two-Tier Architecture)
| Practice Area | Skills |
|---|---|
| `publishing_au_agent/` | `copyright-scan`, `defamation-scan`, `vilification-scan` |
| `traffic_au_agent/` | `traffic-scan`, `parking-scan`, `drink-driving-scan`, `fights-scan` |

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
