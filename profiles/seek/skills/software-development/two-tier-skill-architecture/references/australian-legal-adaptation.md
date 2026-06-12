# Australian Legal Skill Adaptation Reference

Domain-specific learnings from building the legal_au skill library.

## The Adaptation Pattern

When adapting a US legal skill for Australian jurisdiction:

1. **Read the original** skill in full. Understand what it does, not just what it says.
2. **Identify every jurisdiction-specific element:**
   - Regulators (SEC → ASIC, FTC → ACCC, state AG → OAIC, CFIUS → FIRB)
   - Legislation (UCC → Corporations Act, state codes → federal Acts)
   - Court references (Delaware → NSW/Victoria, federal circuits → Federal Court)
   - Legal concepts (fair use → fair dealing, s230 → s31A, class action → representative proceeding)
   - Terminology (attorney → solicitor, complaint → statement of claim, LLC → Pty Ltd)
   - Cultural assumptions (jury trials → judge-alone, strong free speech → implied freedom only)
3. **Replace systematically.** Don't just swap names — understand the Australian equivalent and how it differs functionally.
4. **Add Australian-specific traps** that don't exist in the US version (defamation risk, s18 ACL breadth, GST, superannuation, loser pays costs).
5. **Write in the Australian voice.** Not formal. Not American. The vibe.

## The Australian Legal Voice

Australian legal writing for a general audience should:

- Be conversational, not pompous. "You can't say that" not "It would be inadvisable to utter such statements."
- Use the Australian vernacular naturally — solicitor, barrister, applicant, statement of claim, Pty Ltd, ABN, fair dinkum where it fits.
- Explain through examples, not abstractions. "Here's what happened to Andrew Bolt" is better than "The jurisprudence on s18D establishes..."
- Include the "vibe" of how things actually work — the unwritten rules, the practical realities, what magistrates actually care about.
- Have a "What Actually Works" section — practical advice that goes beyond what the law says.
- Reference The Castle at least once per library. It's the law.

## The Two-Tier Australian Pattern

For each domain area:

**Human-facing (`*_au/skills/`):**
- Explains the law with case citations (AustLII links)
- Quick-reference tables: "Can I do X? → Legal position → Risk → What to do"
- "The Vibe" section explaining practical realities
- "What Actually Works" section with real-world advice
- Reference links to legislation and regulators

**Agent-facing (`*_au_agent/skills/`):**
- Scan protocols with checkbox checklists
- Classification rubrics (🔴/🟠/🟡)
- Structured output templates
- Mandatory disclaimer block
- Cross-reference to human skill

## Key Australian Differences (Checklist for Adaptation)

When adapting any US legal skill:

- [ ] Replace all US regulators with Australian equivalents
- [ ] Replace all US legislation references with Australian Acts
- [ ] Check for state-based law vs federal law distinction (Australia is mostly federal)
- [ ] Add "no Bill of Rights" / "implied freedom only" constitutional context where relevant
- [ ] Add "loser pays costs" to any litigation risk discussion
- [ ] Add s18 ACL (misleading conduct) where consumer-facing
- [ ] Add GST (10%) where pricing is discussed
- [ ] Add Privacy Act 1988 / APPs / NDB scheme where data is discussed
- [ ] Add defamation risk where content publishing is discussed (no s230, no public figure doctrine)
- [ ] Add superannuation guarantee (11.5%) where employment is discussed
- [ ] Replace US terminology with Australian (see AUSTRALIAN_LEGAL_REFERENCE.md)
- [ ] Add AustLII links for any case citations
- [ ] Write in Australian voice — not American, not British, not formal legalese

## Case Citation Format

Use this format for all Australian case citations:

```
**Case Name** [YEAR] COURT ABBREVIATION — One sentence explaining what it means and why it matters. https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/COURT/YEAR/NUMBER.html
```

AustLII URL pattern:
- High Court: `/au/cases/cth/HCA/YEAR/NUMBER.html`
- Federal Court: `/au/cases/cth/FCA/YEAR/NUMBER.html`
- Federal Court Full Court: `/au/cases/cth/FCAFC/YEAR/NUMBER.html`
- State Supreme Courts: `/au/cases/vic/VSC/YEAR/NUMBER.html` etc.
- State Courts of Appeal: `/au/cases/nsw/NSWCA/YEAR/NUMBER.html` etc.

## Source Material

- US legal skills: `/Users/max/Code/skillmd/library/legal/` (151 skills from anthropics/claude-for-legal)
- Australian reference: `/Users/max/Code/skillmd/library/legal_au/AUSTRALIAN_LEGAL_REFERENCE.md`
- Australian legislation: http://www.austlii.edu.au/au/legis/cth/consol_act/
- OAIC (privacy): https://www.oaic.gov.au
- ACCC (consumer/competition): https://www.accc.gov.au
- ASIC (corporate): https://asic.gov.au
- eSafety Commissioner: https://www.esafety.gov.au

## Current State (May 2026)

The library contains 24 skills across 3 tiers:

**Human-facing (12):** nda-review, privacy-review, launch-review, copyright-publishing,
defamation-publishing, vilification-hate-speech, protecting-content, ai-legal-writing,
traffic-offences, parking-fines, drink-drug-driving, fights-assault

**Agent-facing (8):** copyright-scan, defamation-scan, vilification-scan,
traffic-scan, parking-scan, drink-driving-scan, fights-scan

**Reference (1):** AUSTRALIAN_LEGAL_REFERENCE.md with 30+ AustLII case citations

**Meta (1):** ai-legal-writing — the standard inclusion for every jurisdiction build.
Teaches responsible AI use in legal contexts: verify every citation, AI drafts /
human verifies, hallucinated cases are career-ending.

**Extracted general skills (2):** `exec-brief` and `decision-escalation` were
identified as genuinely portable patterns beyond the legal domain. Distilled
from `stakeholder-summary` and `escalation-flagger` in the commercial-legal
plugin, removing all legal-specific scaffolding. Now live in the main skillmd
library at `library/skills/`.

## Lessons Learned

1. **Build agent mirrors at the same time as human skills.** Doing them
   sequentially creates drift and missed mirrors. The agent scan protocol is
   what's actually useful day-to-day; the human skill is reference.

2. **Everyday law is the highest-value category.** People encounter traffic
   fines, parking tickets, and fights far more often than M&A closing
   checklists. Prioritise the common-person problems.

3. **Sourcing changes everything.** A skill with case citations (Eatock v Bolt
   [2011] FCA 1103, AustLII link) is credible. One without them reads as
   guesswork. AustLII is free and canonical — no excuse not to source.

4. **The disclaimer is load-bearing.** Every agent skill MUST include it. If
   a future session builds an agent skill without one, the human is exposed
   to liability risk for the AI's output. Patch it in immediately.

5. **User domain knowledge is irreplaceable.** Max provided critical context
   (no Bill of Rights, plaintiff-friendly defamation, Terra Nullius origins,
   s18C vibes test, The Castle reference) that no research would have captured
   with the same precision. When the user offers domain knowledge, pause
   everything and capture it in the reference doc.
