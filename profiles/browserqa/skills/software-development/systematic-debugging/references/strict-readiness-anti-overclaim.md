# Strict readiness and anti-overclaim protocol

Use this reference when a user asks whether a browser/hardware/integration feature is "working", "ready", "all modes", or similar.

## Lesson

A green smoke test is not readiness. Treat the system as broken until the specific end-to-end behavior is proven live.

Do not collapse these into "works":

- config/schema validation
- dry-run mode selection
- endpoint reachability
- `/api/status` returning OK
- screenshot existence
- no console errors
- one successful hardware capture
- stale report files from earlier sessions

These are liveness or plumbing signals only.

## Required sequence before claiming readiness

1. Re-verify the current process, port, URL, and route. Do not trust stale server state.
2. Exercise the exact user-facing path, not just an internal API unless the API is the product.
3. For every mode/control, verify intended behavior, not only state mutation.
4. Separate categories explicitly:
   - works end-to-end
   - partial/plumbing only
   - broken
   - untested
5. Include the failure signature, not just a count.
6. If hardware is involved, verify both hardware state and web/UI feedback loop. A hardware-only pass or UI-only pass is partial.
7. If persistence matters, reload/restart and re-check.
8. When the evidence is shallow, say so. Never round partial to pass.

## User correction captured

The user pushed back after a previous readiness report treated smoke checks as proof that Deck-Bench/SwarmDeck modes were working. The stricter retest showed the earlier claim had overcounted infrastructure checks and missed that no mode was fully proven end-to-end. Future QA should start from the user's prior: assume broken until live behavior proves otherwise.

## Report language

Prefer:

- "Smoke/plumbing passed; mode behavior is not proven."
- "0/N fully proven; X partial; Y failing."
- "This endpoint returns success, but the visible/user-intended behavior failed."

Avoid:

- "fully working"
- "all modes pass"
- "ready"
- "with evidence" when the evidence is only liveness/plumbing.
