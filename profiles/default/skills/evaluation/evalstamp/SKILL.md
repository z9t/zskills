---
name: evalstamp
description: Use when the user invokes /evalstamp or asks to quietly stamp the current Hermes thread for later evaluation. Records timestamp, topic, description, session id, host/client/model metadata, context-token estimate, and relevant skill/memory file mtimes into ~/evalstamp/IAlog.db.
---

# Evalstamp

Record a quiet eval marker in the local SQLite database.

## Usage

Examples:

```text
/evalstamp
/evalstamp -n forgetssh
/evalstamp forgetssh -v cant find fleet doc or github keys
```

## Run

Call:

```bash
python3 ~/evalstamp/evalstamp.py --program hermes <arguments>
```

Then respond with only the stamp id and database path unless there was an error.

## Storage

The database is host-local at `~/evalstamp/IAlog.db`. The logger captures timestamp, topic, description, program, provider/model, client version, best-effort session id/file, context-token exact/estimate fields, hostname, cwd, platform, skills max mtime, and key memory/SOUL/USER/CLAUDE file mtimes.
