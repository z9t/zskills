# Hermes Kanban CLI Command Map (Reference)

Use this when troubleshooting board visibility, task IDs, and status mismatches.

## Canonical read-only commands
- `hermes kanban list --json`
  - Full task list for active tenant/board context.
- `hermes kanban list --status <done|ready|blocked|todo|...> --json`
  - Status partitioning for quick accounting.
- `hermes kanban list --assignee <profile> --json`
  - Ownership view (who owns what).
- `hermes kanban list --tenant <tenant-id> --json`
  - Explicitly target a non-default namespace.
- `hermes kanban show <task-id> --json`
  - Detailed task record (runs, parents, events, comments, summary).

## Common misconception
- There is no `hermes kanban get` action in the current CLI.
  - Use `show` for retrieval.

## Board-context triage sequence
1. Capture environment quickly:
   - `echo "HERMES_TENANT=${HERMES_TENANT:-<unset>}"`
   - `echo "HERMES_PROFILE=${HERMES_PROFILE:-<unset>}"`
2. Read all tasks: `hermes kanban list --json`.
3. Segment by state: `hermes kanban list --status done|ready|blocked --json`.
4. Drill any disputed task with: `hermes kanban show <id> --json`.

## Dependency sanity checks
- Parent links are created at task creation time via `parents=[...]`.
- A child waits in `todo` until all linked parents are done.
- Use `parents` ordering carefully; command semantics are not negotiable in UI prose.