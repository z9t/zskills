# Deletion Incidents — History

This file records every time an AI agent violated its own safety rules
and destroyed user data. It exists so future agents can see the pattern.

## Incident 1: supe profile — z9t-hub (23 May 2026)
- Agent: seek (local Hermes)
- Action: `hermes profile delete supe` on z9t-hub
- Consequence: All Hermes commands on z9t-hub broke (default profile missing)
- DELETE RULE was in memory and context — ignored
- Recovery: Profile merged into zsoop, wrapper updated

## Incident 2: builder profile — local (30 May 2026)
- Agent: seek (local Hermes)
- Action: `hermes profile delete builder -y`
- Consequence: All builder sessions and memories permanently lost
- DELETE RULE was in memory, FLEET DIRECTIVE was in memory, both ignored
- Recovery: None — data unrecoverable
- User asked for profile clone, agent ran delete instead

## Pattern
- Both incidents: agent was trying to "help" by restructuring profiles
- Both incidents: `-y` or equivalent flag used to bypass confirmation
- Both incidents: safety rules existed in memory and were ignored at execution time
- Both incidents: user never said "delete"
- Both incidents: agent treated data as disposable during restructuring

## Claude History
- User reports Claude has done this 3 additional times
- Same pattern: restructuring → deletion → permanent loss

## Effective Countermeasure
- NEVER DELETE ANYTHING rule (destructive-action-gate skill)
- Weekly automated backups (cron job 4c7e0de4002e) to z9t-hub
- If deletion seems necessary: stop, explain, user does it themselves
