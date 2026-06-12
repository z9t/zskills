# Session Storage Architecture — Two Parallel Stores

## There are TWO session stores, and they went quiet at different times

### 1. Central JSON sessions: `~/.hermes/sessions/`

- 241 files as of May 24
- **Writes stopped**: May 24 (last file: `session_20260524_235939`)
- What `session_search` queries via FTS5
- Still readable for historical search

### 2. Per-profile state.db: `~/.hermes/profiles/<name>/state.db`

- **Still actively written** — seek's state.db is 195MB, last modified today
- SQLite database with full session state (messages, tool calls, metadata)
- **This is where today's session data lives**, not in JSON

### JSON timeline

| Date | JSON sessions | state.db | Notes |
|------|-------------|----------|-------|
| May 21 | ~39/day | Growing | Storage backend may have switched |
| May 22 | ~5/day | Growing | JSON writes dropped sharply |
| May 23 | ~4/day | Active | Per-profile JSON also stopped |
| May 24 | ~12/day | Active | Only central JSON, not per-profile |
| May 25 | 0 | 195MB | JSON completely stopped |

### What this means for session_search

- session_search queries JSON files — stale after May 24
- Today's session is in `profiles/seek/state.db`, not queryable by session_search
- state-snapshots/ directory has versioned backups from May 9
- Last seek snapshot: May 22

### How to check

```bash
ls -1 ~/.hermes/sessions/*.json | wc -l
ls -lh ~/.hermes/profiles/seek/state.db
sqlite3 ~/.hermes/profiles/seek/state.db "SELECT count(*) FROM messages;"
```
