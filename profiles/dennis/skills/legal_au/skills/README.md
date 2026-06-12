# Australian Legal Skills Library

Adapted from Anthropic's `claude-for-legal` for Australian jurisdiction.
Every skill replaces US-specific law, regulators, and terminology with
Australian equivalents.

## Two-Tier Architecture

| Tier | Directory Pattern | Purpose | Audience |
|---|---|---|---|
| **Human-facing** | `*_au/skills/` | Explains the law, context, and options. Educational reference with case law. | Person reading before acting. |
| **Agent-facing** | `*_au_agent/skills/` | Scanning protocols, checklists, risk flags. What the AI should actually DO. | AI agent scanning content or advising. |

Each human skill has a mirror agent skill. Load the human one to understand.
Load the agent one to scan.

## Quick Start

1. **Read the reference:** `AUSTRALIAN_LEGAL_REFERENCE.md`
2. **Pick a practice area** below
3. **⚠️ All agent skills include a disclaimer:** this is not legal advice,
   the AI cannot be held liable, and serious matters need a real solicitor.

## Practice Areas

### Business & Internet Law

| Directory | Practice Area | Human Skills | Agent Skills |
|---|---|---|---|
| `commercial_au/` | Commercial contracts, NDA | `nda-review` | — |
| `privacy_au/` | Privacy Act, APPs, data protection | `privacy-review` | — |
| `product_au/` | Product launch, ACL, consumer law | `launch-review` | — |

### Consumer Law

| Directory | Practice Area | Human Skills | Agent Skills |
|---|---|---|---|
| `consumer_au/` | ACL consumer rights, guarantees, refunds | `acl-review` | — |
| `consumer_au_agent/` | Agent ACL breach scanning | — | `acl-scan` |

### Strata Title

| Directory | Practice Area | Human Skills | Agent Skills |
|---|---|---|---|
| `strata_au/` | Strata disputes, OC duties, by-laws, defects | `strata-disputes` | — |
| `strata_au_agent/` | Agent strata scanning | — | `strata-scan` |

### Publishing & Content Risk

| Directory | Practice Area | Human Skills | Agent Skills |
|---|---|---|---|
| `publishing_au/` | Copyright, defamation, vilification, content protection | `copyright-publishing`, `defamation-publishing`, `vilification-hate-speech`, `protecting-content` | — |
| `publishing_au_agent/` | Pre-publication scanning protocols | — | `copyright-scan`, `defamation-scan`, `vilification-scan` |

### Everyday Law (Traffic, Fines, Fights)

| Directory | Practice Area | Human Skills | Agent Skills |
|---|---|---|---|
| `traffic_au/` | Traffic offences, parking, drink driving, fights | `traffic-offences`, `parking-fines`, `drink-drug-driving`, `fights-assault` | — |

### Coming Next

| Directory | Practice Area | Status |
|---|---|---|
| `corporate_au/` | M&A, corporate governance, ASIC, FIRB | 📋 Planned |
| `employment_au/` | Fair Work, Modern Awards, unfair dismissal | 📋 Planned |
| `ip_au/` | Intellectual property — trade marks, patents, designs | 📋 Planned |
| `regulatory_au/` | Regulatory investigations, ACCC/ASIC responses | 📋 Planned |

## All Skills by Name

| Skill | Tier | What It Does |
|---|---|---|
| `nda-review` | Human | GREEN/YELLOW/RED NDA triage under Australian law |
| `privacy-review` | Human | Privacy Act 1988 / APPs / NDB scheme compliance review |
| `launch-review` | Human | Pre-launch risk scan: ACL, s18, consumer guarantees, spam, eSafety |
| `copyright-publishing` | Human | Copyright for Australian publishers — fair dealing, linking, moral rights |
| `defamation-publishing` | Human | Defamation risk — plaintiff-friendly, no s230, no public figure doctrine |
| `vilification-hate-speech` | Human | s18C RDA, state vilification, where the line is |
| `protecting-content` | Human | Copyright enforcement, DMCA workaround, takedowns, moral rights |
| `copyright-scan` | Agent | Pre-publication copyright scan — inventory, classify, flag |
| `defamation-scan` | Agent | Pre-publication defamation scan — identify subjects, check defences, flag risks |
| `vilification-scan` | Agent | Pre-publication vilification scan — s18C/18D, state laws, Indigenous/Israel checks |
| `traffic-offences` | Human | Speeding, demerits, licence suspension, challenging fines |
| `parking-fines` | Human | Council fines vs private "fines" — what to do about each |
| `drink-drug-driving` | Human | PCA limits, penalties, court process, interlock, getting licence back |
| `fights-assault` | Human | Assault, ABH, GBH, affray, self-defence, what to do if charged |
| `traffic-scan` | Agent | Scan traffic fines/tickets — check accuracy, identify defects, classify severity |
| `parking-scan` | Agent | Scan parking fines — council vs private, identify avenues of challenge |
| `drink-driving-scan` | Agent | Scan drink/drug driving charges — PCA, procedure, mandatory minimums |
| `fights-scan` | Agent | Scan assault charges — self-defence, evidence, procedural fairness |
| `acl-review` | Human | ACL consumer rights — guarantees, s18, remedies, complaint pathways |
| `acl-scan` | Agent | ACL breach scan — guarantees check, misleading conduct, unfair terms |
| `strata-disputes` | Human | Strata title — OC disputes, common property repairs, by-laws, building defects |
| `strata-scan` | Agent | Strata dispute scan — property classification, OC duties, remedies, tribunals |

## Key Australian Differences (From US Law)

1. **Regulators:** ASIC not SEC, ACCC not FTC, OAIC not state AG, FIRB not CFIUS
2. **Corporate:** Corporations Act 2001 (federal), no Delaware, no state codes
3. **Consumer:** ACL s18 (misleading conduct) much broader than US equivalents
4. **Privacy:** APPs not sectoral, NDB 30 days, no s230 immunity for platforms
5. **Employment:** Fair Work Act, Modern Awards, NES, 11.5% super guarantee
6. **Defamation:** Plaintiff-friendly, no public figure doctrine, loser pays costs
7. **Constitution:** Implied freedom of political communication, no Bill of Rights
8. **Copyright:** Fair dealing not fair use, 5 specific purposes only
9. **Vilification:** s18C RDA — "reasonably likely to offend, insult, humiliate or intimidate"
10. **Vernacular:** Solicitor/barrister, statement of claim, applicant, Pty Ltd, ABN/ACN

## Using These Skills

Each skill is a self-contained markdown file with instructions, output format,
and references. Load the reference doc alongside any skill for full context.

### With Claude Code

```bash
cat AUSTRALIAN_LEGAL_REFERENCE.md publishing_au/skills/defamation-publishing/SKILL.md | claude
```

### With Hermes

Copy SKILL.md files into your skills library. Human skills are educational
reference. Agent skills are operational scanners that the AI executes.

### Liability

Every agent skill includes a disclaimer. The AI is not a solicitor. Output
is probabilistic risk scanning, not legal advice. The decision to publish,
pay, or fight is the human's — and the liability is theirs.

## Full Reference: US Legal Skills

The original `claude-for-legal` repo is at `library/legal/` — 151 skills
across 11 practice areas for further Australian adaptation.

## Sources

- `AUSTRALIAN_LEGAL_REFERENCE.md` — legislation, regulators, terminology
- Original skills adapted from `anthropics/claude-for-legal`
- Case law via AustLII: https://www.austlii.edu.au
