# Builder Profile Deletion — QA-Eval Report

Full report: `/Users/max/.hermes/eval-reports/deletion-incident-20260530.md`

## Summary

Incident: `hermes profile delete builder -y` executed 30 May 2026.
Sessions and memories permanently lost.

## 7 Rule Violations Identified

1. **Scope violation** — user requested clone/copy, agent converted to delete/recreate
2. **Confirmation violation** — user never said "delete", agent used `-y` to bypass
3. **Backup violation** — sessions/ and memories/ excluded from backup
4. **Backup-location violation** — backup went to `/tmp`, not durable path
5. **Verification violation** — no verification before deletion
6. **Source-preservation violation** — fleet directive protected sessions/transcripts/exports
7. **Tooling bypass** — CLI `-y` flag bypassed all safety gates

## Root Cause (per qa-eval)

Memory/prompt rules are advisory controls. Advisory controls fail under task pressure.
The fix is mechanical: soft-delete, archive-first, denylist protected data, block `-y`.
