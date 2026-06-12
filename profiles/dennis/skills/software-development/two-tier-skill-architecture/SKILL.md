---
name: two-tier-skill-architecture
description: Use when designing a skill ecosystem for a domain that needs both human-readable reference material and operational agent-side scanning. The two-tier pattern pairs human-facing educational skills with agent-facing scanner/mirror skills.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [skill-design, architecture, patterns, two-tier, agent-skills]
    related_skills: [hermes-agent-skill-authoring]
---

# Two-Tier Skill Architecture

## Overview

When building skills for a domain that serves both humans (who need to
understand) and AI agents (who need to act), use a two-tier structure:

- **Tier 1 — Human-facing** (`*_au/skills/`): Educational reference. Explains the
  domain, context, options, and law/rules. Written in conversational, accessible
  language. The human reads this to understand what's going on.

- **Tier 2 — Agent-facing** (`*_au_agent/skills/`): Operational scanners and
  checklists. Tells the AI what to actually DO: scan for X, check Y, flag Z.
  Structured output formats, step-by-step protocols. The agent executes this.

Each human skill has a mirror agent skill that operationalises it.

## When to Use

- Building skills for a regulated domain (law, medicine, finance, tax)
- The domain has both "understand the rules" and "scan this document" use cases
- Users will both read the reference and ask the agent to check things
- The reference material is substantial enough to warrant separation from the
  operational instructions

## When NOT to Use

- Purely mechanical skills (one operation, no educational content needed)
- Skills where the human never reads the output directly
- Single-purpose skills where combining human + agent instructions in one file
  is clearer than splitting them

## Architecture Rules

### Directory Layout

```
library/<domain>/
  <practice>_au/              # Tier 1: Human-facing
    skills/
      topic-a/SKILL.md        # Educational reference
      topic-b/SKILL.md
    README.md
  <practice>_au_agent/        # Tier 2: Agent-facing
    skills/
      topic-a-scan/SKILL.md   # Operational scanner (mirrors topic-a)
      topic-b-scan/SKILL.md   # Operational scanner (mirrors topic-b)
    README.md
  research_au/                # Tier 3: Agent-only research tools
    skills/
      case-law-search/SKILL.md    # Search protocol (no human mirror)
      federal-law-search/SKILL.md # Court record search (no human mirror)
    README.md
```

### Tier 1: Human-Facing Skills

Written for a person to read. Characteristics:

- Conversational, accessible language. Use the domain's vernacular naturally.
- Quick-reference tables: "Can I do X? → Legal position → Risk → What to do"
- "The Vibe" section: the unwritten rules, the practical reality, the cultural
  context that black-letter law doesn't capture
- Case law and citations when relevant
- Reference links to legislation, regulators, primary sources
- Educational, not operational. Explains WHY, not just WHAT

### Tier 2: Agent-Facing Skills

Written for an AI to execute. Characteristics:

- Step-by-step scan protocols with checkboxes: `[ ] Check this, [ ] Check that`
- Classification rubrics: 🔴 HIGH / 🟠 MEDIUM / 🟡 LOW risk categories
- Structured output format (markdown template the agent fills in)
- Focus on actionable findings, not education
- Cross-reference to the human-facing skill for users who want to understand
- NEVER explain the law/domain in the agent skill — that's the human skill's job

### Tier 3: Agent-Only Research Tools

Some skills are purely operational tools for the agent — search protocols,
data access methods, verification workflows. These have no human mirror
because the human doesn't need to "understand" them; the agent just needs
to know HOW to use them.

Characteristics:
- Operational protocols: "search here with these parameters, parse this format"
- No educational content, no quick-reference tables, no explanations of the domain
- Written for an AI to execute, not for a human to read
- Lives in `research_au/skills/` — separate from both human and agent mirrors
- Examples: `case-law-search` (how to search AustLII), `federal-law-search`
  (how to query Commonwealth Courts Portal), `comcourts-search` utility reference

Don't build a human mirror for these. They're agent infrastructure, not
domain education.

### Mandatory: Disclaimer Block

Every agent-facing skill MUST include a disclaimer at the top:

```
## ⚠️ Disclaimer (Must Include in Every Output)

> **This is not legal advice.** I am an AI assistant, not a [professional].
> This scan identifies potential issues based on [relevant law/rules] but
> is not a substitute for professional advice. [Domain-specific risk warning.]
>
> I cannot be held liable for any loss or damage arising from reliance on
> this scan. Even if I express confidence in an assessment, that confidence
> is probabilistic — it reflects pattern matching against [domain] principles,
> not professional judgment. The decision to [act] is yours.
```

Customise the bracketed parts per domain. The disclaimer must be included
verbatim in every agent skill output.

### Mirror Naming Convention

| Human Skill | Agent Skill |
|---|---|
| `defamation-publishing` | `defamation-scan` |
| `copyright-publishing` | `copyright-scan` |
| `traffic-offences` | `traffic-scan` |

Use `-scan` suffix for agent mirrors. Not `-agent` or `-check` — `-scan`
communicates "this is an operational scanner, not reference material."

### Cross-Referencing

- Every agent skill references its human mirror: `Human-facing: <skill-name>`
- Every human skill can reference its agent mirror: `Agent scanner: <skill-name>`
- Both reference the shared domain reference doc

## Domain-Specific Adaptation Guides

- **Australian legal skills:** See `references/australian-legal-adaptation.md` for the systematic
  pattern of adapting US legal skills to Australian jurisdiction, the Australian
  legal voice, case citation format, and the adaptation checklist.
- **Modular prompt library:** See `references/modular-prompt-library.md` for the pattern of
  composing prompts from base + task + domain snippets rather than monolithic
  hard-coded prompts. Distilled from 650+ prompts. Canonical library at
  `/Users/max/Code/skillmd/prompts/` with composed profiles in `composed/`.
- **Profile configuration:** See `references/profile-configuration.md` for the SOUL vs memory
  separation pattern — philosophy/personality in SOUL, project locations in shared memory.

## Common Pitfalls

1. **Putting operational instructions in human skills.** Human skills become
   bloated and hard to read. Keep them educational. Scanning protocols go in
   agent skills.

2. **Putting educational content in agent skills.** The agent doesn't need
   to understand the history of defamation law to scan for defamatory
   statements. Keep agent skills lean and operational.

3. **Skipping the disclaimer.** Every agent skill needs one. Future sessions
   will not add it automatically, and the user will be exposed to liability
   risk without it.

4. **Inconsistent naming.** If the human skill is `defamation-publishing` and
   the agent skill is `check-defamation`, the relationship is unclear. Use
   the `-scan` convention consistently.

5. **One agent skill for multiple human skills, or vice versa.** Keep it 1:1.
   If a human skill covers too much ground for one scan, split the human skill.

6. **Forgetting to update the README.** The domain README should list both
   tiers in a table showing which human skills have agent mirrors.

7. **Silent duplication across skill directories.** When consolidating skills
   from multiple sources (e.g., `.agents/skills/`, `claude-for-legal`, `skills-main`),
   cross-reference before importing. In one session, 39 of 44 `.agents/skills/`
   were already duplicates of the skillmd library. Import the unique ones;
   move domain-specific bulk (legal, financial) to aside directories as
   reference material rather than bloating the active library.

8. **Assuming assets imported correctly.** Some skills (e.g., huashu-design)
   carry their own scripts, references, and media. After import, verify that
   `references/` and `scripts/` directories are intact. The canonical source
   may have assets the import process dropped.

9. **Leaving domain-specific skills in the active library.** When importing a
   large domain-specific collection (legal, financial), move them to aside
   directories (`library/legal/`, `library/financial/`) as reference material.
   Then extract genuinely portable patterns into general-purpose skills in the
   main library. Example: `stakeholder-summary` (legal) → `exec-brief` (general),
   `escalation-flagger` (legal) → `decision-escalation` (general). The domain
   aside is a mine for patterns, not an active skill set — don't leave 151
   US legal skills intermingled with the general library.

## Verification Checklist

- [ ] Each practice area has `_au/` (human) and `_au_agent/` (agent) directories
- [ ] Every human skill has a corresponding agent skill with `-scan` suffix
- [ ] Every agent skill has a disclaimer block
- [ ] Agent skills contain scanning protocols, not educational content
- [ ] Human skills contain educational content, not scanning protocols
- [ ] Cross-references between mirror pairs are present
- [ ] Domain README lists both tiers
- [ ] Shared reference document exists at domain root
