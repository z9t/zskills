# Cross-Department Parent Routing

Session lesson: when a task is nominally about one department but requires review, ownership, or artifacts from several departments, the Kanban parent belongs to the org-level coordinator (`soop`) or an appropriate umbrella coordinator, not the subject department specialist.

## Trigger

Use this pattern when a card mentions multiple review/owner lanes such as Eval, Security/macsec, Dev, Design, Knowledge, Ops, and a subject department.

## Correct pattern

1. Create a parent card assigned to `soop` / umbrella coordinator.
2. State why the work is cross-departmental.
3. Have the parent create/coordinate child lanes for the specific departments.
4. Assign the subject department (`soop-marketing`, `soop-sec`, etc.) only as one child/review lane unless it truly owns the whole workflow.
5. Verify spawned child cards and artifacts, not just parent completion.

## If misrouted

If a parent was mistakenly assigned to a specialist department:

1. Inspect live status and runs.
2. Reclaim the running card if needed.
3. Block it as superseded with a clear comment.
4. Create the correct umbrella parent and reference the superseded card.
5. Dispatch and verify the new parent spawned.

## Example

Marketing profile alignment included Marketing, Eval, Security, Dev, Design, Knowledge, and Ops review. The correct parent was `soop`; `soop-marketing` was a child/review lane, not the parent coordinator.
