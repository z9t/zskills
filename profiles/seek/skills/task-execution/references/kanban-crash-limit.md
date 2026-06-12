# Kanban Crash Limit & Escalation Chain

## Configuration (z9t-hub)

```yaml
kanban:
  failure_limit: 5
  on_failure_assignee: zsoop
```

Local already had failure_limit: 2. z9t-hub was missing it (defaulted infinite — hence 146x crash loops).

## Escalation Flow

Agent crashes x5 → auto-blocked → assigned to zsoop → zsoop reviews logs → fixes if trivial → can't fix → qa-eval diagnoses → soop approves → soop unblocks → unresolvable → Telegram ping via zsoop to Max

## Telegram Notification

```bash
hermes kanban notify-subscribe <task_id> --platform telegram --chat-id <CHAT> --notifier-profile zsoop
```

## The 146x Crash Incident

Cause: Duplicate Telegram bot tokens across supe, zscout, zsoop caused polling conflicts. Gateway crashed mid-write to SQLite kanban DB, corrupting indexes. DB corruption prevented cards from completing, so dispatcher kept re-spawning — 146 times.

Fix: Strip TELEGRAM_BOT_TOKEN from all non-gateway profiles. Failure_limit:5 prevents recurrence.
