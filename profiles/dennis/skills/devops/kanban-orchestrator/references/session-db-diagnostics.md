# Diagnosing Kanban Issues — Session DB & Dispatch Verification

When tasks aren't moving or you need to investigate past kanban behaviour:

## Verify the dispatcher is running

```bash
# The dispatcher runs inside the gateway now — check gateway status
hermes gateway status
# Look for: ✓ Gateway service is loaded, with a PID

# The old standalone daemon is DEPRECATED and exits immediately:
# hermes kanban daemon  # → "DEPRECATED — the dispatcher now runs inside the gateway"
```

## Query the full session database

The built-in `session_search` may be sparse (empty or few results).
The real session database is at:

    /Users/max/Documents/SessionFiles/agentlog_active/ledger.sqlite

Query it directly via `execute_code` with sqlite3:

```python
import sqlite3
db = sqlite3.connect("/Users/max/Documents/SessionFiles/agentlog_active/ledger.sqlite")

# Search messages with LIKE (FTS5 dislikes hyphens)
results = db.execute("""
    SELECT m.session_id, m.role, m.timestamp, 
           substr(m.text, 1, 400) as preview,
           s.title, s.model
    FROM messages m
    LEFT JOIN sessions s ON m.session_id = s.session_id
    WHERE lower(m.text) LIKE ?
    ORDER BY m.timestamp DESC LIMIT 20
""", ["%your-search-term%"]).fetchall()
```

Tables: `sessions` (4800 rows), `messages` (413K rows), `tool_calls` (499K rows).
FTS5 indexes exist on `message_fts` and `tool_fts` but be careful with hyphens in FTS5 queries.
