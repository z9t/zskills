# Session Configuration

## `write_json_snapshots`

Controls whether JSON session files are written to `~/.hermes/sessions/` alongside the SQLite state.db.

```yaml
sessions:
  write_json_snapshots: true  # default: false
```

When `false`, only the SQLite state.db stores session data. The `hermes sessions list` and `hermes sessions browse` commands read from state.db regardless. JSON files are useful for direct file browsing and external tooling.

**Set this to `true`** — this was the root cause of a session-gap issue where sessions from a 3-day period were in state.db but not visible as JSON files.

## `active_profile` — Sticky Default Profile

Hermes stores the last-used profile in `~/.hermes/active_profile`:

```bash
cat ~/.hermes/active_profile
seek
```

This determines which profile is used when no `-p` flag is passed. If the referenced profile is deleted, EVERY hermes command fails with:

```
Error: Profile 'X' does not exist. Create it with: hermes profile create X
```

Fix by writing the correct profile name:

```bash
echo "zsoop" > ~/.hermes/active_profile
```

## Sessions Config Section

```yaml
sessions:
  auto_prune: false             # don't auto-delete old sessions
  retention_days: 90             # keep 90 days
  vacuum_after_prune: true       # reclaim space after pruning
  min_interval_hours: 24         # minimum between prune checks
  write_json_snapshots: true     # write JSON files alongside state.db
```

## `session_search` Tool

The `session_search` Hermes tool uses FTS5 (full-text search) on state.db's messages table. It searches the current profile's state.db by default.

## Per-Profile State Separation

Each profile has its own `state.db` at `~/.hermes/profiles/<name>/state.db`. Sessions created under one profile are not visible from another profile's `session_search` or `hermes sessions list` unless merged.

The root `~/.hermes/state.db` contains the default profile's sessions. To see all sessions regardless of which profile you're running under, merge the root DB into the target profile's DB.

## Common Issues

- **Sessions not showing in `hermes sessions list`** — you may be running under a different profile. Check `hermes profile list` or `echo $HERMES_PROFILE`
- **"Profile X does not exist"** on every command — stale `~/.hermes/active_profile`
- **Session search returns 0 results** — FTS5 index may be corrupted or the session is in a different profile's state.db
- **JSON session files missing from the gap period** — `write_json_snapshots` was `false` during the gap
