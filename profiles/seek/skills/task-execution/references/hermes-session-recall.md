# Hermes Session Recall

## How Sessions Are Stored
Hermes stores sessions in SQLite state.db files. There are multiple DBs:
- `~/.hermes/state.db` — root sessions (default profile)
- `~/.hermes/profiles/<name>/state.db` — per-profile sessions

JSON snapshot files at `~/.hermes/sessions/session_<id>.json` are optional (controlled by `write_json_snapshots` in config).

## Session Commands
| Command | Purpose |
|---------|---------|
| `hermes sessions list` | List sessions (default: most recent 20) |
| `hermes sessions list --source cli` | Filter out cron sessions (kanban tasks still show) |
| `hermes sessions browse` | Interactive picker — select number to resume |
| `hermes chat --resume <session-id>` | Resume a specific session by ID |
| `hermes chat --continue` | Resume the most recent session |
| `hermes sessions stats` | Show total sessions, messages, DB size |

## Session ID Format
Session IDs look like: `20260525_013743_b13187`
The format is: `YYYYMMDD_HHMMSS_random`

## Custom Titles
```bash
hermes sessions rename <session-id> "My Custom Title"
```
Titles can be overwritten by context compaction or session branching. If a title doesn't match what you named it, it may have been auto-generated from the first user message.

## Session Search Tool
The `hermes-session-search` script at `~/.local/bin/hermes-session-search` searches ALL profile state.dbs at once using FTS5:

```bash
hermes-session-search "awwwards"
hermes-session-search "ssh dad"
```

## Config Keys
Under `sessions:` in `~/.hermes/config.yaml`:
- `write_json_snapshots: true` — write JSON files alongside SQLite
- `auto_prune: false` — don't auto-delete old sessions
- `retention_days: 90` — keep 90 days of sessions

## Known Issues
- Sessions from kanban worker tasks and cron jobs share the `cli` source with user chats, so they appear in the same list
- Session titles can be overwritten — use `rename` to fix
- Resume can be slow with very large sessions (1000+ messages) because the model processes all context
- The `--resume` flag with `-q <query>` triggers model processing immediately, which can time out on large sessions
