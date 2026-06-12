# Stale review-required cleanup

Use this when the user asks to check or clear stale Kanban tasks after builders have blocked with `review-required`.

## Read-only audit

1. Enumerate boards, not just the active board:
   - Local default root is typically `~/.hermes/kanban/boards/*/kanban.db`.
   - Prefer `hermes kanban --board <slug> stats` and status lists when possible.
2. For each board, check non-terminal states:
   - `ready`, `running`, `review`, `todo`, `blocked`, `scheduled`, `triage`.
3. Treat stale candidates differently by state:
   - `running`: check `last_heartbeat_at`, `claim_expires`, `worker_pid`, and OS process liveness before reclaiming or parking.
   - `blocked` with `review-required`: usually completed worker output awaiting orchestrator/architect review, not a failed worker.
   - `ready/todo/review/triage`: stale if old and unclaimed; inspect assignee/profile validity before reassigning.
4. Inspect the task before action:
   - `hermes kanban --board <slug> show <task_id> --json`
   - read the latest comments/events for the builder handoff and block reason.

## Clearing review-required tasks

Only complete a blocked `review-required` task if you can verify the handoff claim cheaply and safely.

Verification examples:
- For a skill-loading task: run/confirm the named skills load, check duplicate candidates if that was part of acceptance, and confirm no forbidden config path was reintroduced.
- For a cron/script path task: run the exact script in both normal and expected cron/profile environments and confirm the expected sentinel output.
- Always check there is no active worker process before closing a stale blocked task.

Use explicit board selection when closing:

```bash
hermes kanban --board <slug> complete <task_id> \
  --summary "Reviewed by <profile> <date>: verified <claims>. Closing stale blocked review-required task." \
  --metadata '{"reviewer":"<profile>","decision":"complete_stale_review_required","verified":["..."]}'
```

Then verify the board is clean:

```bash
hermes kanban --board <slug> stats
hermes kanban --board <slug> list --status blocked --json
hermes kanban --board <slug> list --status ready --json
hermes kanban --board <slug> list --status running --json
hermes kanban --board <slug> list --status review --json
hermes kanban --board <slug> list --status todo --json
```

## When to assign to architect instead

Assign/reassign to `architect` instead of clearing when:
- verification would require design/architecture judgement rather than checking a concrete acceptance claim;
- the worker changed production code and no independent review exists;
- the handoff evidence is incomplete or contradicts the task success criteria;
- the task changed credentials, destructive operations, live config writes, or other human-gated surfaces;
- the user asked for architectural review rather than cleanup.

## Pitfalls

- Do not use the active-board default when multiple boards exist; pass `--board <slug>` for every command.
- Do not close a blocked task just because it is old; distinguish human-input blocks from review-required completion handoffs.
- Do not reassign a finished review-required task to architect if the acceptance criteria are already mechanically verifiable; that creates unnecessary board churn.
- Do not archive stale tasks as a substitute for closing or reviewing them. Archive is for completed/retired tasks after the lifecycle is resolved.
