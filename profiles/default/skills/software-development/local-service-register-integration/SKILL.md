---
name: local-service-register-integration
description: "Build local service-discovery/register integrations for desktop or daemon apps: listener discovery, remote register reconciliation, token storage, and safe local kill controls."
---

# Local Service Register Integration

Use this skill when adding or reviewing a feature that discovers local listening services and syncs them to a remote service register, especially when the app also accepts remote kill/stop requests.

## Core workflow

1. Define a small domain model first:
   - stable service identity
   - endpoint host/port/protocol
   - process id/name when available
   - discovery source (`auto`, `manual`, etc.)
   - protection/kill eligibility fields
2. Keep the register client thin and deterministic:
   - percent-encode route/path components
   - make HTTP method, path, body, response shape explicit
   - surface non-2xx responses with useful body text
   - never log bearer tokens or saved secrets
3. Add a reconciler rather than one-shot pushes:
   - discover local listeners
   - normalize/dedupe entries before diffing
   - push only changed entries
   - delete entries that disappeared
   - cache pushed state locally so restart does not spam the register
   - enforce a minimum poll interval so UI refreshes cannot create tight loops
4. Store credentials in the platform secret store:
   - macOS: Keychain
   - Linux: secret-service/libsecret or root-readable config only if appropriate
   - show a saved/not-saved status; do not echo the token after save
5. Treat remote kill as a privileged safety boundary, not just an API action.

## Kill-control safety checklist

Before implementing remote kill/stop execution, require all of these:

- Only execute kill requests for the same local host/instance that registered the service.
- Refuse protected/system processes by default.
- Require a local PID or a narrow, verifiable process identity; never kill by broad name alone unless the product explicitly owns that process group.
- Prefer graceful termination first, then bounded wait, then force kill only if the process is still alive.
- Log every attempted kill with timestamp, service id, PID/identity, strategy, and outcome.
- If the requested strategy needs privileged integration that is not implemented yet, return a loud failure instead of silently falling back.

## Discovery normalization pitfalls

- Wildcard listeners (`0.0.0.0`, `::`, `*`) can create duplicate-looking endpoints. Collapse or canonicalize them before comparing with the pushed cache.
- PID/process-name lookup can fail on permission boundaries; model it as optional and keep reconciliation working.
- Local discovery often returns transient listeners. Cache and diff, but do not assume disappearance means malicious failure.
- Advertise-only services are common. If the API models `kill.strategy: none`, either allow an empty kill target for that strategy or make the schema/docs/tests explicitly reject `none`; do not accidentally require a fake target.

## Verification

When QAing an existing service-register integration, test every lane separately before trusting the combined UI:

- desktop/app lane: build/test, launch the app, verify process/menu/settings, inspect configured/not-configured credential statuses without reading secrets
- Worker/register lane: test/typecheck/build, run local dev with a temporary local secret file when the platform expects one, check public root, unauthorized auth, upsert/list/filter/delete, and kill request/status routes
- Linux/VPS agent lane: unit tests, cross-build artifact, `selfcheck`, and `dry-run` against config; avoid `apply`, `rollback`, install, or kill actions unless explicitly authorized
- Kanban/supervisor lane: confirm any worker actually ran on the host/workdir that contains the repo before counting it as evidence

Clean up transient QA artifacts such as `.dev.vars` and `.wrangler/` before reporting, and call out missing privileged helpers separately from app launch success.

Run both test and build commands for the project. Add tests for:

- route/path encoding
- changed-entry diffing
- disappeared-entry deletion
- wildcard endpoint normalization
- token redaction / not displaying stored secrets
- kill refusal for remote host mismatch
- protected process refusal
- graceful-then-force kill behavior where the platform allows it

For Linux agents that replace an older shell helper, also verify the compatibility surface and cross-compiled artifact:

- legacy commands still work (`version`, `selfcheck`, `dry-run`, `apply`, `rollback`)
- service commands produce valid JSON/table output (`discover`, `register`, `list`, `kill`, `reconcile`)
- cross-build produces the intended static Linux binary (`file bin/<name>` should show ELF for the deployment architecture)
- systemd unit/timer files are shipped with install notes, not just code
- avoid unapproved `make install`/system writes; build to `/tmp` or project `bin/` unless the user explicitly asks to deploy

## Cloud control-plane expansion

When a local service register starts spanning localhost, public DNS, VPS/hosting, and mail, stop treating those as separate feature lanes. Add a single inventory graph/snapshot layer that can connect `device -> service -> exposure -> domain -> nameserver/DNS record -> hosting provider -> mail posture`. The cloud register/Worker should store sanitized snapshots and event summaries only; provider credentials remain local in Keychain or root-only env files.

Before expanding scope, verify every lane that already exists (macOS Swift app, Worker, Linux/VPS agent) and checkpoint a dirty tree. Then phase work as: local inventory graph first, cloud snapshot hub second, VPS/hosting mapping third, mail posture fourth, registrar writes last with typed confirmation and propagation verification.

## Credential consolidation for local/cloud registers

For desktop apps that read credentials from Keychain but users also maintain `.env` / `.auth` drops, add a secret-safe consolidation pass before declaring credentials missing:

- Search the project `.auth`, user auth drop, app-support directory, and user dot-dir conventions for credential *presence* only; print key names and file modes, never values.
- Map source credentials to the app's exact secret-store service/account names; if the app reads Keychain, disk env files alone do not mean it is configured.
- Prefer clean shell-env files for automated import; treat unstructured notes/secret dumps as manual or parser-with-exact-anchors only.
- Make import tools dry-run by default and require an explicit `--apply`; the output should say which target services will be written, not what values will be written.
- Tighten local secret file permissions (`0600`) as part of the consolidation pass.
- Add a repeatable credential-status script and a repo QA smoke script when the same checks were done manually during QA.

## References

- `references/dnsdish-service-register-lane.md` — DNSdish macOS implementation notes and acceptance details from a completed service-register lane.
- `references/dnsdish-linux-go-agent.md` — DNSdish Linux Go rewrite notes: legacy CLI preservation, service commands, cross-build checks, systemd timer shape, and kill safety pitfalls.
- `references/dnsdish-holy-land-control-plane.md` — expansion pattern for unifying localhost services, DNS/nameservers, VPS/hosting, mail posture, and sanitized Worker snapshots.
- `references/dnsdish-qa-smoke-2026-05-21.md` — repeatable QA smoke sequence and pitfalls for DNSDish-style macOS app + Worker register + Linux agent integrations.
- `references/dnsdish-credential-consolidation-2026-05-21.md` — secret-safe pattern for mapping disk `.env` / `.auth` credential drops into exact app Keychain/runtime services without printing values.
