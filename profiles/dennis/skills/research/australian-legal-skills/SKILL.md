---
name: australian-legal-skills
description: Use when building Australian legal reference or scanning skills — human-facing education or agent-facing operational protocols. Two-tier architecture, disclaimer requirements, citation format, tone.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [legal, australia, skills, publishing, defamation, copyright, vilification, traffic, vibelaw, denuto, case-law, commonwealth-courts, idiots-check, copyright-tech]
    related_skills: [hermes-agent-skill-authoring, writing-plans]
---

# Australian Legal Skills — Methodology

## Overview

This skill governs how to build Australian legal skills for the VibeLaw library.
The canonical source of truth is `~/Code/vibelaw/au/skills/` (git repo).
Deploy to runtime targets via `~/Code/vibelaw/sync.sh`.

Two-tier architecture is mandatory. Every practice area gets:

1. **Human-facing** (`<area>_au/skills/<name>/SKILL.md`) — educational reference.
   Explains the law, context, options. Cites cases and legislation. Written for
   a person to read and understand before acting.
2. **Agent-facing** (`<area>_au_agent/skills/<name>/SKILL.md`) — operational
   scanner. Checklists, risk flags, step-by-step scanning protocols. Written
   for an AI to execute against content. Load this when the user says "scan
   this", "check this for X", or "pre-flight check."

A third tier exists for research tools:

3. **Agent-only research** (`research_au/skills/<name>/SKILL.md`) — search
   protocols for finding and verifying case law and court records. No human
   mirror needed — these are operational tools for the agent.
   Current: `case-law-search-au`, `federal-law-search-au`.

## When to Use

- User asks to build Australian legal skills, adapt US legal skills, or create
  jurisdiction-specific legal reference material
- User mentions specific Australian legal areas: defamation, copyright, s18C,
  Privacy Act, ACL, Fair Work, traffic offences, parking, drink driving
- User asks for "human-facing" or "agent-facing" legal skills
- User says "scan this for legal issues" or "pre-flight check" — triggers
  the agent-facing scanner pattern

Don't use for: non-Australian legal work, generic agent skills without legal
content, or one-off legal questions (answer directly, don't build a skill).

## Two-Tier Architecture

### Human-Facing Skills

Purpose: educate. Structure:

```markdown
---
name: <skill-name>-au
description: >-
  [Australian context. What it does. When to load it.]
argument-hint: "[what the user would say]"
---

# <Title> (Australia)

## The Vibe
[Conversational intro — what this area of law feels like in practice. The
Australian context. Why it matters. Written in plain English with personality.]

## Quick Reference: [Can I Do X?]
[Table: situation | legal position | practical risk | what to do]

## [Topic sections explaining the law]
[Detailed but accessible. Case citations inline. Statutory references.]

## What Actually Works (The Real Talk)
[Practical, honest section. What tends to succeed in the real world vs what
the law technically says.]

## Reference
- [Legislation links]
- [Case citations with AustLII URLs]
- `/Users/max/Code/vibelaw/au/reference/AUSTRALIAN_LEGAL_REFERENCE.md`
```

### Agent-Facing Skills

Purpose: execute. Structure:

```markdown
---
name: <skill-name>-au
description: >-
  Agent-side [area] scan. Operational scanner. Not legal education.
argument-hint: "[what triggers the scan]"
---

# <Title> — Pre-Publication Scan (Agent-Side)

## ⚠️ Disclaimer (Must Include in Every Output)
[Mandatory disclaimer block. See `references/disclaimer-template.md`.]

## What This Does
[One paragraph. What the scanner does. NOT what the law is.]

## Scan Protocol
### Step 1: [Identify all instances of X]
- [ ] Checklist item
- [ ] Checklist item

### Step 2: [Classify each instance]
🟢 LOW — [criteria]
🟡 MEDIUM — [criteria]
🔴 HIGH — [criteria]

### Step 3-N: [Defence analysis, platform risk, etc.]

## Output Format
[Exact markdown template the agent should emit.]

## Reference
- Human-facing skill: `<human-skill-name>`
- [AustLII links]
```

## The Disclaimer Block

EVERY agent-facing skill MUST include a disclaimer, and every agent output
MUST include it verbatim. The canonical template is at
`references/disclaimer-template.md`. It covers:

- This is not legal advice
- The AI is not a solicitor or barrister
- The scan is probabilistic risk assessment, not professional judgment
- The AI cannot be held liable
- The decision and liability belong to the human

Do not shorten or paraphrase the disclaimer. Include it in full in every agent
output. The user explicitly required this — it is load-bearing.

## Tone and Style

### The "Vibe" Voice

Australian legal writing in these skills should be:
- **Conversational, not academic.** "The vibe is X" is fine. This isn't a law
  review article.
- **Honest about what actually happens.** Include "What Actually Works (The
  Real Talk)" sections that tell the truth about the system.
- **Respectful but not deferential.** The law is the law, but you can say
  "this part of the law is contested" or "this is a vibe test."
- **Australian vernacular.** Solicitor not attorney. Applicant not plaintiff.
  Fair dealing not fair use. Costs follow the event.
- **Citing authority without being pompous.** "The High Court held in Dow
  Jones v Gutnick [2002] HCA 56 that..." — state the case, what it held, link
  to AustLII.

### Quick-Reference Tables

Every human-facing skill should open with a quick-reference table:
"Can I do X?" — situation, legal position, practical risk, what to do.

This is the most-used section. People scan the table before reading the body.

## Citation Format

Cite Australian cases as: `Case Name [Year] Court Volume Page` — e.g.,
`Dow Jones v Gutnick [2002] HCA 56`. Prefer AustLII links:

```
https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2002/56.html
```

Statutory references: `Act Name Year (Cth)` or `(NSW)`, `(Vic)`, etc.
Include specific sections: `s18C`, `s18D`, `s31`, `s41`.

When a claim depends on case law, cite the case. When it depends on
legislation, cite the section. Don't make unsourced legal claims — the
user specifically asked for court rulings as backing.

## The Australian Legal Reference Doc

Before building any Australian legal skill, load:
`~/Code/vibelaw/au/reference/AUSTRALIAN_LEGAL_REFERENCE.md`

It covers: legal system overview, business structures, key legislation
(Corporations Act, ACL, Privacy Act, Spam Act, Online Safety Act, Fair
Work Act), all regulators (ASIC, ACCC, OAIC, FIRB, eSafety, ACMA,
AUSTRAC, ATO, Fair Work Ombudsman), constitutional context (no Bill of
Rights, implied freedom, terra nullius foundations), defamation regime,
Australian vernacular differences from US/UK.

This doc is load-bearing. Reference it in every skill's "Reference" section.

## The Full US Legal Library

151 US legal skills from `anthropics/claude-for-legal` are imported at
`~/Code/skillmd/library/legal/` with original folder structure. Use these
as structural templates when adapting to Australian law — replace US
regulators, legislation, and terminology with Australian equivalents.

Practice areas available for adaptation: ai-governance-legal, commercial-legal,
corporate-legal, employment-legal, ip-legal, law-student, legal-builder-hub,
legal-clinic, litigation-legal, privacy-legal, product-legal, regulatory-legal.

## Key Australian Legal Differences (Quick Reference)

When adapting any US legal skill to Australian context:

1. Regulators: ASIC not SEC, ACCC not FTC, OAIC not state AG, FIRB not CFIUS
2. Corporate: Corporations Act 2001 (federal), no Delaware, no state codes
3. Consumer: ACL s18 (misleading conduct) much broader than US
4. Privacy: APPs not sectoral, NDB 30 days, no s230 immunity
5. Employment: Fair Work Act, Modern Awards, NES, 11.5% super
6. Defamation: Plaintiff-friendly, no public figure doctrine, loser pays costs
7. Constitution: Implied freedom of political communication, no Bill of Rights
8. Copyright: Fair dealing not fair use, 5 specific purposes only
9. Vilification: s18C RDA — "reasonably likely to offend, insult, humiliate or intimidate"
10. Vernacular: Solicitor/barrister, statement of claim, applicant, Pty Ltd

## Common Pitfalls

1. **Rushing ahead before understanding the full context.** Before building
   any legal skill, understand the jurisdiction, the existing skills, and the
   user's intent. Ask clarifying questions. Survey first, build second.
   The user prefers taking an extra beat to get it right over undoing work.

2. **Building only human-facing skills without agent scanners.** The two-tier
   architecture exists because the user asked for it. Every practice area
   should have both. Agent-only research skills (search protocols) do not need
   human mirrors — they are operational tools.

3. **Using US terminology in Australian skills.** "Attorney", "plaintiff",
   "Delaware", "CFIUS", "s230", "fair use" — all wrong for Australian law.
   Check every term against the reference doc. When comparing AU vs US law
   (e.g. copyright-tech), clearly label which jurisdiction each statement
   applies to.

4. **Omitting the disclaimer on agent skills.** The user explicitly required
   it. Every agent output must carry the disclaimer. If you forget, update
   the skill to add it.

5. **Making unsourced legal claims.** "Australian defamation law is plaintiff-
   friendly" — cite Dow Jones v Gutnick. "s18C covers ethnic origin" — cite
   Eatock v Bolt. If you can't cite it, search first. Use `case-law-search-au`
   for AustLII and `federal-law-search-au` / `comcourts-search` for federal
   court filing records. Never hallucinate a citation.

6. **Writing in academic/legalese tone.** The user praised the conversational
   "vibe" style. Write like an Australian journalist who understands the law.
   "It's the vibe of the thing" is the ethos — principles over black-letter.

7. **Forgetting state variation.** Most Australian law is state-based for
   criminal matters, traffic, and some civil areas. When a rule varies by
   state, say so and list the differences. Don't give NSW-specific advice
   as "Australian law" — it's NSW law.

8. **Building in the wrong place.** The canonical source is `~/Code/vibelaw/au/`.
   Edit skills there, then run `~/Code/vibelaw/sync.sh` to deploy. Don't edit
   the deployed copies in `~/.hermes/profiles/denuto/` or `~/Code/skillmd/`
   directly — they get overwritten by sync.

## Case Law Citation Requirement

Every Australian legal response must include at least one case citation with
an AustLII link. Never say "courts have held" without naming the case. Never
invent a citation — search AustLII and confirm it exists before citing.

The `case-law-search-au` agent skill teaches how to find, verify, and cite
Australian case law. It covers AustLII search patterns, noting-up, and
citation format. Also see `references/case-law-search-patterns.md`.

## Post-Output Validation (Idiot Check)

Every denuto response should pass through a post-output hook that checks:

1. **Defamation risk** — any identifiable individuals named with negative claims?
2. **Citation verification** — do cited cases use the `[YEAR] COURT NN` format?
   Hallucinated citations are a known AI failure mode.
3. **Unsupported claims** — bare assertions like "courts have held" or "the law
   requires" without specific legislation sections or case names?

The hook is at `/Users/max/.hermes/agent-hooks/idiot-check` and is wired via
`transform_llm_output` in denuto's config.yaml. See
`references/idiot-check-hook.md` for setup and test procedure.

## Verification Checklist

- [ ] Human-facing skill has: frontmatter, vibe intro, quick-reference table,
  topic sections, real talk section, references with AustLII links
- [ ] Agent-facing skill has: frontmatter, disclaimer block, scan protocol
  with checklist steps, output format template, references
- [ ] Every legal claim in the skill is sourced — case citation or statutory
  reference — or flagged as [model knowledge — verify]
- [ ] Terminology is Australian: solicitor/barrister, applicant, statement of
  claim, fair dealing, Pty Ltd, ABN/ACN
- [ ] State variations are noted where applicable
- [ ] Both tiers present for the practice area (or a plan to build the missing
  tier is noted)
- [ ] README.md in the practice area is updated with the new skill
- [ ] AUSTRALIAN_LEGAL_REFERENCE.md is referenced in the skill's Reference section
- [ ] Agent skill disclaimer is present and complete (not paraphrased)
- [ ] Case law cited via AustLII — use `case-law-search-au` skill to verify citations exist
- [ ] Federal court records checked via `federal-law-search-au` skill / `comcourts-search` utility
