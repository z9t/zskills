---
name: prompt-distillation
description: >
  Distill universal prompt patterns from large collections of framework-specific
  prompts. Extract what works across frameworks, discard what's tied to a
  specific tool, and build a modular prompt library. Use when consolidating
  prompt collections, building agent personalities, or extracting reusable
  patterns from domain-specific agent configs.
---

# Prompt Distillation

## When to use
- You have a large collection of prompts (100+) from different frameworks
  (Codex, Claude Code, Hermes, custom agents) and want to consolidate
- You're building agent profiles and need reusable prompt modules
- You notice the same patterns appearing across different prompts wearing
  different framework clothes
- Someone says "distill all the good stuff", "condense these prompts",
  "what patterns actually work", or "make these less hyper-specific"

## The method

### Phase 1: Survey
1. Find all prompt sources. Common locations: `.codex/skills/`, `.claude/`,
   `.agents/skills/`, `Skillmd/prompts/`, `Skills_Repo/system-prompts/`,
   `library/*/agents/`, profile SOUL.md files.
2. Sample each source — read the first 20-30 lines of representative
   prompts from each category. Don't read all 600+ prompts. Sample.
3. Identify the framework-specific wrapping: XML blocks (`<codex_agent_role>`),
   YAML frontmatter, plugin path references (`~/claude/plugins/...`),
   tool-specific MCP references (`mcp__capiq__*`). These get discarded.
4. Extract the universal patterns — the behavioral instructions that would
   work in any agent framework.

### Phase 2: Classify
Sort extracted patterns into categories:
- **Base** — personality, system prompt, overall stance
- **Task** — behavior for specific activities (code review, debugging, planning)
- **Domain** — context about a field (web dev, design, legal)
- **Pattern** — reusable structural motifs (adversarial stance, structured output,
  context-first, failure modes)
- **Composed** — pre-assembled combinations for common profiles

### Phase 3: Write modular
Each module should be:
- 200-800 words max. If it's longer, split it.
- Framework-agnostic. No XML blocks, no tool-specific references.
- Self-contained. A module should make sense without reading the others.
- Composable. `base/builder.md` + `tasks/code-review.md` + `patterns/adversarial.md`
  = a complete adversarial code reviewer.

### Phase 4: Compose
Build pre-assembled prompts for common profiles by combining modules.
Example: `base/builder` + `tasks/planning` + `tasks/code-review` +
`tasks/shipping` + `domains/web-dev` + `patterns/adversarial` +
`patterns/failure-modes` = Builder for website programs.

### Phase 5: Back up originals
Always back up the source material before deleting or condensing anything.
The originals contain context you might need later. 650 prompts → 6GB backup
on external drive is cheap insurance.

## What to discard
- Framework-specific XML blocks (`<codex_agent_role>`, `<required_reading>`)
- Tool-specific references (`mcp__capiq__*`, Westlaw, Luminance, Kira)
- CLI-specific slash commands (`/corporate-legal:matter-workspace`)
- Hardcoded file paths (`~/.claude/plugins/config/claude-for-legal/`)
- Domain-specific MCP tool references that don't exist outside that domain
- Duplicate patterns — if the same "adversarial review" pattern appears in 50
  prompts, you keep the best articulation and discard the rest

## What to keep
- Behavioral instructions that work across frameworks ("assume defects exist,
  find them")
- Structured output formats (REVIEW.md, BLOCKER/WARNING/NOTE classifications)
- Failure mode awareness ("don't stop at surface issues", "don't accept
  plausible-looking logic without tracing edge cases")
- Domain context that's genuinely reusable (Aussie legal differences,
  web dev stack defaults, design critique principles)
- Good phrasings — if a prompt has a particularly sharp way of saying
  something, preserve the wording

## Pitfalls
- **Name collision with hermes-agent reference.** The bare name `prompt-distillation`
  matches both this standalone skill AND `hermes-agent/references/prompt-distillation.md`.
  Loading by bare name produces an ambiguity error. Always use the categorised path:
  `software-development/prompt-distillation` when loading this skill.
- Don't preserve framework glue thinking it's content. "Spawned by `$gsd-code-review`"
  is glue. "Find every bug, security vulnerability, and quality defect" is content.
- Don't create modules so small they're useless. A 50-word module that says
  "be thorough" adds nothing. Compose or drop it.
- Don't hoard. 650 prompts → 20 modules is a successful distillation, not a loss.
  You're not preserving volume — you're preserving value.
- Don't preserve nice-but-domain-specific patterns that won't transfer.
  `meeting-prep-agent` depending on `mcp__crm__*` and `mcp__capiq__*` is
  not a general meeting prep pattern — it's a financial services plugin.

## Output structure
```
prompts/
  README.md              — composition guide
  base/                  — personality/system prompts
  tasks/                 — task-specific behavior
  domains/               — domain context
  patterns/              — reusable structural patterns
  composed/              — pre-built combinations
```

## Reference
See `references/distillation-example.md` for a worked example from the
650+ prompt consolidation session.
