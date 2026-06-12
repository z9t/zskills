# Kanban DB Corruption — WAL Mode Root Cause

## The pattern

The kanban DB on z9t-hub kept corrupting with:
```
2nd reference to page 1618
wrong # of entries in index idx_events_run
```

Even after fixing Telegram token conflicts (multiple profiles sharing the
same bot token), the corruption continued.

## Root cause

**WAL (Write-Ahead Log) journal mode.** WAL is faster but fragile on
crash — if the gateway is killed during a write, the WAL and main DB
can get out of sync, producing index corruption.

SQLite WAL mode is the default for Hermes kanban DBs. It's fine for
desktop use but on a server where the gateway process can be killed
(SIGTERM, OOM, crash), the WAL file can become inconsistent.

## The fix

Switch to DELETE journal mode with FULL synchronous:

```bash
sqlite3 ~/.hermes/kanban.db "PRAGMA journal_mode=DELETE;"
sqlite3 ~/.hermes/kanban.db "PRAGMA synchronous=FULL;"
```

DELETE mode uses a rollback journal — each write is atomic to the main
file. No separate WAL file to get out of sync. Slightly slower but
effectively immune to the corruption pattern we were seeing.

## Verification

```bash
sqlite3 ~/.hermes/kanban.db "PRAGMA journal_mode; PRAGMA synchronous;"
# Should show: delete | full
```

## Related

- `references/kanban-crash-limit.md` — the failure_limit and on_failure_assignee config
- `actions/telegram-token-management.md` — preventing multi-profile Telegram conflicts
