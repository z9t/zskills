# Kanban DB WAL Corruption Fix

## Symptom
Kanban DB corrupts repeatedly during task creation/dispatch. Gateway auto-dispatch stops working. `PRAGMA integrity_check` fails. Workers exit without completing. DB grows to 184K+ with corrupted pages.

## Root Cause
The Hermes gateway calls `apply_wal_with_fallback()` on every connection, which sets `PRAGMA journal_mode=WAL`. WAL mode requires shared-memory coordination between processes. When multiple gateway+worker connections contend for locks during dispatch, SQLite crashes and corrupts the DB.

## Fix

### 1. Immediate: Switch to DELETE journal mode
```bash
sqlite3 ~/.hermes/kanban/kanban.db "PRAGMA journal_mode=DELETE; PRAGMA synchronous=FULL;"
```

### 2. Permanent: Patch hermes_state.py
Edit `~/.hermes/hermes-agent/hermes_state.py` line 152. Before:
```python
try:
    conn.execute("PRAGMA journal_mode=WAL")
    return "wal"
```

After:
```python
try:
    # Check existing journal mode — preserve crash-safe DELETE
    cur = conn.execute("PRAGMA journal_mode")
    current = cur.fetchone()[0]
    if current != "wal":
        return current
    conn.execute("PRAGMA journal_mode=WAL")
    return "wal"
```

This skips the WAL attempt if the DB was already set to DELETE mode (crash-safe).

### 3. Restart gateway
```bash
systemctl --user restart hermes-gateway
```

## Corrupted DB Recovery
If corruption has already occurred:

```bash
# Backup
cp ~/.hermes/kanban/kanban.db ~/.hermes/kanban.db.corrupt.$(date +%Y%m%d_%H%M%S).bak

# Dump + reload
sqlite3 ~/.hermes/kanban.db.corrupt... ".dump" > /tmp/kanban-dump.sql
sed -i.bak 's/ROLLBACK;$/COMMIT;/' /tmp/kanban-dump.sql
sqlite3 /tmp/kanban-recovered.db < /tmp/kanban-dump.sql

# Apply crash-safe settings
sqlite3 /tmp/kanban-recovered.db "PRAGMA journal_mode=DELETE; PRAGMA synchronous=FULL;"
sqlite3 /tmp/kanban-recovered.db "PRAGMA integrity_check;"

# Swap
mv ~/.hermes/kanban/kanban.db ~/.hermes/kanban/kanban.db.old
mv /tmp/kanban-recovered.db ~/.hermes/kanban/kanban.db
```

Then restart gateway.

## Detection
If `hermes kanban dispatch` silently fails, `hermes kanban list` shows stale state, or tasks complete without spawning dependents — check journal_mode:
```bash
sqlite3 ~/.hermes/kanban/kanban.db "PRAGMA journal_mode;"
```

If it returns `wal` but the DB was set to `DELETE`, the gateway patched it back. Apply the permanent fix above.
