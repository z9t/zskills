# WAL Journal Mode Dispatcher Fix

## Problem

Kanban DB kept corrupting with "2nd reference to page N" even after setting `journal_mode=DELETE`. The Hermes gateway code in `hermes_state.py` calls `apply_wal_with_fallback()` on every connection, which forces `PRAGMA journal_mode=WAL` — overriding any manual DELETE setting.

## Root Cause

The `apply_wal_with_fallback()` function in `/home/z9t-hub/.hermes/hermes-agent/hermes_state.py` unconditionally sets WAL mode. After manually fixing the DB to DELETE + FULL synchronous, the gateway would reconnect and override it back to WAL on the next dispatch cycle, causing the same crash-during-write corruption.

## Patch Applied (May 25, 2026)

Modified `apply_wal_with_fallback()` at line 151 to check current journal_mode first:

```python
    try:
        # Preserve existing DELETE mode (crash-safe). Only set WAL if currently WAL-incompatible.
        cur = conn.execute("PRAGMA journal_mode")
        current = cur.fetchone()[0]
        if current != "wal":
            return current
        conn.execute("PRAGMA journal_mode=WAL")
        return "wal"
    except sqlite3.OperationalError as exc:
```

Now: if DB is already in DELETE → returns "delete" immediately (no-op). If in WAL → continues as normal. This prevents the gateway from undoing manual crash-safe fixes.

## Full Recovery Recipe

1. Restore from clean backup or dump-reload
2. `sqlite3 kanban.db "PRAGMA journal_mode=DELETE; PRAGMA synchronous=FULL;"`
3. Apply source patch above to hermes_state.py
4. Restart gateway: `systemctl --user restart hermes-gateway`

## Active Profile Fix

When deleting a profile that was the active default:

```bash
echo "zsoop" > ~/.hermes/active_profile
```

And in the hermes wrapper at `~/.local/bin/hermes`:
```bash
export HERMES_PROFILE=zsoop
```
