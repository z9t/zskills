# Locations Section Pattern for Agent SOUL.md

## When to use

Every profile that needs the agent to know where things live on disk should have a `## Locations` section in their SOUL.md. This is especially important for:

- Primary profiles (seek, soop, builder) that touch many projects
- Knowledge profiles (knowall, noel-knowall) that need to find docs and databases
- Research profiles that need to find paper libraries, indexes, and APIs
- Any profile whose value depends on knowing where things are

## Structure

A flat list of `- **Label:** path — brief context` entries. Group related paths together.

## Required entries per profile type

### Primary assistant (seek)
```
- **Config:** ~/.hermes/profiles/seek/
- **Skills:** ~/.hermes/profiles/seek/skills/ + ~/Code/skillmd/library/skills/ (hub on z9t-hub: /srv/...)
- **Projects:** ~/Documents/Code/ (project1, project2, ...)
- **Knowledge:** ~/know/ (hermes-ref, research, profiles, fleet)
- **Fleet data:** ~/know/fleet/data/ on z9t-hub
- **NotebookLM MCP:** http://100.123.250.84:18028/mcp
- **Profiles doc:** ~/know/profiles/PROFILES.md
- **Sessions:** ~/.hermes/sessions/ (JSON) + ~/.hermes/state.db (SQLite)
```

### Knowledge curator / knowall
```
- **Local knowledge:** ~/know/hermes-ref/
- **Fleet data (z9t-hub):** ~/know/fleet/data/
- **Profiles directory:** ~/know/profiles/PROFILES.md
- **Research:** ~/know/research/
- **NotebookLM:** http://100.123.250.84:18028/mcp
- **qmd index:** ~/.npm-global/bin/qmd (collections: know, code, projects)
```

### Builder / developer
```
- **Config:** ~/.hermes/profiles/<name>/
- **Code:** ~/Documents/Code/ (list relevant repos)
- **Kanban cards:** Local board or z9t-hub board
- **SkillMD library:** ~/Code/skillmd/library/scripts/
```

### Research
```
- **Paper library:** ~/know/max_knowall/AI_Research/Papers/
- **Research reports:** ~/know/research/
- **NotebookLM:** Hermes notebook + AI papers notebooks
- **arXiv, Sci-Hub, Anna's Archive** for paper access
```

## What NOT to include

- File paths the agent never uses (e.g., system library paths)
- Transient paths (sandbox HOME, temp directories)
- Network paths that change frequently (unless the protocol is documented)

## Maintenance

Update the Locations section whenever:
- A project moves or is renamed
- A new knowledge base is added
- An MCP endpoint changes
- A new tool/index becomes available

The section is the agent's mental map. Outdated locations are worse than none.
