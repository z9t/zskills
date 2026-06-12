# Multi-Profile Setup Workflow

Step-by-step for setting up a multi-profile Hermes deployment with shared
memory and per-profile SOUL.md. Derived from the Seek ecosystem setup
(designer, builder, architect, animator, research profiles).

## 1. Create Profiles

```bash
hermes profile create designer
hermes profile create builder
hermes profile create architect
hermes profile create animator
hermes profile create research
```

## 2. Survey All Projects

Map every code repo, knowledge directory, and deployed site on the machine:

```bash
find ~/Code ~/Documents/Code ~/know -maxdepth 1 -type d
```

Read README.md or AGENTS.md for each project to understand what it does.
Capture a one-line description.

## 3. Write SOUL.md per Profile

Each SOUL.md should be ~2-4KB. Structure:

```
You are the [Role]. [One-sentence identity statement.]

## [Domain] philosophy
[3-5 paragraphs on principles, approach, what good looks like]

## Primary tools
- `/path/to/project/` — one-line description
- `/path/to/project/` — one-line description
(3-5 items max — keep it compact)

## Reference books
- Author, *Title* — why it matters

## Reference papers
- Author, "Title" (year) — relevance

## When [doing the thing]
- [operating rule]
- [operating rule]
```

## 4. Build Consolidated Memory

Create one dense project-map entry covering all repos, then remove
redundant narrow entries. Target 60-80% memory utilisation — leave
room for future entries.

Example compact format:
```
PROJECT MAP (all profiles): Code repos — ~/Code/skillmd (MCP server),
~/Code/agent-harness. ~/Documents/Code/ — [list with one-liners].
Sites: [list]. ~/know/ — [list]. Scripts: [list]. Profiles: [list].
```

## 5. Verify

- Each profile loads without errors: `hermes -p designer -q "hello"`
- Memory is visible: check with memory tool in-session
- SOUL.md personality is active: ask "who are you"

## Pitfalls

- **Do not put exhaustive project lists in SOUL.md.** They bloat the prompt
  and dilute the personality content. Put them in memory.
- **Do not silo projects to individual profiles.** All profiles see all
  memory. A designer may need the code repos. A builder may need the design
  folder.
- **Memory at >95% is too full.** Consolidate aggressively before adding.
- **SOUL.md files should be 2-4KB.** If one is >5KB, it's too long — move
  content to memory or a reference doc.
- **Keep primary tools to 3-5 items.** More than that and nothing stands out.
