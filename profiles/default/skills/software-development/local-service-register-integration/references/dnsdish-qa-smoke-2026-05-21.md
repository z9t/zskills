# DNSDish QA smoke notes — 2026-05-21

Reusable lessons from a DNSDish status/QA pass covering a macOS menu-bar app, Cloudflare Worker service register, and Linux Go agent.

## Smoke sequence that worked

1. Build/test each lane independently before UI QA:
   - repo root: `swift build` and `swift test`
   - Worker dir: `npm test && npm run typecheck && npm run build`
   - Linux dir: `go test -count=1 ./... && make linux-amd64`
2. Launch macOS app through the project script, then verify a real process exists and inspect menu/settings through accessibility automation.
3. Exercise non-mutating app behavior first: config display, Keychain configured/not-configured status, local discovery summaries, dry-run hosts rendering.
4. For Worker local QA, use a temporary `.dev.vars` file for local `wrangler dev` secrets. Passing `DNSDISH_TOKEN=... npx wrangler dev ...` did not make auth pass in this session; `.dev.vars` did. Remove it after the smoke if it contains a real token.
5. Worker route smoke:
   - public `/` JSON/HTML
   - unauthorized `/v1/services` returns 401
   - POST `/v1/services/:host/:name` canonicalizes route host/name and sorts/dedupes ports
   - GET list and `?host=` filter
   - POST `kill-request` and GET `kill-status`
   - DELETE service
6. Run Linux agent selfcheck and dry-run against the app config; do not apply/rollback unless explicitly asked.

## Pitfalls observed

- Keep generated Worker dev state out of handoffs: remove `.wrangler/` and temporary `.dev.vars`; ensure ignore/docs cover them.
- A service-register schema with `kill.strategy: "none"` should not require a non-empty target, or docs/tests must say that `none` is not accepted. This is a common advertise-only service case.
- macOS SwiftUI menu/settings QA is easier through AX dumps, but unnamed SwiftUI buttons/headings often appear as `missing value`; add accessibility labels when the UI is meant to be automatable.
- Privileged helpers are a separate shipping gate. If Settings says the LaunchDaemon is not found, hosts apply may still be dev/admin-prompt only even though the app launches fine.
- Supervisor/Kanban workers launched on the wrong host can report path-missing and remain stale/running; validate worker host/workdir before treating Kanban progress as real build evidence.

## Report shape that was useful

Return a short status with: dirty tree count, per-lane gate results, app launch/process, UI observations, local config, Worker smoke result, Linux agent smoke result, bugs/gaps, and next steps. Avoid dumping full logs unless needed; mention exact paths and commands.
