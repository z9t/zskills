# Profile description audit for Kanban assignees

Use this reference when the user asks whether every profile has a Kanban description or whether Kanban routing can describe all assignees.

## Durable lesson

Kanban-facing descriptions are sourced from each profile's `profile.yaml` `description` field. The fastest reliable audit is to inspect every on-disk profile under the active machine's Hermes profiles root and parse `profile.yaml`, not to infer from `hermes profile list` alone.

## Safe audit pattern

1. List on-disk profiles and Kanban assignees:
   - `hermes profile list`
   - `hermes kanban --board <board> assignees`
2. Parse `/Users/max/.hermes/profiles/*/profile.yaml` for:
   - file exists
   - YAML parses
   - `description` exists and is non-empty
   - optional `tags` exists and is useful
3. Treat profile backups / merged directories nested under a profile as non-assignee artifacts unless they appear as top-level profiles or Kanban assignees.
4. If descriptions are missing, patch `profile.yaml` conservatively with class-level routing text: what work the profile should receive, what evidence it should return, and what it must route elsewhere.
5. Validate with `hermes profile show <profile>` and a YAML parse. Avoid broad config mutation unless needed.

## Pitfalls

- Do not retry an approval-denied Kanban JSON command. If `hermes kanban assignees --json` is denied, use the plain assignee list plus direct `profile.yaml` inspection.
- Do not confuse aliases, distribution names, skin profile YAMLs, or nested backup `profile.yaml` files with active top-level profile descriptions.
- A description does not need the exact phrase "Kanban" if it clearly describes routing responsibility for that profile, but Kanban worker profiles should be explicit about role, lane, and evidence expectations.

## Good description shape

`<Role> for Kanban. Handles <task class>, routes <out-of-scope/gates>, and returns <evidence/artifact type>.`

Examples:

- `Execution runner for Kanban. Runs commands, scripts, tests, builds, deployments, and operational checks; reports exact stdout/stderr and artifact paths.`
- `Knowledge and skills curator for Kanban. Converts completed work into durable docs, source packs, NotebookLM/QMD entries, and reusable Hermes skills.`
- `Marketing department SOOP/head coordinator. Uses Marketing evidence labels and routes claims, measurement, credentials, live platform mutations, and implementation work to the right review owner.`
