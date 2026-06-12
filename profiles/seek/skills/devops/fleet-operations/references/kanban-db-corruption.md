# Kanban DB Corruption: Duplicate Telegram Token Detection

**Incident:** May 22-24, 2026. Kanban SQLite DB on z9t-hub corrupted 30+ times.

## Root Cause

Multiple Hermes profiles shared the same Telegram bot token:
- `supe`, `zscout`, `zsoop` all had `TELEGRAM_BOT_TOKEN=878407...lQXA`
- When two gateways polled Telegram simultaneously, Telegram returned "Conflict: terminated by other getUpdates request"
- The gateway exited via `signal-initiated shutdown` (code 1) mid-transaction
- This left the kanban SQLite DB in an inconsistent state — WAL mode didn't protect against crash-during-write

## The Corruption Pattern

```
wrong # of entries in index idx_events_task
row X missing from index idx_tasks_status
2nd reference to page Y — double-linked page
```

## Detection

```bash
sqlite3 ~/.hermes/kanban.db "PRAGMA integrity_check;"
# Returns errors like: wrong # of entries in index idx_events_run

grep "polling conflict\|terminated by other" ~/.hermes/logs/gateway.log
# Shows: Telegram polling conflict — terminated by other getUpdates request
```

## Fix Applied

1. Stripped Telegram tokens from all non-gateway profiles (only `zsoop` on z9t-hub, only `soop` locally)
2. Disabled WhatsApp bridge (also caused gateway crashes)
3. Restored kanban DB from `malformed-before-stage00` backup
4. Verified integrity: `PRAGMA integrity_check` → "ok"
5. Restarted gateway

## Journal Mode Fix (Crash Prevention)

The kanban DB was using SQLite WAL (Write-Ahead Log) mode, which is faster but
leaves the database in an inconsistent state if the process crashes mid-write.
WAL keeps changes in a separate `.db-wal` file that can get out of sync.

**Fix: switch to DELETE journal mode with FULL synchronous.**

```bash
sqlite3 ~/.hermes/kanban.db "PRAGMA journal_mode=DELETE; PRAGMA synchronous=FULL;"
```

DELETE mode writes directly to the main `.db` file atomically. FULL synchronous
ensures the write is fully flushed to disk before returning. This makes every
write crash-safe — if the process dies, the DB is either in the old state or
the new state, never in-between.

This must be applied after every restore or init since Hermes defaults to WAL.

## Active Profile Management

Each machine has a `~/.hermes/active_profile` file containing the last-used
profile name. When that profile is deleted (e.g., `supe` consolidated into
`zsoop`), every `hermes` command without `-p` fails with "Profile 'supe' does
not exist."

**Fix: update the active profile to an existing profile.**

```bash
echo "zsoop" > ~/.hermes/active_profile
```

Also add `export HERMES_PROFILE=zsoop` to the `~/.local/bin/hermes` wrapper
script for the non-interactive SSH case.

## Prevention Checklist

Before cloning any profile that will run a gateway:
- [ ] Does the source profile have `TELEGRAM_BOT_TOKEN` in `.env`?
- [ ] Is the target profile intended to run a gateway AND poll Telegram independently?
- [ ] If yes: the target needs a **different** Telegram bot token (create a new bot via @BotFather)
- [ ] If no: strip the token from the cloned profile

```bash
# Strip token from a non-gateway profile
sed -i 's/^TELEGRAM_BOT_TOKEN=/# TELEGRAM_BOT_TOKEN=/' ~/.hermes/profiles/<name>/.env
```

## Recovery

```bash
# 1. Fix the token duplication first (otherwise it will re-corrupt)
# 2. Restore from latest clean backup
cp ~/.hermes/kanban.db.malformed-before-stage00-* ~/.hermes/kanban.db
# 3. Verify
sqlite3 ~/.hermes/kanban.db "PRAGMA integrity_check;"
# 4. Reassign cards from deleted/renamed profiles
hermes kanban assign <card_id> <new_profile>
# 5. Restart gateway
