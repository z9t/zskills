# Red-Key Memory Architecture

Observed in Red-Key's Claude Code data (user "Jack", web design agency, May 2026).
This is the best example of agent-maintained project memory found in wild session data.

## Memory file structure

Every memory file uses YAML frontmatter with a consistent taxonomy:

```markdown
---
name: feedback-vercel-env-pull
description: Never use vercel env pull — use env-tools MCP instead
type: feedback
originSessionId: 91be7237-dcf5-48ed-bd0c-5fa0065f1ecf
---
Body text with rationale + application instructions.
```

## Type taxonomy

| type | Purpose | Example |
|------|---------|---------|
| `feedback` | Lesson learned, anti-pattern, correction | "Never use vercel env pull" |
| `project` | Work completed, status, scope | "PA cockpit integration — completed" |
| `reference` | Architecture doc, external API details | "Cockpit VIEW_CATALOG patterns" |
| `user` | Personal contacts, preferences | "Dad's contact details" |

This taxonomy is simple, covers the four natural categories, and is consistently applied across 37+ memory files.

## Provenance

Every memory carries `originSessionId` — the UUID of the Claude session where it was created.
This makes every piece of agent knowledge auditable back to the conversation that produced it.
Compare to raw memory entries without provenance: you can't verify, update, or challenge the
claim without knowing where it came from.

## Wikilinks

Memories cross-reference each other with wikilink syntax:

```markdown
See also [[reference-cockpit-architecture]].
...use [[feedback-cockpit-patterns]] store adapter bridge pattern.
```

This creates a navigable knowledge graph within Claude Code's `memory/` directories. Each
project's `MEMORY.md` acts as a table-of-contents index into detailed memory files.

## Living documentation

Project memories are updated when things change, not static archives:
- `project_pa_cockpit_integration.md` — "Status: Complete (as of 2026-05-03)"
- `project_data_backfill_plan.md` — "Status: Complete... All 5 phases shipped"
- Lines like "No further implementation needed" and "If PA features need extending, edit..."

The agent revisits and updates these files over multiple sessions. They're working documents,
not one-and-done snapshots.

## Project scope

Each client project has its own `memory/` directory under `.claude/projects/<encoded-path>/memory/`,
plus a root-level `MEMORY.md` index. The PM project (central business ops) has the richest
memory — 13 files covering architecture, feedback, project status, contacts, and integration.

## What Max's system could adopt

1. `type` taxonomy on memory entries (feedback/project/reference/user)
2. `originSessionId` provenance on every memory
3. Wikilink cross-references between memories
4. Status markers on project memories ("Complete", "In progress", "Blocked")
5. Per-project memory directories with a root MEMORY.md index
