# Active review + dispatch loop for sign-off/orchestrator sessions

Use this when the user asks for an update while you are acting as the sign-off/orchestrator profile on an active board, especially when workers block tasks as `review-required`.

## Goal

Do not only report stale status. If a worker has produced a review-required handoff, actively close the loop: inspect, verify, accept/reject, then dispatch the next dependency.

## Loop

1. Get board state with explicit board slug:
   - `hermes kanban --board <board> stats`
   - `hermes kanban --board <board> list --status running --json`
   - `hermes kanban --board <board> list --status blocked --json`
   - `hermes kanban --board <board> list --status ready --json`
2. For each blocked `review-required` card:
   - Read recent run summary and log tail.
   - Verify the worker's explicit claims with the cheapest safe commands.
   - Inspect generated files/reports that are part of acceptance criteria.
   - Run secret/leak checks when the work touches credentials or env injection.
3. If claims pass:
   - Complete the card with a structured review summary and metadata.
   - Include exact verification commands and key caveats.
   - Immediately run `hermes kanban --board <board> dispatch` so dependent work starts.
4. If claims fail:
   - Block or create a linked follow-up task with concrete failure evidence.
   - Do not leave a vague “needs review” state.
5. Report to the user concisely:
   - counts by status
   - what changed since last update
   - current running/blocked task
   - next expected cards

## Long-running gated tournament loop

For tournament-style boards with primary reports → cross-reviews → final synthesis, do not treat an update turn as mere status reporting. Take one concrete orchestration step:

1. Inspect the root graph with `hermes kanban show <id> --json` for every primary, review, and synthesis card; verify `parents`/`children` at top level, not only inside the nested task object. If known ids all return `no such task`, immediately run `hermes kanban boards list --json` and retry with the correct `--board <slug>`; scheduled checks often run after another board has become current.
2. Check artifact presence for each completed or apparently-near-complete lane. A worker may have written report files before marking the card done; report those as partial evidence, not completion. Conversely, a task can be marked `done` and later receive a failure/iteration-budget event, so inspect recent events before treating completion as clean.
3. If only one parent remains running, verify it is alive with recent heartbeat/events and, when useful, `ps` for the worker process. Inspect progress with `hermes kanban log <task_id> --tail <bytes>`; do not assume `tail --lines` exists on every Hermes CLI version.
4. Wait/poll briefly only when it can unlock the next dependency during this turn. After polling, run `hermes kanban dispatch` to promote eligible children.
5. Scope the user-facing update to the requested graph. If dispatch reports unrelated crashed/blocked tasks elsewhere on the board, note them only when they affect this graph; otherwise do not let unrelated board noise obscure the answer.
6. If a dependency card is repeatedly respawned but never makes progress because the assigned profile cannot start or cannot call its model (for example, provider quota/balance errors, unknown required skill during worker startup, or clean exit without `kanban_complete`/`kanban_block`), stop the crash loop: inspect `hermes kanban log <task_id> --tail <bytes>`, record the concrete startup/runtime failure in a block/comment, and mark the card `blocked` as an orchestrator hold. Do not keep dispatching a card that is only burning retries. Report the two recovery choices explicitly: repair the assigned profile/runtime and retry, or reassign the card to a working existing profile with a caveat about the tournament rule.
7. For scheduled follow-up checks, prefer relative schedules such as `40m` / `30m` unless an exact timezone-aware ISO timestamp is required. After creating or updating the cron job, immediately verify `next_run_at` is in the future with `cronjob(action='list')` or `hermes cron list --all`; if `next_run_at` is `None` and `last_run_at` is also empty, the job is armed but not actually due to fire.
8. Stop with an explicit judgement: goal complete, still gated on a named card, or blocked and needs user input.

## Verification style

- Prefer command-level verification over trusting worker summaries.
- For repo/project validation, rerun the advertised gate (`make validate`, `pytest`, `npm test`, etc.) in the task workdir.
- For generated migration/dry-run reports, read the report and verify it does not include secret values.
- For wrapper tools like `bw-env`, note that preserving child stdout/stderr is correct, but child commands can still print secrets if explicitly told to; record that caveat in metadata/docs.
- If you make a trivial reviewer fix, rerun the gate and disclose the exact patch in the completion summary.

## Credential-human-gate nuance

If the task involves Keychain/API tokens, never print or retrieve the secret. Presence-only checks are OK. If sandboxed checks cannot see a Keychain item but the human verifies the exact location or a worker-specific keyring bridge, unblock only with a caveat that distinguishes the temporary worker bridge from the long-term product invariant.
