# Department Skill Lane Dispatch Pattern

Session-derived reference for prompt-bundle → Kanban lane work.

Use when a user has prepared prompt files for multiple departments/workstreams and asks to send them to SOOP/Kanban and begin immediately.

## Pattern

1. Verify prompt files exist.
2. Create a parent coordination card assigned to `soop` or the relevant coordinator.
3. Create one child card per department/workstream with:
   - exact prompt path
   - expected artifact title/path convention
   - required flow
   - non-goals and safety rules
   - no forced skills unless assignee skill availability is known
4. If the user said "begin now", do not leave children gated behind a slow parent. Either:
   - let the parent complete and promote children, or
   - unlink/remove dependency gates and dispatch the children directly.
5. Run `hermes kanban dispatch` and then verify actual states with `hermes kanban show`, `runs`, or `list`.
6. Report parent, child, review, and synthesis cards separately.

## Status report shape

- Parent coordination card: `<id>` — `<status>` — `<assignee>`
- Department cards:
  - `<department>`: `<id>` — `<status>` — `<assignee>`
- Review/synthesis gates, if any:
  - `<id>` — `<status>` — `<assignee>` — artifact path
- Artifacts found:
  - paths
- Blockers/provisional notes:
  - concise bullets

## Pitfalls

- Do not say review/distribution happened if only prompt files exist.
- Do not treat source docs as departmental approval.
- Do not leave cards in `todo` or dependency-gated state when the user explicitly asked to begin now.
- Do not force-load skills onto unknown profiles; unknown forced skills can crash workers before they start.
