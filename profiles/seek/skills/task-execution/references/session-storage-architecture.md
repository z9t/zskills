# Hermes Session Storage Architecture

Two systems run in parallel:

## 1. SQLite state.db (primary store)

- Location: `~/.hermes/profiles/<name>/state.db`
- Contains ALL session data: messages, tool calls, token counts
- 352 sessions, ~21,930 messages (as of May 2026)
- Used by `hermes sessions list`, `hermes sessions browse`, `hermes chat --resume`
- Fully searchable via FTS5 full-text index

## 2. JSON session files (secondary snapshots)

- Location: `~/.hermes/sessions/session_<id>.json`
- Controlled by config key: `sessions.write_json_snapshots` (default: `false`, currently `true`)
- Written as an optional supplement to state.db — one JSON file per session
- NOT used for session resume (that reads from state.db)
- Human-readable, easy to grep, useful for external processing

## Resume: `hermes chat --resume <session_id>`

- Reads from state.db, not the JSON files
- Loads message history into a fresh agent context
- Works with sessions of any size (tested up to 1,959 messages)
- Can be combined with `-q "query"` to ask a question immediately
- Without `-q`, drops you at the prompt
- Session ID is shown in `hermes sessions list` and `hermes sessions browse`
- `hermes sessions browse` is interactive — pick a number to resume

## Config settings (sessions section)

```yaml
sessions:
  auto_prune: false           # Don't auto-delete old sessions
  retention_days: 90          # Keep sessions for 90 days
  vacuum_after_prune: true
  min_interval_hours: 24
  write_json_snapshots: true  # Write JSON files alongside state.db
```

## Two state.db files can diverge

Two separate state.db files exist on Max's machine:

| Location | Size | What it serves |
|---|---|---|
| `~/.hermes/state.db` | ~285 MB | The ROOT — what `hermes sessions list` reads by default |
| `~/.hermes/profiles/seek/state.db` | ~205 MB | The seek PROFILE — what `hermes -p seek sessions list` reads |

These CAN diverge. In May 2026, 310 sessions from May 22-23 were in the
profile DB but NOT in the root DB, creating a 2-3 day gap in the session
list. The fix is to run the merge script at `/tmp/merge-sessions.py`
which copies missing sessions from seek DB to root DB by session_id.

## The `active_profile` file

Hermes stores the last-used profile in `~/.hermes/active_profile`.
When supe was deleted but `active_profile` still said `supe`, every
`hermes` command failed with "Error: Profile 'supe' does not exist."

Fix: `echo "zsoop" > ~/.hermes/active_profile`

## The Hermes wrapper script

`~/.local/bin/hermes` can also set `HERMES_PROFILE` as a fallback:

```bash
#!/usr/bin/env bash
unset PYTHONPATH
unset PYTHONHOME
export HERMES_PROFILE=zsoop
exec "/path/to/hermes-agent/venv/bin/hermes" "$@"
```

The `active_profile` file is checked FIRST, then `$HERMES_PROFILE`,
then the `--profile` / `-p` flag.

## Root cause of session gap (May 2026)

The May 20 Hermes update changed where kanban-worker sessions write to.
Instead of per-profile session dirs, worker-dispatched sessions go to
`~/.hermes/kanban/workspaces/t_*/`. An existing harvester at
`/home/z9t-hub/eval/SessionFiles/inbox/max/` catches some of this
overflow, but the state.db split (root vs profile) means `hermes sessions list`
shows an incomplete picture.

Mitigation: Run the merge script above to re-sync profile sessions
into root DB. The kanban-workspace sessions require a separate sweep.

## Troubleshooting

- **`hermes chat --resume` hangs** — try without `-q`. The model needs to process the loaded context before responding. Large sessions (1000+ messages) take longer.
- **`session_search` tool returns nothing** — check if the state.db is accessible. From the sandbox, the tool may point at the wrong DB file.
- **JSON files present but resume doesn't work** — resume reads from state.db, not JSON. Check state.db integrity.
- **FTS5 search returns no results** — possible index corruption. Run `PRAGMA integrity_check` on state.db. If clean, the FTS table may need rebuilding.
