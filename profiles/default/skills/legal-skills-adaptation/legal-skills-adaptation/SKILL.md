---
name: legal-skills-adaptation
description: >
  Adapt legal skills from one jurisdiction (usually US/UK) to another
  (usually Australia). Produces class-level skills with quick-reference
  tables, vibe-based framing, and a comprehensive reference doc. Use
  when the user wants legal skills for a new jurisdiction, or when
  adapting existing legal skills from the claude-for-legal library.
trigger: Australian legal skills, adapt legal skills, jurisdiction adaptation, build legal skills for, port legal skills
---

# Legal Skills Adaptation

## When to Use

- User wants legal skills for a jurisdiction that isn't US/UK
- User has imported legal skills from claude-for-legal and wants local versions
- User says "Australian legal skills", "Canadian contract law", "NZ privacy", etc.
- You're building a new legal skills library for a specific country

## The Pattern

This is the repeatable workflow that produces good legal skills quickly:

### Phase 1: Survey the Source Material

1. Clone/download the upstream legal skills repo (canonical: anthropics/claude-for-legal)
2. Count skills per practice area
3. Identify the ones with the most generic/adaptable structure
4. Import the full repo into your skill library as reference material

### Phase 2: Build the Reference Doc

Before writing any skill, build ONE comprehensive reference document covering:

- **Legal system overview** (federal/state split, court hierarchy, profession structure)
- **Business structures** (company types, registration, GST/VAT)
- **Key legislation** (the 10-15 acts that come up in every skill)
- **Regulators** (who enforces what — these replace US references everywhere)
- **Internet/digital law** (privacy, spam, online safety, electronic transactions)
- **Vernacular differences** (what locals call things vs US/UK terms)
- **Key differences from US law** (the traps — things that work differently that
  will cause errors if blindly ported)
- **Constitutional context** (Bill of Rights? Free speech? These shape everything
  downstream)

This doc becomes the single source of truth. Every skill references it. Load it
before working on any adapted skill.

### Phase 3: Build Skills with This Structure

Each adapted skill follows this template:

1. **The Vibe** — a plain-English opening that captures how the law actually
   works in practice. Australian law is principle-based ("the vibe of the thing")
   not rule-based. Capture the practical reality, not just the black letter.

2. **Quick Reference Table** — "Can I do X?" format with Legal Position, Practical
   Risk (🔴🟠🟡🟢), and What To Do columns. This is the most-used part of any
   skill — people want to know if they can do the thing, not read a treatise.

3. **The Framework** — structured analysis. Legislation sections, elements, tests.
   The legal detail behind the quick reference.

4. **Practical Rules** — numbered, actionable. "If X, then Y." The rules a
   non-lawyer can follow without understanding the whole framework.

5. **Output Format** — template for what the skill produces (memo, checklist,
   risk register). In markdown, with placeholders.

6. **Reference** — links back to the master reference doc and legislation.
   **Include specific statutory section numbers and case law citations with
   AustLII links** where available. Sourcing makes the skills actually usable
   in professional contexts.

### Phase 3b: Build Agent-Facing Mirror Skills (Two-Tier Architecture)

For every human-facing skill, build a mirror agent-facing scanner skill
using the `-scan` naming convention. The two-tier architecture is documented
in detail in the `two-tier-skill-architecture` skill — use that as the
structural reference.

Key rules for agent skills:
- **Operational, not educational** — scanning protocols with checkboxes and
  classification rubrics. Do NOT explain the law again.
- **Mandatory disclaimer block** — every agent skill begins with a disclaimer:
  not legal/professional advice, AI is not a solicitor/doctor/accountant,
  liability stays with the human, even confident assessments are probabilistic.
- **Structured output format** — markdown template the agent fills in, not
  free-form prose
- **Cross-reference the human skill** — "Human-facing: `<skill-name>`"
- **1:1 mirror ratio** — one agent scanner per human reference skill

Example pairs:
- `defamation-publishing` (human) → `defamation-scan` (agent)
- `traffic-offences` (human) → `traffic-scan` (agent)
- `parking-fines` (human) → `parking-scan` (agent)

### Phase 4: The Vibe Is Real

When adapting from US skills, the hardest thing to get right is the "vibe" —
how the law actually operates in practice, not what the statute says. Key
questions to answer for each jurisdiction:

- Is this a "loser pays" costs jurisdiction?
- Are there jury trials in civil cases?
- Do courts defer to regulators or make their own calls?
- Is the legal culture formal or pragmatic?
- What's the enforcement reality — are the regulators active or toothless?
- Is there a constitutional free speech right that limits what parliament
  can regulate?
- How plaintiff-friendly is defamation?
- Do class actions exist and are they opt-in or opt-out?

### Pitfalls When Adapting Legal Skills

- **Don't copy-paste legislation names.** US has the Securities Act; Australia has
  the Corporations Act. Find the actual equivalent, don't just rename.
- **Regulators are the most common substitution.** SEC → ASIC, FTC → ACCC,
  state AG → OAIC. Get these right in every reference.
- **Legal structures differ.** LLC doesn't exist in most countries. Find the
  local equivalent (Pty Ltd in Australia, Ltd in UK, GmbH in Germany).
- **Constitutional context changes everything.** US free speech jurisprudence
  doesn't travel. If the target jurisdiction has no First Amendment equivalent,
  content-moderation skills need to be rebuilt from scratch.
- **User-provided domain knowledge is gold.** When the user tells you "actually,
  in Australia defamation is plaintiff-friendly and there's no public figure
  doctrine" — add it to the reference doc immediately. Don't wait.
- **"Fair use" is American.** Most Commonwealth countries have "fair dealing"
  with specific purposes. This is a trap in every copyright skill.
- **Skipping agent mirror skills.** Human-facing reference is only half the
  product. The user will also want the AI to SCAN content — build the `-scan`
  mirror skills at the same time. See `two-tier-skill-architecture`.
- **Missing disclaimers on agent skills.** Every agent skill must warn: AI is
  not a licensed professional, output is not advice, liability stays with the
  human. Build this into the template, not an afterthought.
- **Including hallucinated or unverified legal content.** Every skill should
  include a meta-rule about AI legal writing: cite only verifiable sources,
  check every case on AustLII (or equivalent), never rely on AI-recalled
  citations without verification. Include an `ai-legal-writing` skill in
  every jurisdiction build.
- **Not sourcing claims with case law.** "Reasonably likely to offend, insult,
  humiliate or intimidate" is a statutory test, but it was interpreted in
  Eatock v Bolt [2011] FCA 1103. Cite the cases. AustLII is free and canonical.

## Deliverables

For a new jurisdiction, produce:

1. **Master reference doc** (one file, comprehensive — legislation, regulators,
   terminology, constitutional context, key differences from source jurisdiction)
2. **Human-facing skills** (7-12) in high-value practice areas — commercial,
   privacy, product, publishing, and everyday law (traffic, fines, fights)
3. **Agent-facing scanner skills** (mirroring human skills with `-scan` suffix,
   each with mandatory disclaimer block)
4. **AI writing safety skill** — a meta-skill about responsible AI use in the
   domain (hallucination risk, citation verification, professional conduct)
5. **Index README** listing all skills with two-tier status
6. **Directory structure** mirroring practice areas with `_au/` and `_au_agent/`
   pairs

## Example: Australian Adaptation

The canonical example of this methodology in action is at:
`/Users/max/Code/skillmd/library/legal_au/`

Reference doc: `AUSTRALIAN_LEGAL_REFERENCE.md`
Produced 24 skills across 7 practice areas (commercial, privacy, product,
publishing, traffic, plus their agent mirrors). Two-tier architecture fully
deployed. All skills sourced with 30+ AustLII case citations. Includes the
`ai-legal-writing` meta-skill as a standard inclusion for every jurisdiction
build.

### Cross-Jurisdictional Comparison Skills

A distinct pattern from pure adaptation: skills that explicitly compare two
jurisdictions side-by-side, with practical guidance for practitioners who
operate across both. Use when the user needs both the local law AND the
relationship to another jurisdiction.

Structure:
- **Comparison tables** — AU vs US on key doctrines (fair dealing vs fair use,
  safe harbours, API copyright, AI authorship, moral rights)
- **Practical cheat sheet** — "What an Australian dev can (probably) do" with
  per-activity risk ratings (🟢🟡🔴)
- **"Would US risk be lower?"** — flag items where US law gives a materially
  different answer
- **Case law from both jurisdictions** — with jurisdictional weight noted
  (binding vs persuasive)

The canonical example is `copyright-tech-au` and `copyright-tech-scan-au` at
`/Users/max/Code/skillmd/library/legal_au/publishing_au/skills/copyright-tech/`
and its agent mirror. Covers: software copyright, API protection (Oracle v
Google in both jurisdictions), open source licensing under AU law, AI-generated
code status, platform liability, and the fair dealing/fair use divide.
