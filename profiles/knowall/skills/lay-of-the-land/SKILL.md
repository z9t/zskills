---
name: lay-of-the-land
description: Fleet map for max's two-machine setup — Mac (this host) and z9t-hub (linux). Hosts, how to reach them, where session/eval/HDD work lives, and the SkillMD library scripts that mine and report on all of it.
---

# Lay of the Land

A first-look map. Read this before you start ranging across the filesystem.
It is written from the Mac's perspective; on z, paths translate via `~`.

## Hosts

| alias | hostname | OS | reach |
|-------|----------|----|-------|
| `localhost` / Mac | `MacBookPro` | macOS 25.x | this terminal |
| `z` / `z9t-hub-ts` / `Z` | `z9t-hub` | Ubuntu 24.04 | tailscale (default), `z9t-hub-lan` for LAN |
| `mm` / `macmini` | `z9t-Macmini` | macOS | tailscale, often offline |
| `rend` | `rend` | Windows | tailscale |
| `minidad` | `MiniDad` | macOS | tailscale, often offline |

Tailscale on the Mac should be `up`; `tailscale status` to confirm.
SSH config: `~/.ssh/config`. User on z is `z9t-hub`. Key: `~/.ssh/id_ed25519`.

If `ssh z` times out, `tailscale status` is your first check (the box may be off,
or tailscale may be stopped locally).

## Storage layout — Mac

- `~` — primary working tree. Big, deep, mixed.
- `~/Documents/` — 13 G, 360 k+ files, depth ~27. Contains *migration mirrors*:
  `Codex/`, `Codex/Hermes/HERMES_MIGRATION_*`, `SessionFiles/`, `.auth/`.
  Many paths are recursive `ROOTS/Users/z9t/...` style nested copies.
- `~/Documents/SessionFiles/` — chat session captures, both eval-tagged (`zeval/`)
  and untagged (`raw_chat_sessions/`, `raw/pending/`). The largest single tree.
- `~/max_data/` — explicitly excluded from `hdd_data_mine`
  (hardcoded `EXCLUDED_ABSOLUTE_PATHS` in `datamine`). Treat as sensitive.
- `~/Library/CloudStorage/GoogleDrive-…/My Drive/` — FUSE-mounted Drive.
  Metadata reads are safe (no body download); the `~/Google Drive/` symlink
  resolves there.
- `~/Code/` — small, depth ~8. Includes `~/Code/skillmd/` (this library).
- External: `/Volumes/T5` (1 TB) when attached; the AA HDD is on z, not here.

## Storage layout — z (z9t-hub)

- `~/` — primary working tree (Linux home).
- `~/aa-stage/` — AA HDD content staging area, depth 29. `~/aa-stage/manifests/`
  holds the AA HDD manifest snapshots (e.g. `aa-manifest-20260514-040650.txt`).
- `~/eval/` — 102 k entries, depth 23. The canonical eval workspace.
- `~/z9t/agent-eval-ladder/` — agent eval pipelines and source packs.
- `~/4l8tr-docs/snapshots/<ts>+1000/files/...` — periodic snapshots; nested
  copies of home with their own depth.
- `~/docs/evals/` — eval reports (codex, hermes, evalstamp).
- `~/.hermes/`, `~/.codex/`, `~/.claude/` — agent state. Run history,
  skills, profiles, sessions. Sensitive.
- `~/know/` — analyst's notebook; `~/know/hdd_data_mine/<root>-<ts>/` holds
  past mining workspaces.
- External: AA HDD (`/dev/sdb1`, 932 G exfat). Often plugged in but unmounted;
  mount target is `/media/z9t-hub/AA`. The Z HDD slot is `/dev/sdc` (often
  empty / 0 B).

## Sessions and evals — how they're categorized

Three tiers (the same logic `session-migration-planner` uses):

1. **Eval-direct (Tier A)** — path under `/eval/` or `/evals/` AND a strict
   eval-artifact term (`evalreport`, `evalbrief`, `evalstamp`, `evaluation`,
   `rubric`, `benchmark`, `harness`, `judge`, `score`). Reports, scoring
   sqlite, judges.
2. **Sessions-in-eval (Tier B)** — session-like material *captured under*
   an eval container. Markers: `raw_chat_sessions`, `chat-source-dumps`,
   `session_logs_private`, `agent-chat-history-pack`, `zeval`. These are
   inputs to eval work, not eval artifacts themselves.
3. **Raw sessions (Tier C)** — agent rollouts without eval context.
   Markers: `.codex/sessions`, `.claude/projects`, `.hermes/sessions`,
   `hermes/pastes`.

When asked to "move session files," default to splitting on these tiers
so eval workflows can still find their inputs and raw rollouts don't
contaminate eval indices.

## SkillMD library scripts (this codebase)

Scripts live at `~/Code/skillmd/library/scripts/<name>/`. The MCP server
loads them via `_load_scripts` (each has a `manifest.yaml` + a source file).
Five built so far:

| script | language | purpose |
|--------|----------|---------|
| `index-machine` | bash | One-shot machine snapshot (mount, df, lsblk/diskutil, home top-level, du sizes, optional file tree). Cross-platform. |
| `fleet-index` | bash | Run `index-machine` across hosts (default `localhost z`); collects per-host manifests into one timestamped dir. |
| `depth-probe` | python | Per-immediate-child max depth + entry/file/dir counts. Use to find dirs that exceed a shallow index. |
| `deep-coverage-report` | python | Walk a fleet-deep gather dir and write `DEEP_COVERAGE.md` summary (rows, deepest paths, analysis links). |
| `session-migration-planner` | python | Categorize manifest rows into Tier A/B/C and emit TSVs + dry-run rsync scripts. |

Default outputs:
- `~/manifests/<host>-manifest-<ts>.txt`              (index-machine)
- `~/manifests/fleet/<ts>/`                           (fleet-index)
- `~/manifests/fleet/latest/deep/<host>/<ws>/`        (deep-mine gathers)
- `~/manifests/fleet/latest/deep/DEEP_COVERAGE.md`    (rolled-up summary)
- `~/manifests/fleet/latest/deep/migration-plan/`     (session migration plan)

## Mining tools (the boops)

The 3-stage pipeline (`scan_boop → crawl_boop → datamine_boop`) is the
canonical way to reach the *bottom* of a deep tree. The skill is
`hdd-data-mine` (see `SKILL.md` for the rules). Notes:

- The standalone `scan_boop` / `crawl_boop` / `datamine_boop` binaries are
  **not on PATH** on either host. Use the bundled runner instead.
- **Bundled runner locations:**
  - Mac: `~/.agents/skills/hdd_data_mine/scripts/hdd_data_mine` (executable)
  - z:   `~/.codex/skills/hdd_data_mine/scripts/hdd_data_mine` (executable).
         The `~/.agents` copy on z exists but is **not executable** — use
         `~/.codex` on z.
- Default behavior is **metadata-first**: no file body reads, no hashing
  (`--max-hash-bytes` defaults to 0). Safe to point at Google Drive,
  external HDDs, or other slow filesystems.
- `~/max_data` is hardcoded as out-of-scope. The `HDM_EXCLUDE_PATH` env
  var can override, but don't unless explicitly asked — it is a
  privacy guardrail.
- The reported `deepest_completed_depth` is relative to the datamine
  stage's *seeded* root (a leaf from the crawl stage), not the original
  root. Use `analyze_manifest` or `deep-coverage-report` for the true
  bottom depth.

`analyze_manifest` produces:
- `project-info-locations.md/json` — sessions, archives, planning docs,
  project markers, manifests, html_indexes, databases — top roots per category.
- `import-priority-roots.md/json` — top candidates scored 100 → 10 by signal.
- `eval-gap-candidates.md/json` — eval artifacts in a configured date window.
- `summary.json` — machine-readable rollup.

## Default first moves

When asked to "see the picture" or "map the fleet":

1. `~/Code/skillmd/library/scripts/fleet-index/fleet-index.sh --no-sizes`
   — shallow, fast snapshot of mounts + home top-level on every host.
2. `~/Code/skillmd/library/scripts/depth-probe/depth-probe.py ~/ --min-depth 4`
   — per-child depth survey to find dirs that exceed step 1.
3. For each interesting deep root, run `hdd_data_mine` with
   `--workspace ~/know/hdd_data_mine/<name>-<ts>`.
4. `analyze_manifest --manifest <ws>/hdd-data-mine-manifest.jsonl
                     --out-dir   <ws>/analysis`
5. Gather manifests + analysis into `~/manifests/fleet/<ts>/deep/<host>/<ws>/`.
6. `deep-coverage-report.py` for the rolled-up `DEEP_COVERAGE.md`.
7. If session migration is in scope: `session-migration-planner.py <gather>`
   and review `PLAN.md` + the TSVs before running any rsync.

Do not execute rsync from the generated scripts without first
reviewing the TSVs. `--dry-run` is on by default; removing it is
a deliberate step.

## Conventions and gotchas

- **Never** drop file bodies into chat or reports. Metadata only.
- Manifests are JSONL; one row per filesystem entry. Keys: `path`, `kind`,
  `size`, `mtime`, `depth` (datamine-relative), `parent`, `root`, `run_id`.
- Workspaces are resumable via SQLite leases. Re-running with the same
  `--workspace` continues. Use `datamine_resume_single_worker` if lease
  contention surfaces under parallel load.
- Always quote `Google Drive` paths (space in the alias); prefer the
  expanded `~/Library/CloudStorage/...` path for scripts.
- macOS `find` lacks GNU's `-printf`. Cross-platform scripts here use
  Python or POSIX `find` to stay portable.
- `du -sh` on `~` on either host is slow but bounded; default planner
  outputs include it because it is the most useful single number.
- Memory: long-running fleet sweeps can take 1–2 hours when including
  `aa-stage`, `eval`, and Mac `Documents`. Kick them off with `nohup` +
  background jobs and use a waiter loop rather than chained sleeps.

## Memory hooks (existing notes)

These records already exist in auto-memory and inform priorities:

- AA HDD manifest format and capture location (`~/aa-stage/manifests/`).
- DNSdish, OpenViking, soop.work — active projects, not directly part
  of the inventory work but they shape `~/Code/` and `~/Documents/Code/`.
- `dnsdish-development`, `openviking-schema`, `project_soop_work` —
  see `~/.claude/projects/-Users-max/memory/MEMORY.md`.

End.
