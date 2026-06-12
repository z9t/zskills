# Readiness vs smoke: adversarial QA lesson

When a user asks whether a browser/hardware system is "ready" or "fully working", do not accept a passing smoke test, stale report, or successful status endpoint as readiness proof.

## Failure pattern observed

A Deck-Bench/SwarmDeck check initially looked green because:

- `/api/status` returned OK.
- Static browser/API smoke passed after restart.
- Dry-run all-mode selection passed.
- Existing Continuity Camera evidence existed.

A stricter live test found the real state:

- The live 8787 process was stale: page loaded but `GET /api/task-board` returned 404.
- The all-mode dry-run script was hardcoded to a different port, so it could validate the wrong server.
- Real animation-enabled `/api/mode-select` found 0/18 fully proven modes, 5 partial modes, and 13 hard failures.
- The partial modes returned success but child animation frame POSTs printed `HTTP -1`, revealing a broken feedback loop masked by the endpoint response.

## Durable QA rule

For readiness claims, require a live end-to-end contract per feature/mode:

1. Verify the exact process and endpoint under test, not just any healthy endpoint.
2. Exercise the real path, not only dry-run or metadata validation.
3. Check downstream state after the action (`/api/device-state`, DOM state, persisted files, hardware feedback, etc.).
4. Treat subprocess output and nested feedback failures as first-class failures even if the parent API returns `ok: true`.
5. Count features as `working`, `partial`, or `failed`; do not collapse partials into pass.
6. Give the user the hard count before commentary.

## Useful test shape

For each configured mode/feature:

- POST the live action endpoint with real side effects enabled.
- Assert HTTP 200 and semantic `ok: true`.
- Assert runtime selected the requested mode.
- Assert device/browser state validates after the switch.
- Inspect child process logs for hidden failures such as timed-out callback POSTs.
- Restore runtime state after the sweep.

## Reporting language

Use blunt readiness categories:

- `Full end-to-end: N/M`
- `Partial: N/M`
- `Hard fail: N/M`
- `Not ready` unless every required path is full end-to-end.

If the user challenges readiness, immediately re-test with stricter criteria. Do not defend the prior pass.
