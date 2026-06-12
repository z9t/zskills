# Session DB Management: Merging & Repair

Hermes maintains multiple `state.db` files — one per profile under
`~/.hermes/profiles/<name>/state.db` plus a root one at `~/.hermes/state.db`.
The `hermes sessions` CLI reads from the profile-specific one, not the root.

Session data can become fragmented across DBs after:
- Profile creation/deletion (especially clones)
- Hermes version updates that change where sessions are written
- Gateway crashes that interrupt session writes

## Detection

Compare session counts between profile DBs:

```bash
for f in ~/.hermes/profiles/*/state.db; do
  count=$(sqlite3 "$f" "SELECT COUNT(*) FROM sessions;")
  echo "$count $(dirname ${f#$HOME/})"
done
```

If you see a large count in one profile's DB that doesn't show in another's
`hermes sessions list`, the DBs are out of sync.

## Merging Sessions Between DBs

Merge missing sessions from a source DB into a target DB:

```python
import sqlite3

src = sqlite3.connect("source/state.db")
dst = sqlite3.connect("target/state.db")

scur = src.cursor()
dcur = dst.cursor()

# Get existing IDs in target
dcur.execute("SELECT id FROM sessions")
existing = set(r[0] for r in dcur.fetchall())

# Find missing sessions
scur.execute("SELECT id, title, message_count, started_at FROM sessions")
missing = [r for r in scur.fetchall() if r[0] not in existing]

for sid, title, msg_count, started_at in missing:
    if msg_count < 2:
        continue
    dcur.execute("INSERT OR IGNORE INTO sessions (...) VALUES (...)", ...)
    scur.execute("SELECT role, content, timestamp FROM messages WHERE session_id=?", (sid,))
    for role, content, ts in scur.fetchall():
        dcur.execute("INSERT INTO messages (...) VALUES (...)", ...)

dst.commit()
```

## Verifying the Fix

```bash
hermes sessions stats          # Should show increased count
hermes sessions list           # Should show previously missing sessions
hermes chat --resume <new-id>  # Should load the session
```

## Root Cause

Sessions were being written to the profile-specific state.db during kanban
worker execution (because workers run under a profile), but `hermes sessions`
reads from the root DB. When the root DB wasn't also being written to, sessions
appeared "lost" even though they existed in the profile DB.
