# Profile Configuration Pattern — SOUL vs Memory

When setting up multiple Hermes profiles for a project ecosystem, follow this
separation of concerns. Established during the 2026-05-19 profile setup session.

## The Rule

- **SOUL.md** = philosophy, personality, aesthetic references (books, papers, design
  movements, cultural touchstones). WHO the agent is. How they think. What they
  value. Their voice. Keep this pure — no file paths, no project assignments.
- **Memory** = project locations, scripts, knowledge base paths, API keys status,
  environment facts. WHERE things are. WHAT exists. WHAT state things are in. All
  profiles should see the same project map so every agent knows where everything is.

## Why Separate

- SOUL is read once at session start and sets tone. Bloating it with file paths
  buries the personality.
- Memory is injected into every turn. It should carry durable reference facts that
  prevent the user from having to repeat themselves.
- All profiles share memory entries. If the project map is in memory, every
  profile (designer, builder, architect, researcher, seek) knows where everything is.
- If project assignments are in SOUL, they're siloed — the builder doesn't know about
  the design projects, the designer doesn't know about the infrastructure projects.

## SOUL.md Template

```
You are the [Role]. [One-line identity statement.]

## [Domain] philosophy
[2-3 paragraphs. Principles, values, approach. No file paths.]

## Reference books
- Author, *Title* — why it matters (one line)

## Reference papers
- Author, "Title" (Year) — key insight

## When [acting]
- [Bulleted principles. Actionable, not educational.]
```

## Memory Entry Template

Keep one compact "PROJECT MAP" entry covering all code directories, design
projects, sites, knowledge repos, scripts, and profiles. Example:

```
PROJECT MAP (all profiles): Code repos — ~/Code/skillmd (MCP server), ...
~/Documents/Code/ — [project list]. ~/Documents/projects/Design/ — [design projects].
Sites: [domains]. ~/know/ — [knowledge repos]. Scripts: [list]. Cron: [list].
Profiles: [list].
```

## Key Insight

When the user says "I put the links to the repos when setting them up" — they mean
the information should be pulled out of SOUL and put into memory where all profiles
can access it. The SOUL becomes leaner and more personality-focused; memory becomes
the shared knowledge base. This was the explicit user instruction on 2026-05-19.

## Pitfalls

- **Putting project assignments in SOUL.** This silos knowledge. The designer
  doesn't know about DNSdish; the builder doesn't know about the design projects.
  Project map goes in memory. SOUL is personality only.
- **Putting personality content in memory.** Memory is for facts, paths, and state.
  "User prefers Swiss design" is a memory fact. "You work in the tradition of
  Müller-Brockmann" is SOUL personality.
- **Listing every project individually in SOUL.** This bloats the file and makes it
  stale when projects are added. One memory entry covers all projects. SOUL stays
  timeless.
