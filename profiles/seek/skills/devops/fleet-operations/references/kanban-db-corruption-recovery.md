# Kanban DB Corruption Recovery

## Symptoms
- `hermes kanban diagnostics` reports: "Refusing to open corrupt kanban DB"
- `integrity_check` returns: "2nd reference to page N" or "wrong entries in index"
- Multiple `.corrupt.*.bak` files accumulating in `~/.hermes/`

## Root cause
WAL journal mode + crash-during-write. When the gateway crashes while a write
transaction is in flight, the WAL file can get out of sync with the main DB.
This is the primary corruption pattern for SQLite databases under Hermes.

## Prevention
Switch the kanban DB to DELETE journal mode with FULL synchronous:

```bash
sqlite3 ~/.hermes/kanban.db "PRAGMA journal_mode=DELETE; PRAGMA synchronous=FULL;"
```

This eliminates WAL-related corruption entirely. Each write is atomic to the
main file — no separate WAL file to get out of sync. The trade-off is
slightly slower writes, but for a kanban DB (typically < 1MB), it's
negligible.

## Recovery

### If you have a clean backup
```bash
cp ~/.hermes/kanban-recovery-archive-*/kanban.db.dump-reload-*.db ~/.hermes/kanban.db
sqlite3 ~/.hermes/kanban.db "PRAGMA journal_mode=DELETE; PRAGMA synchronous=FULL;"
```

### If you only have corrupt backups
Use SQLite's `.dump` + `ROLLBACK → COMMIT` fix:
```bash
sqlite3 ~/.hermes/kanban.db ".dump" > /tmp/kanban_dump.sql
sed -i 's/^ROLLBACK;$/COMMIT;/' /tmp/kanban_dump.sql
sqlite3 /tmp/kanban_restored.db < /tmp/kanban_dump.sql
sqlite3 /tmp/kanban_restored.db "PRAGMA integrity_check;"
# If ok:
cp /tmp/kanban_restored.db ~/.hermes/kanban.db
```

### If only corrupt files exist
Check the recovery archive:
```bash
ls ~/.hermes/kanban-recovery-archive-*/
```

Look for `.db` files and check each:
```bash
for f in ~/.hermes/kanban-recovery-archive/*/*.db; do
    r=$(sqlite3 "$f" "PRAGMA integrity_check;" 2>&1)
    [ "$r" = "ok" ] && echo "CLEAN: $f"
done
```

## After recovery
1. Restart the gateway: `hermes -p zsoop gateway run` (or `soop` locally)
2. Verify: `hermes kanban diagnostics | head -10`
3. Check that cards are dispatchable: `hermes kanban list --status ready`

## What causes the crashes
Common gateway crash triggers:
- **Duplicate Telegram bot tokens** — two profiles polling the same bot token
  cause Telegram to terminate one connection. Fix: only one profile per token.
- **WhatsApp bridge** — SIGTERM from WhatsApp disconnects. Fix: disable
  WhatsApp in gateway config.
- **WAL journal mode** — crash during write corrupts pages. Fix: DELETE mode.
- **Zombie gateway processes** — old gateways still running after profile
  deletion. Fix: `kill <pid>` or restart.
