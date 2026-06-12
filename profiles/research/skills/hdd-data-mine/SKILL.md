---
name: hdd_data_mine
description: Use when the user asks to mine, index, sweep, crawl, or fully inventory an attached HDD or large local folder using scan_boop, crawl_boop, and datamine_boop. Runs a metadata-first scan -> crawl -> datamine pipeline with resumable frontier state and JSON/JSONL outputs.
---

# hdd_data_mine

Run the three-BOOP HDD sweep for deep folder coverage.

## Rules

- Treat the named root path as a hard constraint. If it does not exist, report that and stop.
- Stay metadata-first by default: paths, kind, size, mtime, depth, parent, hashes only when explicitly requested.
- Do not dump raw file/session bodies into chat or reports.
- Use `scan_boop` first, then `crawl_boop`, then `datamine_boop`.
- Use a persistent workspace/state directory so another worker can resume.
- Prefer JSON outputs from the BOOPs; preserve manifest and handoff files.

## Locate Commands

Prefer commands on `PATH`; otherwise use repo-local paths. Define command
variables and use those throughout:

```bash
SCAN="$(command -v scan_boop || true)"
CRAWL="$(command -v crawl_boop || true)"
DATAMINE="$(command -v datamine_boop || true)"

[ -n "$SCAN" ] || SCAN=~/Documents/Code/soop/boops/scan_boop/scan_boop
[ -n "$CRAWL" ] || CRAWL=~/Documents/Code/soop/boops/crawl_boop/crawl_boop
[ -n "$DATAMINE" ] || DATAMINE=~/Documents/Code/soop/boops/datamine_boop/datamine_boop
```

Confirm they exist:

```bash
[ -x "$SCAN" ] && [ -x "$CRAWL" ] && [ -x "$DATAMINE" ]
```

If those are missing, use the bundled runner in this skill. Try Codex first,
then the agents mirror:

```bash
~/.codex/skills/hdd_data_mine/scripts/hdd_data_mine
~/.agents/skills/hdd_data_mine/scripts/hdd_data_mine
```

Do not invent a replacement crawler. If the BOOPs and bundled runner are all
missing, report the missing paths.

## Bundled Runner

The bundled runner performs scan -> crawl -> datamine and exports a final
manifest:

```bash
~/.codex/skills/hdd_data_mine/scripts/hdd_data_mine /path/to/attached/hdd
```

Use an explicit workspace for long or resumable runs:

```bash
~/.codex/skills/hdd_data_mine/scripts/hdd_data_mine /path/to/attached/hdd \
  --workspace ~/know/hdd_data_mine/AA
```

If the run stops early, rerun the same command with the same `--workspace`.

## Standard Sweep

Set variables first:

```bash
ROOT=/path/to/attached/hdd
WORK=~/know/hdd_data_mine/$(basename "$ROOT")-$(date -u +%Y%m%dT%H%M%SZ)
mkdir -p "$WORK"
```

Run scan:

```bash
"$SCAN" seed --workspace "$WORK" "$ROOT"
"$SCAN" mine --workspace "$WORK" --lease-limit 100
"$SCAN" handoff --workspace "$WORK" --seed-next
```

Take the `next_run_id` from the handoff JSON and run crawl:

```bash
"$CRAWL" mine --workspace "$WORK" --run-id "$CRAWL_RUN" --lease-limit 250
"$CRAWL" handoff --workspace "$WORK" --run-id "$CRAWL_RUN" --seed-next
```

Take the `next_run_id` from the crawl handoff and run datamine:

```bash
"$DATAMINE" mine --workspace "$WORK" --run-id "$DATAMINE_RUN" --lease-limit 500
"$DATAMINE" export --workspace "$WORK" --run-id "$DATAMINE_RUN" --out "$WORK/datamine-manifest.jsonl"
```

Repeat `mine` for any mode while `status` shows pending rows:

```bash
"$SCAN" status --workspace "$WORK"
"$CRAWL" status --workspace "$WORK" --run-id "$CRAWL_RUN"
"$DATAMINE" status --workspace "$WORK" --run-id "$DATAMINE_RUN"
```

## Parallel Workers

It is safe to run more than one miner against the same workspace/run because leases are stored in SQLite:

```bash
"$DATAMINE" mine --workspace "$WORK" --run-id "$DATAMINE_RUN" --worker-id worker-a --lease-limit 500
"$DATAMINE" mine --workspace "$WORK" --run-id "$DATAMINE_RUN" --worker-id worker-b --lease-limit 500
```

Use `--lease-timeout-seconds` to reclaim abandoned work if a worker dies.

For very large HDD datamine phases, prefer one worker with a larger
`--lease-limit` before adding parallel helpers. SQLite write contention can
surface as transient `database is locked` failures under parallel load. If that
happens, first verify no other `datamine` worker is alive, then try a single
worker with `--lease-timeout-seconds` to reclaim stale leases before touching
the database directly.

The bundled single-worker resume helper implements that safer loop:

```bash
~/.codex/skills/hdd_data_mine/scripts/datamine_resume_single_worker \
  --workspace ~/know/hdd_data_mine/AA \
  --run-id datamine_20260514T124917Z_b1251cf9 \
  --lease-limit 3000 \
  --lease-timeout-seconds 60
```

## Manifest Analysis

After a datamine export, use the bundled metadata-only analyzer to identify
project/session/eval import candidates without opening source file bodies:

```bash
~/.codex/skills/hdd_data_mine/scripts/analyze_manifest \
  --manifest ~/know/hdd_data_mine/AA/hdd-data-mine-manifest.jsonl \
  --out-dir ~/know/hdd_data_mine/AA/analysis
```

It writes compact JSON/Markdown reports for project information locations,
eval-gap candidates, and import-priority roots. Keep these reports metadata-only:
paths, kind, size, mtime, depth, root, extension, and bounded samples.

## Final Report

Report only:

- root path
- workspace path
- manifest path
- row count
- deepest completed depth
- pending/failed shard counts
- next recommended command if incomplete

Do not paste the manifest contents unless the user asks for a narrow excerpt.
