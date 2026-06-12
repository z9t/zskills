# Kanban routing checks for QA eval tasks

Use this when a QA task appears stalled, invisible locally, or assigned to a profile name that may not match the running worker fleet.

## Durable lesson

Before concluding there is no task or no inbox message, check the Kanban board on the host where the upstream system runs and verify that the task assignee matches an actually registered/live worker profile.

A common failure mode is a near-miss profile name: e.g. task assigned to `qa-eval` while the available worker profile is named `zqa` or another site-specific alias. The task can be `ready` but never picked up.

## Minimum routing evidence to collect

- task id and title
- task status
- assignee
- host/board checked
- ready age or stale diagnostic, if present
- available worker/assignee names, if known
- requested next action: reassign, spawn correct worker, or fix alias/config

## Reporting pattern

```text
Task: <id>
Status: <ready|blocked|...>
Assignee: <task assignee>
Host/board: <host>
Routing issue: <assignee does/does not match live worker profile>
Next action: <reassign to X | start worker for Y | update mapping>
```

Do not save a one-off hostname or transient outage as a rule. Save the routing pattern: stale ready task + assignee/profile mismatch.