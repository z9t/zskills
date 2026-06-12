# Toolkit Packaging After an Audit

After running an agent-usage-audit and generating recommendations, the natural
next step is packaging the fixes into a clean, distributable repo the audited
user can clone and use immediately.

## When to package

- You've identified 3+ concrete fixes from an audit
- The fixes include scripts, templates, or skills the user needs locally
- The user wants them in a GitHub repo they can clone/share

## Repo structure

```
<user>-toolkit/
├── README.md              # Quick install guide, what's-in-here table
├── DEPLOY.md              # Step-by-step deployment checklist
├── .gitignore
├── scripts/               # Runnable tools (ship, snap, report, bootstrap)
├── claude/                # Claude Code config (CLAUDE.md, permissions)
├── skills/                # AI agent skills (SKILL.md + references)
└── reports/               # Audit outputs (report, evals, session analysis)
```

## What to include

**Always include:**
- The audit report itself (the user should see their own data)
- Scripts that replace the top waste patterns (ship, snap, bootstrap)
- Config templates (CLAUDE.md, permissions allowlist)
- A README with install times and estimated savings

**Optionally include:**
- Session analysis digests (know.md, eval.md, summary.json)
- Relevant skills from your library filtered for the user's stack
- The parser script used to generate the analysis

**Always exclude:**
- Raw session data (JSONL, JSON — huge, private)
- Screenshots/binary blobs (200MB+ of PNGs)
- Private keys, tokens, secrets (jack.txt with SSH key = red flag)
- Skills irrelevant to the user's stack (SwiftUI for a Next.js dev)
- Scan artifacts (whiffler/rizzfizz/scrapling raw JSON — noise)

## Deduplication

When merging from multiple source folders (analysis scripts, a0k skills, audit
reports), check for overlap:

| Source | What's there | Duplicate of? | Action |
|--------|-------------|---------------|--------|
| `redkey-ship` | Git add/commit/push | `ship.sh` (standalone bash) | Skip — ship.sh is better |
| `redkey-spinup` | Client bootstrap | `webdev-bootstrap.sh` | Keep both — spinup has cockpit integration |
| Seek `know.md` | Session analysis | Know `know.md` | Skip — same data, different format |
| a0k `swiftui-pro` | iOS dev skill | — | Skip — user does Next.js |

Rule: if two things solve the same problem, keep the better one. If they solve
different aspects of the same problem (generic vs. project-specific), keep both.

## Privacy and security

Before pushing, scan for:
- **Private keys**: `jack.txt` contained an SSH private key. Delete immediately.
- **Tokens/secrets**: `.env` files, `GITHUB_TOKEN=`, API keys. Strip or skip.
- **PII in session data**: Client names in filenames are fine (they're public businesses). Session transcripts with email content are not — they're already excluded by skipping raw JSONL.
- **Screenshots**: Large binary files that bloat the repo and may contain PII.

## The three-folder merge pattern

This session combined artifacts from three source directories:

1. `SessionFiles/analysis/redkey-scripts/` → scripts that replace waste patterns
2. `SessionFiles/analysis/a0k_skills4u/` → skills filtered for user relevance
3. `redkey-audit/` → reports (audit report + evals, skipping screenshots)

Plus a fourth: `SessionFiles/analysis/{know,seek}/` → session analysis digests.

The merge process:
1. List all files in each source
2. Read each to understand purpose
3. Map against what's already in the toolkit
4. Copy unique + useful files, skip the rest
5. Update README with new additions
6. Commit with a clear message listing what was added and skipped
