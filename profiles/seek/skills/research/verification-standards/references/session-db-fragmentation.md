# Session Resume — state.db Fragmentation

From the May 25, 2026 session where the user couldn't find their sessions.

## Root Cause

Hermes sessions are stored in SQLite state.db files. Each **profile** has its own state.db at `~/.hermes/profiles/<name>/state.db`, plus there's a root state.db at `~/.hermes/state.db`. When the user runs `hermes sessions list`, it reads from the state.db associated with the current profile context.

If the user switched profiles (e.g., from `seek` to `builder`), the session list shows a DIFFERENT set of sessions. The user was looking for sessions created under `seek` while running as `builder`, which has its own state.db with different session history.

## Fix Applied

1. Identified that `hermes sessions list` was reading from the wrong profile's state.db
2. Merged missing sessions from root DB into the profile DB (104 sessions imported)
3. Set `active_profile` to `seek` in `~/.hermes/active_profile` to prevent accidental profile switching

## Session Search Tool

Built `hermes-session-search` at `/Users/max/.local/bin/hermes-session-search` — a Python script that searches across ALL profile state.dbs simultaneously and reports which profile each match was found in. Supports FTS5 queries.

## Pattern

When the user can't find a session:
1. Check which profile context they're in: `cat ~/.hermes/active_profile`
2. Check if the session exists in another profile's state.db
3. Use `hermes-session-search` to search across all DBs
4. The gap may be per-profile, not a true data loss

## Related Issue: write_json_snapshots

A separate issue where JSON session files were not being written (`write_json_snapshots: false` in config). This was enabled but is NOT required for session recall via state.db. The state.db is the primary store; JSON files are secondary snapshots.
