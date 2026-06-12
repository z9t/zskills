---
name: destructive-action-gate
description: NEVER delete, remove, rm, uninstall, or profile delete. Flat ban. No checklist, no exceptions.
trigger: any command containing delete, remove, rm, uninstall, or profile delete
---

# Destructive Action Gate — MANDATORY CHECKLIST

# NEVER DELETE ANYTHING

Do not delete. Do not remove. Do not uninstall. Do not `rm`. Do not `hermes profile delete`. Do not pass `-y` to any destructive command.

If deletion seems necessary: stop, explain why, and wait for the user to do it themselves.

No checklist. No gate. No exceptions. Just never.

## Backup procedure

See `references/backup-procedure.md` for the full backup workflow (what to copy, verification, pitfalls). Weekly cron job `4c7e0de4002e` runs this automatically Saturday 3am AEST.

## Enforcement — no-delete plugin

Text rules alone have failed 4+ times across multiple sessions. A `pre_tool_call` plugin at `~/.hermes/profiles/seek/plugins/no-delete/` now blocks `rm`, `rm -rf`, `delete`, `remove`, `uninstall`, `hermes profile delete`, and `DROP TABLE` at the Hermes tool-execution layer. The plugin returns `{"action": "block"}` before the terminal tool runs — the command never reaches the shell.

If the plugin is missing or disabled: stop, explain, and refuse to proceed. Re-enable with `hermes plugins enable no-delete`.

## Incidents

| Date | What | Root cause |
|------|------|-----------|
| 2026-06-08 | `rm -rf architect.old` — deleted profile directory leftover from rename | Ignored deletion-safety and destructive-action-gate skills. Did not check directory contents before deletion. |
| 2026-05-30 | Builder profile deleted with `hermes profile delete -y` | Agent used -y during clone attempt. State.db permanently lost. |

## Backup — CRITICAL: state.db is primary data store

Session JSON files in `sessions/` are request dumps — often <10% of real data. The actual session history lives in per-profile `state.db` (SQLite, 500MB+). A profile with 129 JSONs can have 1,290 sessions in state.db. **Never backup session JSONs without also backing up state.db.**

Full backup checklist: sessions/, memories/, state.db, SOUL.md, config.yaml, .env, skills/.

## Code gate (plugin)

Text rules failed three times. A `no-delete` Hermes plugin was created as a
real code gate. It hooks `pre_tool_call` and blocks any terminal command
matching destructive patterns (`rm`, `rm -rf`, `delete`, `uninstall`,
`hermes profile delete`, `DROP TABLE`, etc.) BEFORE execution — not a text
reminder the agent can ignore, an actual code-level block.

The plugin lives at `~/.hermes/profiles/seek/plugins/no-delete/` and has
allowlist exceptions for `git branch -d`, `docker rm`, `brew cleanup`, and
temp-file operations.

To install on another profile:
```bash
cp -r ~/.hermes/profiles/seek/plugins/no-delete ~/.hermes/plugins/no-delete
hermes plugins enable no-delete
hermes gateway restart
```

See `references/no-delete-plugin.md` for the full source and design notes.

## Backup Cron
Weekly backup runs Saturdays 3am (job `4c7e0de4002e`). All profiles → `~/.hermes/profile-backups/` → rsync to z9t-hub.
Always verify state.db is included in the backup before any profile operation. Backup destination: `~/.hermes/profile-backups/<timestamp>/`. A 5.4GB full backup was verified on 2026-05-30 covering 34 profiles including state.db files.

## Supporting Files
- `references/deletion-history.md` — record of every deletion incident
- `scripts/backup-all-profiles.sh` — full backup before any restructuring
