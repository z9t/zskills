# Worked Example: 650+ Prompt Distillation Session

From the May 2026 session consolidating Max's prompt collection.

## Source material
- `~/know/Skills_Repo/AgentPrompts/` — 365 prompts (Codex GSD framework)
- `~/know/Skills_Repo/system-prompts/` — 292 prompts
- `~/Code/skillmd/library/legal/*/agents/` — 10 agent prompts
- `~/Code/skillmd/library/financial/plugins/agent-plugins/` — 10 prompts
- `~/Code/skillmd/prompts/` — skillmd prompts
- `~/Code/skillmd/library/use-cases/` — use-case profiles
- Profile SOUL.md files — 10 profiles

Total: ~650+ prompts across 4 frameworks.

## What was discarded
- Codex-specific XML blocks (`<codex_agent_role>`, `<required_reading>`,
  `<adversarial_stance>`, `<project_context>`)
- GSD workflow references (`$gsd-code-review`, `$gsd-debug`, phase directories,
  `REVIEW.md` / `AI-SPEC.md` artifacts)
- Legal-specific paths (`~/.claude/plugins/config/claude-for-legal/*/CLAUDE.md`)
- Vendor-specific MCP tools (`mcp__capiq__*`, `mcp__crm__*`, Luminance, Kira,
  Westlaw, Everlaw, Relativity)
- Claude Code slash commands (`/corporate-legal:matter-workspace`)
- Practice profile templates (CLAUDE.md user-config templates)
- Duplicate patterns — "adversarial review" appeared in 50+ prompts, only the
  best articulation was kept

## What was kept (20 modules)

### Base (2)
- `builder.md` — ships working code, scripts before reasoning
- `general.md` — capable generalist with output rules

### Tasks (6)
- `code-review.md` — adversarial review with BLOCKER/WARNING/NOTE
- `debugging.md` — scientific method: reproduce → hypothesise → test → isolate → fix → verify
- `planning.md` — decompose into tasks, order by dependency, flag unknowns
- `shipping.md` — pre-flight checklist, deploy, post-deploy verify
- `writing.md` — (reserved for future)
- `research.md` — (reserved for future)

### Domains (3)
- `web-dev.md` — React + TypeScript + Vite + Tailwind, mobile-first, semantic HTML
- `design.md` — critique from principles, hierarchy first, type before imagery
- `legal-aus.md` — Aussie legal differences: no Bill of Rights, defamation plaintiff-friendly, APPs, ACL s18

### Patterns (4)
- `adversarial.md` — assume defects, don't go soft, probe the second layer
- `structured-output.md` — REVIEW.md, debug output, plan format templates
- `context-first.md` — read AGENTS.md, check existing tools, don't assume
- `failure-modes.md` — surface skimming, plausibility bias, scope creep, overconfidence, not shipping

### Composed (3)
- `builder-website.md` — builder + web-dev + planning + code-review + shipping + adversarial + failure-modes
- `code-reviewer.md` — general + code-review + adversarial + structured-output + failure-modes
- `debugger.md` — general + debugging + structured-output + failure-modes

## Key decisions
- Modules are 200-800 words. Longer = split.
- Framework-agnostic. No XML, no tool references, no file paths.
- Self-contained. Each module makes sense alone.
- Composable. Stack base + tasks + domains + patterns for any profile.
- Pre-built compositions for the most common profiles.
- Backed up originals to `/Volumes/T5/skills-prompts-backup-20260519/` (6GB).

## The pattern that survived best
The "adversarial stance" pattern appeared in nearly every code review prompt
across all frameworks. The best articulation: "Assume defects exist. Your
starting hypothesis: this code has bugs. Find them." Paired with failure mode
awareness: "Don't stop at surface issues. Don't accept plausible-looking logic
without tracing edge cases. Don't downgrade findings to be polite."

## What didn't transfer
Domain-specific agent prompts (financial services, legal practice) were too
tightly coupled to their ecosystems. The patterns within them (meeting prep,
model building, stakeholder summaries) were extracted as general skills
(`exec-brief`, `decision-escalation`) rather than prompt modules.
