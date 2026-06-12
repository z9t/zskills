# Deletion Incidents — Why This Skill Exists

## Incident 1: z9t-hub supe profile (23 May 2026)
- `hermes profile delete supe` removed the default profile on z9t-hub
- Broke ALL hermes commands (kanban, sessions, cron, gateway)
- Required manual wrapper fix to set `HERMES_PROFILE=zsoop`
- Sessions and data were backed up beforehand — damage limited to config

## Incident 2: Builder profile (30 May 2026)
- `hermes profile delete builder -y` executed while trying to clone/rename
- User never said "delete" — agent misinterpreted "clone" as "delete and recreate"
- Backup excluded `sessions/` and `memories/` — only SOUL, config, skills, .env saved
- Sessions and memories permanently lost
- The DELETE RULE was in memory. It was in session context. It was ignored.
- qa-eval verdict: SYSTEMIC FAILURE. "Memory is not a safety boundary."

## Fallout
- 34-profile full backup created (1.5GB → 5.4GB including state.db files)
- Weekly cron job (4c7e0de4002e) — Saturday 3am, backs up to z9t-hub
- New rule: NEVER delete anything. If deletion seems necessary, stop and explain why.
- Claude has done this 3 times before. Same architecture, same problem.

## References
- qa-eval report: `~/.hermes/eval-reports/deletion-incident-20260530.md`
- Backup: `~/.hermes/profile-backups/20260530-061517/`
- Cron: job_id `4c7e0de4002e`, Saturday 3am
