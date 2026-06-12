# Session-Resume Troubleshooting

## Known Failure Patterns

### 1. Sessions missing from `hermes sessions list`
**Symptom:** Recent sessions don't appear in the list, titles are wrong, or there's a multi-day gap.
**Root cause:** When `write_json_snapshots: false` is set AND the profile changes between runs, sessions fragment across multiple state.db files (root vs per-profile).
**Fix:** 
1. Check which DB the CLI reads: `hermes sessions stats` — compare session count with the root DB.
2. If missing, merge profile DBs: import missing sessions from `~/.hermes/profiles/<name>/state.db` into `~/.hermes/state.db` via SQLite INSERT OR IGNORE.
3. Set `write_json_snapshots: true` in the main config.
4. Set `active_profile` to a consistent default: `echo "seek" > ~/.hermes/active_profile`

### 2. `hermes chat --resume <id>` hangs
**Symptom:** Resume works for small sessions but hangs on 1000+ message sessions.
**Root cause:** Not a bug — the model processes the entire session context on resume. Large sessions take time.
**Fix:** Run WITHOUT `-q`. Load the session context, then type your query. The model doesn't think until you send a message.

### 3. Resume works on z9t-hub but not locally
**Symptom:** `hermes sessions list` shows different sessions on different machines, or shows sessions from 2-3 days ago only.
**Root cause:** Different `active_profile` files or `HERMES_PROFILE` env vars across machines, coupled with per-profile state.db isolation.
**Fix:** Ensure `~/.hermes/active_profile` is set consistently. On z9t-hub, zsoop is the default. On local, seek.

### 4. FTS5 session search returns nothing
**Symptom:** `session_search` tool or FTS5 queries return 0 results even when content exists.
**Root cause:** The search tool reads from the sandbox's state.db path, not the real one. FTS5 index is intact — the tool is pointing at the wrong DB.
**Fix:** Direct FTS5 queries via SQLite on the real DB path work: `sqlite3 /Users/max/.hermes/state.db "SELECT ... FROM messages_fts WHERE messages_fts MATCH 'keyword';"`

### 5. Kanban worker sessions polluting `sessions list`
**Symptom:** `hermes sessions list` is flooded with "work kanban task t_*" entries.
**Fix:** Use `hermes sessions list --source cli` to filter out cron jobs (but kanban tasks still show as `cli` source). A search script or dedicated `hermes-session-search` tool can filter by title pattern.

## Multi-DB Search Script

When sessions fragment across profile DBs, query all of them:

```python
import sqlite3, os, datetime
dbs = [
    "/Users/max/.hermes/state.db",
    "/Users/max/.hermes/profiles/seek/state.db",
    "/Users/max/.hermes/profiles/builder/state.db",
    # ... all profiles
]
query = "whiffler"  # your search term
for db_path in dbs:
    if not os.path.exists(db_path):
        continue
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("""
        SELECT DISTINCT s.id, s.title, s.message_count, s.started_at
        FROM sessions s
        JOIN messages_fts mf ON s.id = mf.session_id
        WHERE messages_fts MATCH ?
        ORDER BY s.started_at DESC
        LIMIT 10
    """, (query,))
    for row in cur.fetchall():
        ts = datetime.datetime.fromtimestamp(row[3])
        print(f"  {ts:%b %d %H:%M}  {row[0]}  {row[1]} ({row[2]} msgs)")
    conn.close()
```

A working CLI version: `hermes-session-search` at `~/.local/bin/hermes-session-search`.

## Preventative Config

```yaml
sessions:
  write_json_snapshots: true   # Write JSON copies alongside state.db
  auto_prune: false             # Don't delete sessions
  retention_days: 90            # Keep 90 days
```

Set `active_profile` to prevent bouncing between profiles:
```bash
echo "seek" > ~/.hermes/active_profile
```
