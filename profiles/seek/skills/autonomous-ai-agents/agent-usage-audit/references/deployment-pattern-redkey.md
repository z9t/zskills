# Deployment Pattern: Audit → Package → Deploy

Concrete example from the May 2026 RedKey Digital audit. When an audit produces
actionable waste findings, don't stop at the report — package the fixes into a
self-contained toolkit the operator can install in 5 minutes.

## The Pattern

```
Phase 1: AUDIT (agent-usage-audit skill)
  → Parse session data, find waste patterns
  → Produce quantified report with recommendations

Phase 2: PACKAGE (this reference)
  → For each Priority 1 finding, build a script/template/config
  → Bundle into a clean git repo with README + DEPLOY.md
  → Structure: scripts/ claude/ skills/ templates/

Phase 3: DEPLOY
  → Push to private GitHub repo
  → Operator clones, runs 5-minute install
  → Each tool replaces a specific waste pattern
```

## RedKey Example: What We Built

| Finding (from audit) | Count | Solution | File |
|---------------------|-------|----------|------|
| "commit push everything" | 107 | Single `/ship` command | `scripts/ship.sh` |
| `/clear` + re-explain | 93 | Project context template | `claude/CLAUDE.md` |
| One-word confirms | 154 | Permission allowlist config | `claude/permissions.md` |
| Repeated project setup | ~22 clients | Bootstrap script | `scripts/webdev-bootstrap.sh` |

## Packaging Rules

1. **One script per waste pattern.** Each script has a single clear purpose.
2. **5-minute install.** README shows copy-paste commands. No build step.
3. **CLAUDE.md template is critical.** It's the highest-ROI single file — stops
   context thrashing across ALL future sessions.
4. **Permission allowlist is a doc, not a script.** Claude Code permissions are
   JSON config the operator pastes into their settings. Write it as a guide with
   tiered adoption (Week 1 read-only → Week 2 writes → Week 3 full trust).
5. **Include the audit skill itself.** The operator can re-run the audit on
   their own data anytime.

## File Structure Convention

```
<toolkit-name>/
├── README.md           # What it is, 5-min install, savings estimate
├── DEPLOY.md           # Step-by-step checklist for the operator
├── scripts/            # Executable scripts (ship, bootstrap, etc.)
├── claude/             # Claude Code config files (CLAUDE.md, permissions)
├── skills/             # Copy of agent-usage-audit for self-audit
└── templates/          # Optional: project scaffolds, boilerplate
```

## Filesystem Mining (Phase 2.5)

Between audit and packaging, check the user's filesystem for related work
that should go into the toolkit. The audit itself often produces scripts and
reports that live in session folders — not the toolkit yet.

**Where to look:**
- `~/Documents/SessionFiles/analysis/<project>-scripts/` — scripts generated during audit
- `~/Documents/<project>-audit/` — audit reports, per-site evals, pipeline data
- `~/.hermes/scripts/` — any scripts built during the audit session

**What to include (add to `reports/` if useful):**
- The main audit report (`.md`) — operator may want to reference it
- Per-site evaluations (`.md`) — detailed findings for each client/project
- Pipeline summary (`.json`) — metadata about what was scanned
- Tool-level evaluations — which scanners found what

**Deduplication checklist:**
Already-in-toolkit scripts vs filesystem scripts — compare, don't double-add.
| Filesystem script | Duplicate of toolkit? | Action |
|-------------------|----------------------|--------|
| `redkey-ship` | `ship.sh` (same purpose, different impl) | Skip — toolkit version is simpler |
| `redkey-spinup` | `webdev-bootstrap.sh` (different: cockpit integration) | Include both |
| `redkey-context` | `CLAUDE.md` template (different: auto-generator vs template) | Include |
| `redkey-snap` | Not in toolkit | Include |
| `redkey-report` | Not in toolkit | Include |

**Strictly exclude:**
- Private keys, API tokens, secrets (`jack.txt` had an SSH private key)
- Screenshots (`.png` — binary bloat, 200MB+ for 19 sites)
- Raw scan data (whiffler `.json`, scrapling `.html` — heavy, not actionable)
- Session transcripts or command history (privacy)

## GitHub Delivery

- **Private repo** is fine if operators share private repo access
- **Repo name**: `<operator>-toolkit` or `<project>-toolkit`
- **Commit message**: reference the audit date and projects analysed
- **SSH clone URL** in README (operators likely have SSH keys set up)
- **Two-commit strategy**: first commit = core toolkit (scripts, claude/, skills/); second commit = reports + filesystem finds (clear separation)
