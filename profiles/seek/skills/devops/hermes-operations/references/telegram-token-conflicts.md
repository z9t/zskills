# Telegram Token Conflicts & Gateway Recovery

## Problem

Multiple Hermes profiles sharing the same `TELEGRAM_BOT_TOKEN` causes Telegram polling conflicts.
The gateway log shows:
```
Telegram polling conflict (1/3), will retry in 10s. Error: Conflict: terminated by other getUpdates request
```

This crashes the gateway mid-transaction, which corrupts the kanban SQLite DB (index corruption).
The kanban DB then refuses to open until restored from a clean backup.

### Detection

```bash
# Check all profiles for duplicate tokens
for prof in ~/.hermes/profiles/*/; do
    name=$(basename "$prof")
    token=$(grep "^TELEGRAM_BOT_TOKEN" "$prof/.env" 2>/dev/null)
    [ -n "$token" ] && echo "$name: $token"
done
```

### Fix

Only ONE profile should have the Telegram token active. On each machine:

**Local (Max Mac):** soop has the token. All other profiles (seek, builder, scout, dennis, etc.) must have theirs commented out.
**z9t-hub:** zsoop has the token. supe, zscout, zqa, noel, ava, etc. must NOT have it.

```bash
# Disable Telegram on a non-gateway profile
sed -i 's/^TELEGRAM_BOT_TOKEN=/# TELEGRAM_BOT_TOKEN=/' ~/.hermes/profiles/<name>/.env
```

### Gateway crash → Kanban corruption

When the gateway crashes mid-write, the kanban SQLite DB's indexes get corrupted:

```
wrong # of entries in index idx_events_task
row 85 missing from index idx_tasks_status
```

Recovery:
1. Restore from the last known-good backup: `cp ~/.hermes/kanban.db.<backup> ~/.hermes/kanban.db`
2. Verify integrity: `sqlite3 ~/.hermes/kanban.db "PRAGMA integrity_check;"` → should print "ok"
3. Restart the correct gateway profile: `hermes -p <profile> gateway run`

## Prevention

```yaml
# config.yaml
kanban:
  failure_limit: 5              # auto-block after 5 consecutive crashes
  on_failure_assignee: zsoop    # assign blocked card to zsoop for review
```

After the crash limit is hit, the card auto-blocks and zsoop gets a notification.
See `kanban-orchestrator/SKILL.md` for the full blockage escalation pipeline.

## Reference

- Session incident: 2026-05-24 — kanban DB corrupted 30+ times over 3 days due to gateway crashes from Telegram conflicts
- Fix: reduced to single-Telegram-token per machine, set `failure_limit: 5`, assigned failure cards to zsoop
