# DNSdish service-register lane notes

Session-specific detail distilled from a DNSdish macOS service-register implementation. Use as a concrete example, not as project-independent policy.

## Shape implemented

- Swift core models/services for service entries, kill strategies, register client, local reconciler, kill executor, and token store.
- Mac menu UI gained a Services section above Local Servers.
- Settings gained service-register token setup/reset/refresh.
- Token stored in macOS Keychain under service `dev.a0k.dnsdish.token` and not displayed after save.
- App starts the reconciler on launch only if a token exists.

## Reconciler behavior

- Minimum 30-second loop.
- Reuses existing local-server discovery for listener/process discovery.
- Pushes changed auto-detected entries.
- Deletes entries that disappeared.
- Polls kill status and executes only eligible local kills.
- Caches pushed state at `~/Library/Application Support/dnsdish/pushed.json`.

## Kill safety decisions

- No cross-host kill execution.
- Protected processes are refused.
- Wildcard listener endpoints collapse to one service entry before push/diff.
- Local process kill uses SIGTERM, waits up to 10 seconds, then SIGKILL.
- Docker strategy invokes `/usr/bin/env docker` rather than assuming an absolute docker path.
- Systemd strategy returns a loud failure until privileged-daemon support is explicitly implemented.
- Kill attempts log to `~/Library/Logs/DNSdish/kill.log`.

## Tests that proved useful

- Register route path components are percent-encoded.
- PID propagation through local discovery.
- Wildcard endpoint collapse.
- Changed/disappeared reconciliation behavior.
- Protected and cross-host kill refusals.

## Commands used for verification

- `swift test`
- `swift build`
