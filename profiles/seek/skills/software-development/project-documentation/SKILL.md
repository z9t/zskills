---
name: project-documentation
description: Create and maintain project documentation — vision docs, READMEs, roadmaps. Use when setting up a new project, auditing existing docs, or the user asks for project overviews.
version: 1.0.0
author: Seek
license: MIT
platforms: [macos, linux]
metadata:
  hermes:
    tags: [documentation, project-management, onboarding]
    related_skills: [plan, writing-plans]
---

# Project Documentation

Create clean, maintainable project documentation. Each project should have a README.md (external-facing) and optionally a PROJECT_VISION.md (internal-facing).

## PROJECT_VISION.md Template

For each project, create a concise vision doc at the project root:

```markdown
# project-name — Project Vision

## What It Is
One-line description of the project's purpose.

## Current State
What works, what's been tested, recent milestones.

## Where It's Going
The next milestone, the north star goal.

## Known Blockers
What's stopping progress. Links to issues or eval findings.
```

Keep each section to 1-3 sentences. This is not a novel — it's a quick reference for any agent or human to understand the project in 30 seconds.

## When to create

- **New project**: create README.md (what, why, how to run) + PROJECT_VISION.md (state, goal, blockers)
- **Existing project with stale docs**: audit the doc directory for redundant/outdated files, archive eval cruft, rewrite PROJECT_VISION.md
- **During QA/Stage 00**: after validating a command spec, update PROJECT_VISION.md with verified state

## Doc structure conventions

```
project-root/
├── README.md            # Human-facing: what, how to run, dependencies
├── PROJECT_VISION.md    # Agent-facing: what, state, goal, blockers
├── ROADMAP.md           # Optional: phased plan with dates
├── eval/                # QA eval results (can be noisy — ignore for project overview)
└── docs/                # Extended documentation
```

### Verification checklist

After writing any doc, always check against existing READMEs and ROADMAPs. If they disagree, flag the discrepancy.

## PROJECT_VISION.md Files

Absorbed from the now-archived `project-vision-docs` skill. A PROJECT_VISION.md is a compact, aspirational document defining a project's purpose, architecture, and trade-offs — the "what, why, and how not."

### When to Write

- Starting a new project that will have multiple contributors
- A project has drifted from its original purpose and needs re-grounding
- An existing README is aspirational/outdated and needs a reality check
- User says "write a vision doc", "what's the goal of this project", or references a `PROJECT_VISION.md`

### Required Sections

1. **Name** — what it's called
2. **One-liner** — single sentence: what it does and who it's for
3. **Backstory** — the problem that prompted the project, why existing solutions don't fit
4. **What it does** — key features, intended use, scope boundaries

### Writing Tips

- **Existing READMEs are often aspirational or outdated.** The user's own description of a project usually trumps the README, especially for projects that have evolved.
- **Check for conflicts** between the vision doc and existing README/ROADMAP. Flag discrepancies.
- **Cross-reference for accuracy.** After writing, diff against the project's actual code, `package.json`, and any CI config to ensure the vision matches reality.
- **Keep to one page.** Vision docs longer than that lose their purpose as a quick-grounding reference.

### Large Context File Tips

When the source material is >2MB (Codex chat exports, large markdown dumps):

```bash
# Find section headers (fast)
grep -n '^## ' <file>
# Find specific project mentions
grep -oi '# project-name\\|goal\\|behavior' <file> | sort -u
# Extract a specific section by line number
sed -n '7359,7600p' <file>
```

## Project Starters

Pre-built project scaffolds for common project types. Copy a shell, rename

### Useful project documentation signals

- User says "it came up with 937 results" — too many stale docs, need to canonise
- Blockers change after a Stage 00 pass
- Project pivots to a new goal
- After a major milestone

## How to survey a project directory

When asked to write or update project docs, first survey what exists:

```bash
# Check for key doc files
ls ROADMAP.md README.md PROJECT_VISION.md 2>&1

# List all .md files excluding eval/, node_modules/, .git/
find . -maxdepth 2 -name '*.md' -not -path '*/eval/*' -not -path '*/node_modules/*' -not -path '*/.git/*' | sort

# Check what the README says (first 3 lines)
head -3 README.md
```

This surfaces stale vs current docs. Projects with heavy eval history (like a-eyes_mk2) will have hundreds of eval documents — exclude those dirs and focus on root-level docs.

## Linking to Kanban / Stage workflow

When writing vision docs as part of a Stage 00 pipeline:
- Start with the existing ROADMAP (if any) as a baseline
- Survey the actual project dir (exclude eval/ cruft)
- Write PROJECT_VISION.md as the canonical current-state doc
- After Stage 00 sign-off, update the vision doc with any spec corrections
- The next Kanban round (Stage 01 build) should reference the PROJECT_VISION as direction + the approved spec as the actionable contract

Projects that complete the full Stage pipeline (spec → verify → approve → sign-off) should have their PROJECT_VISION.md refreshed to reflect the approved spec's constraints.

## Menu bar app icons in project vision

When a project's vision includes a macOS menu bar app with a branded emoji icon, document the icon choice and state mapping in the vision doc. Common multi-state patterns:
- **Pidge**: dove of peace 🕊 — server active indicator. Optional — core bus works without server.
- **A-Eyes**: sunglasses 🕶 when idle (server up, nobody connected), eyes 👀 when an agent is viewing the screen.
- Both use NSImage template rendering at 22×18px for light/dark mode adaptation.

Store the render script in `scripts/render-menubar-icon.swift` so it can be regenerated.

## Batch documentation patterns

When writing PROJECT_VISION.md for a batch of projects (as during a Stage 00 pipeline), use a structured dict to keep them consistent:

```python
projects = {
    "project-name": {
        "path": "/path/to/project",
        "what": "One-line description",
        "state": "What works now",
        "goal": "Where it's going",
        "bl": "What's blocking"
    },
}
```

Write one file per project with the same template. This keeps all visions consistent in format while letting each have unique content.

For related project families (e.g., web scraper variants like 200ok, o0k, MetaSeek, receiverer), note the family relationship in each vision doc so the shared vision is visible alongside each project's specific role.

## Using external context sources

Codex chat session exports, iCloud Drive docs, and large markdown transcript files may contain richer project context than what's in the project repo itself. When writing or updating vision docs:

1. Check for CodexChatmdfiles in `~/know/CodexChatmdfiles/` matching the project name
2. Check iCloud Drive for project master docs
3. Extract key sections (goal, behavior rules, pipeline design) rather than reading the whole file
4. Fold extracted context into the PROJECT_VISION.md sections

## Project Discovery — Finding Active Projects

When asked to identify the active project portfolio, do NOT trust auto-generated manifests (e.g., git mtime scans). They produce noise — reference clones, dormant repos, not-our-code. Start with the filesystem:

```bash
# Find recently modified project dirs (last 14 days)
find /Users/max/Documents/Code -maxdepth 1 -type d -newer /some/reference/file -exec stat -f "%Sm %N" {} \; | sort

# List all project dirs with last-modified timestamps
for d in /Users/max/Documents/Code/*/ /Users/max/code/*/; do
  [ -d "$d" ] && echo "$(stat -f '%Sm' "$d") $d"
done | sort -r
```

Workflow:
1. **Filesystem first** — `ls`, `stat`, `find` with mtime. What's actually on disk?
2. **Cross-reference memory** — memory should have the definitive project list. If it's stale, update it.
3. **Cross-reference session history** — `session_search` for project names to confirm activity.
4. **Present, don't ask** — show the user what you found, don't make them enumerate their own projects.
5. **Identify sub-components** — recognize when a directory is a sub-component of a larger project (SOOPBAR → soop, supe → soop, poolette → auth-dish). Don't list sub-components as separate projects.
6. **Note consolidations** — projects that have been absorbed should be flagged as NOT separate (200ok → receiverer, o0k → receiverer).

Memory should hold ONE definitive project list entry. Don't scatter project info across multiple memory entries — consolidate.

## Known pitfalls

- **Auto-generated manifests are garbage**: Git mtime scans (like the Portfolio MVP manifest) include reference clones, dormant repos, and not-our-code. Never present a raw manifest as the project list. Always vet against filesystem + memory + what you actually know.
- **Don't ask the user to enumerate their projects**: If you've worked on their projects, you should know them. Look at the filesystem. Check your memory. Only ask if something is genuinely ambiguous.
- **Sub-components aren't separate projects**: SOOPBAR is a menu bar component of soop, not a separate project. supe is a sub-component of soop, not standalone. Recognize the hierarchy.

## References

- `references/project-portfolio.md` — definitive active project list. Update when projects are added, absorbed, or deprecated.

- **Eval cruft**: Projects with extensive eval history (e.g., a-eyes_mk2) accumulate hundreds of eval documents. Don't include these in project overviews. Focus on README, PROJECT_VISION, ROADMAP, and DESIGN docs.
- **Multiple READMEs**: Some projects accumulate README.md files in subdirectories. The root README.md should be the canonical one.
- **ROADMAP vs PROJECT_VISION**: ROADMAP is phased/gated plan. PROJECT_VISION is the current state + direction. Both can coexist, but PROJECT_VISION should be updated more frequently.
- **READMEs can be aspirational, not accurate**: A README written months ago may describe what the project was *supposed* to be, not what it *is*. Always cross-reference against code structure and user-provided context.
- **User corrections should update the doc**: If the user corrects your framing of a project, update the vision doc immediately. The correction is more valuable than being right the first time.
- **Be careful about project identity**: Don't conflate unrelated projects. For example, LLMIA (agent eval ladder) is entirely separate from the scraper family (200ok, o0k, etc.) even though they share a code directory. Verify what a project actually is before grouping it.
- **Don't merge or combine data without asking**: When working with multiple source files or datasets, keep them separate unless the user explicitly asks you to merge. Each source should trace back to its origin. This applies to project documentation too — don't combine READMEs, gallery URL lists, or eval results from different projects into a single file without approval.
- **Don't speak with certainty about what you haven't verified**: When describing what a project does, README claims are hypotheses, not facts. The user's description of their own project always beats a README you skimmed. If you frame a project wrong (pidge as "browser automation" when it's "Agent Bus data transport layer"), that's worse than saying "I'm not sure." Before asserting anything about a project's identity, verify against: (1) what the user says it is, (2) what the README/ROADMAP says, (3) what the code structure reveals. If those conflict, flag the discrepancy rather than picking one.
- **Pitch is for specific claims, not all uncertainty**: Don't over-correct and hedge everything. The distinction is between "I verified this" vs "I'm assuming this." If you read a README and synthesised from it, say so. If you're guessing, say so. The user trusts your explicit uncertainty more than your confident wrong answer.
