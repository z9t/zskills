# Session Search & Management Patterns

## The session DB scatter problem
Hermes stores sessions in multiple state.db files:
- `~/.hermes/state.db` — root DB (default profile sessions)
- `~/.hermes/profiles/<profile>/state.db` — per-profile sessions

The `hermes sessions list` command only shows sessions from the active profile's state.db. If a session was created under builder but you're running as seek, it won't appear.

## FTS5 search across all DBs
The `hermes-session-search` script at `~/.local/bin/hermes-session-search` scans ALL profile state.dbs simultaneously using SQLite FTS5. Use it when `hermes sessions list` can't find a session.

## Session title fragility
Session titles can be overwritten by context compaction, A2A relay messages, or session branching. A session you named "webtech review" might show as "Heads-up A2A from Claude" after an agent relay. Always verify content, not title.

## Resume with large sessions
`hermes chat --resume <id> -q "question"` hangs on sessions with 1000+ messages. Use `hermes chat --resume <id>` without `-q` to load and drop to interactive prompt instead.

## Session gap recovery
Sessions from May 20-22 were only in the per-profile seek state.db, not the root DB. This caused a 3-day gap in `hermes sessions list`. Solution: merge per-profile sessions into root DB with `INSERT INTO ... SELECT ... WHERE id NOT IN (...)`.

## Searching for specific session content
```bash
sqlite3 ~/.hermes/state.db "SELECT DISTINCT s.id, s.title FROM sessions s JOIN messages m ON s.id=m.session_id WHERE m.content LIKE '%<keyword>%' ORDER BY s.started_at DESC LIMIT 5;"
```

## Session list filtering
`hermes sessions list` gets cluttered with cron jobs and kanban tasks.
Filter them out with `--source cli` to show only user-initiated sessions.
