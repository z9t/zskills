---
name: context-gathering
description: Discover and verify information about the user's environment — active projects, profiles, infrastructure — from existing databases and the filesystem before asking the user. Use when asked "what projects are active?", "what do we have?", "find me X", or any time you'd otherwise ask the user to list things they expect you to already know.
version: 1.0.0
platforms: [macos, linux]
metadata:
  hermes:
    tags: [discovery, research, projects, profiles, filesystem, databases, inventory]
---

# Context Gathering

Before asking the user "what projects exist?" or "what profiles do we have?",
check the data sources that already contain the answer. The user has invested
in building databases, inventories, and QA reports — use them.

## The Rule

**Never ask the user to list things that are already documented on disk.**
Check databases first, filesystem second, session history third. Only ask
when all three are exhausted.

## Discovery Order

### 1. Check Existing Inventory Files

The user maintains project inventories from QA evaluation runs. These are the
FASTEST path to a curated project list:

```
~/Documents/Code/portfolio-lap-inventory-*.json    — QA-verified project inventory
~/Documents/Code/ongoing-projects-*.json            — Second-lap results with test status
~/Documents/Code/ongoing-projects-next-phase-*.md   — Rollup with status and routing
~/Documents/Code/portfolio-mvp-review-*/FINAL-*.md  — soop's final synthesis
```

These files were produced by soop + qa-eval after thorough evaluation.
They contain: project names, paths, test counts, dirty tree status, readiness
scores, lead assignments, and verification evidence.

**Read them first.** They answer "what's active?" in seconds.

### 2. Check the Filesystem

If inventory files are stale or missing, check directories directly:

```bash
# Projects on this machine
ls -1 ~/Documents/Code/
ls -1 ~/code/

# Filter to actual project directories (not .json/.md/.zip files)
# Look for directories with .git/, tests/, src/, or package.json

# Check modification times to find active ones
find ~/Documents/Code -maxdepth 1 -type d -newer <reference-file> | sort
```

### 3. Check Session History

For projects or profiles NOT in inventory files, search session history:

```
session_search(query="project name OR profile creation OR 'active projects'")
```

### 4. Ask the User — Only for Gaps

After exhausting 1-3, present what you found and ask ONLY about:
- Projects you couldn't find
- Projects whose status is unclear
- Naming contradictions (two different names for same thing)

**Never ask "what projects do we have?"** — that's what steps 1-3 answer.

## Common Pitfalls

- **Git manifest auto-generation is garbage.** The Portfolio MVP manifest was
  generated from git mtime and included skinwalker, iTerm2-Color-Schemes,
  SelfEvolution, and other repos that aren't the user's projects. If you see
  a JSON manifest, verify it against the QA inventory files before trusting it.

- **Don't confuse sub-components with separate projects.** supe is part of soop.
  SOOPBar is part of soop. poolette was absorbed into auth-dish. When you see
  a repo with a prefix of another project's name, check if it's a sub-component.

- **Projects live in two places.** ~/Documents/Code/ for main projects,
  ~/code/ for secondary/support projects (vibelaw, skillmd, localiser, etc.).
  Check both.

- **Memory is 6,000 chars — not a database.** The in-session memory buffer is
  for critical rules and active facts, not for comprehensive project lists.
  Rely on the org/ tree, inventory files, and OpenViking for durable storage.

- **The user expects you to remember what you built.** When you've spent days
  working on a project (VibeLaw, the scraper consolidation, auth-dish), you
  should recall it exists. Session history is your long-term memory — search it.

## Reference Files

- `references/project-inventory-sources.md` — Known inventory file locations and formats
