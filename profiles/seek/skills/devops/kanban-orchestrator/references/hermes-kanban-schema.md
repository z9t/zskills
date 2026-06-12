# Hermes Kanban DB Schema (tasks table)

The Hermes Kanban uses SQLite. The primary table is `tasks`.

## Core columns (always present)

| Column | Type | Notes |
|--------|------|-------|
| `id` | TEXT PK | Task ID, e.g. `t_7db02ee0` |
| `title` | TEXT NOT NULL | Human-readable title |
| `body` | TEXT | Task description/instructions (NOT `description`) |
| `assignee` | TEXT | Profile name assigned to the task |
| `status` | TEXT NOT NULL | `todo`, `ready`, `in_progress`, `blocked`, `done`, `archived` |
| `priority` | INTEGER | Default 0, higher = more urgent |
| `created_by` | TEXT | Profile that created the task |
| `created_at` | INTEGER | Unix timestamp |
| `completed_at` | INTEGER | Unix timestamp (null if not done) |

## Common pitfalls

1. **Column is `body`, not `description`** — queries using `SELECT description FROM tasks` will fail with `sqlite3.OperationalError: no such column: description`
2. **No `updated_at` column** — use `completed_at` or check `task_events` for history
3. **Status values** are lowercase: `blocked` not `BLOCKED`
4. **`created_at` is INTEGER** (unix timestamp), not TEXT/ISO8601

## Task links (dependencies)

Table `task_links` with columns `parent_id` and `child_id`. A child stays in `todo` until all parents reach `done`.

## Full schema

```sql
CREATE TABLE tasks (
    id                   TEXT PRIMARY KEY,
    title                TEXT NOT NULL,
    body                 TEXT,
    assignee             TEXT,
    status               TEXT NOT NULL,
    priority             INTEGER DEFAULT 0,
    created_by           TEXT,
    created_at           INTEGER NOT NULL,
    started_at           INTEGER,
    completed_at         INTEGER,
    workspace_kind       TEXT NOT NULL DEFAULT 'scratch',
    workspace_path       TEXT,
    claim_lock           TEXT,
    claim_expires        INTEGER,
    tenant               TEXT,
    result               TEXT,
    idempotency_key      TEXT,
    consecutive_failures INTEGER NOT NULL DEFAULT 0,
    worker_pid           INTEGER,
    last_failure_error   TEXT,
    max_runtime_seconds  INTEGER,
    last_heartbeat_at    INTEGER,
    current_run_id       INTEGER,
    workflow_template_id TEXT,
    current_step_key     TEXT,
    skills               TEXT,
    max_retries          INTEGER,
    branch_name          TEXT,
    model_override       TEXT,
    session_id           TEXT,
    goal_mode            INTEGER NOT NULL DEFAULT 0,
    goal_max_turns       INTEGER
);
```
