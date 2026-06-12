# State DB Fragmentation — Sessions Split Across Profiles

## Discovery (2026-05-24)

Hermes stores sessions in **profile-specific state.db files**, not a single central store. When you run `hermes sessions list` or `hermes chat --resume`, you only see sessions from the **active profile's state.db**.

A session run under `qa-eval` won't appear when you list sessions under `builder`. The root `~/.hermes/state.db` also exists and has its own set of sessions.

## All Profile State DBs on Max

| Profile | State DB Path | Typical Sessions |
|---------|---------------|-----------------|
| root (default) | ~/.hermes/state.db | 400+ |
| seek | ~/.hermes/profiles/seek/state.db | 350+ |
| builder | ~/.hermes/profiles/builder/state.db | 440+ (merged) |
| qa-eval | ~/.hermes/profiles/qa-eval/state.db | 317 |
| architect | ~/.hermes/profiles/architect/state.db | 655 |
| designer | ~/.hermes/profiles/designer/state.db | 300 |
| knowall | ~/.hermes/profiles/knowall/state.db | 297 |
| soop | ~/.hermes/profiles/soop/state.db | 81 |
| research | ~/.hermes/profiles/research/state.db | 289 |

## Finding Sessions Across All DBs

Use `hermes-session-search <keyword>` (at `~/.local/bin/hermes-session-search`). It searches ALL state.dbs in parallel and shows which profile holds each match.

Example:
```bash
hermes-session-search "awwwards"    # finds in all DBs
```

## Session Count Discrepancies

The root DB and profile DBs can have **different session counts** even for the same session ID. A session might exist in seek's DB but not in the root DB. The `hermes-session-search` tool handles this by checking all locations.

## Why Fragmentation Happens

- `hermes chat` (no profile flag) → writes to **root** state.db
- `hermes -p seek chat` → writes to **seek's** state.db
- Kanban worker dispatched tasks → write to the **worker's profile** state.db
- Cron jobs → write to the **profile specified in the cron config**

## Merging Across DBs

The script `/tmp/merge-sessions.py` can copy missing sessions from one state.db to another. It handles schema differences (timestamp vs created_at columns). Run with caution — only merge sessions that are missing, not duplicates.

## Resuming Across Profiles

To resume a session found in a different profile's DB:
1. Find the session ID via `hermes-session-search`
2. Note which profile owns it
3. Resume with: `hermes -p <profile> chat --resume <session-id>`

Or if the session was merged into the root/builder DB, just:
```bash
hermes chat --resume <session-id>
```
