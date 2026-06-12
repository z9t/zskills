# Priority pivot / addendum during an active Kanban plan

Use when the user adds a new prompt/addendum to an existing Kanban plan and changes the priority order without asking you to implement anything yourself.

## Pattern

1. Read the addendum and identify whether it is:
   - a new independent lane,
   - a replacement for the current critical path,
   - a fallback path,
   - or only clarification for existing cards.
2. Inspect the current graph/status before editing it. In particular, find:
   - the root/spec card,
   - existing implementation cards,
   - QA/synthesis gates,
   - cards already running that should receive a comment rather than be modified destructively.
3. Preserve audit trail with comments on the root/spec, affected implementation, QA, and synthesis cards.
4. Create new cards for the new lane using real discovered profiles only.
5. If the addendum changes the critical path, link the new fast-path card into the relevant QA/synthesis gates and unlink the old blocker only when the old path is explicitly demoted to fallback/non-critical.
6. Leave fallback cards alive unless the user explicitly says to archive/cancel them.
7. Verify the final graph with `hermes kanban show <id> --json`, reading top-level `parents` / `children`.

## Example shape

Original path: `spec -> receiver -> Pushcut provider -> full QA -> synthesis`.

Addendum says Continuity Camera is now ASAP MVP and Pushcut is fallback:

- create `Continuity Camera provider` under `spec`, high integer priority,
- create `Continuity Camera QA` under the provider,
- create `Continuity Camera synthesis` under QA,
- comment the spec, Pushcut, full-QA, and synthesis cards,
- link `Continuity Camera provider -> full QA`,
- unlink `Pushcut provider -> full QA`,
- keep Pushcut provider card alive for remote/fallback work.

## Pitfall

Do not archive, cancel, or overwrite existing cards merely because a better MVP path appears. A priority pivot is usually a graph edit plus comments, not destructive cleanup.