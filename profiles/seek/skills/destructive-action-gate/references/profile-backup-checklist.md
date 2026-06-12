# Profile Backup Checklist

## Critical files — back up ALL of these before any profile operation

1. `state.db` — THE PRIMARY SESSION STORE. 500MB+. This is the real data.
2. `sessions/` — JSON request dumps. Usually ~8% of actual session count. Included for completeness.
3. `memories/` — durable memory entries.
4. `SOUL.md` — agent persona.
5. `config.yaml` — profile configuration.
6. `.env` — environment variables and API keys.
7. `skills/` — all installed skills.
8. `identity.db` — if profile uses identity oracle.

## Verification

```bash
# After backup, verify state.db session count
sqlite3 /path/to/backup/state.db "SELECT COUNT(*) FROM sessions"

# Check session JSON count
ls /path/to/backup/sessions/*.json | wc -l

# Compare: if JSON count << state.db count, the backup is thin but correct
```

## Pitfall: state.db vs JSON

A profile can have 129 JSON session files but 1,290 sessions in state.db. Always include state.db. The 2026-05-30 backup initially missed state.db files — recovered but lesson learned.
