# Kanban board scope / visibility troubleshooting

Use this when a user reports "I’m on the wrong board" or "I can’t see my tasks":

1. Run a global check:
   - `hermes kanban list --json`
   - confirm whether expected tasks are present and note their `tenant`/`assignee`.
2. Filter by expected owner:
   - `hermes kanban list --assignee <profile> --json`
3. If your setup uses tenants, repeat both commands with `--tenant <tenant>`.
4. Compare results:
   - Missing tasks + `tenant` differs from `<unset>` usually means a tenant scoping mismatch.
   - Missing by assignee usually means wrong profile mapping in the user request/dispatch path.
5. In user-facing response, report the exact checks run and the board assumptions before creating new cards.

Avoid concluding “task disappeared” until both default and tenant-scoped views have been checked.
