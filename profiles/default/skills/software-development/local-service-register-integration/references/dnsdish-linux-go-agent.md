# DNSdish Linux Go service-register lane notes

Use these notes when implementing or reviewing a Linux local service-register agent that replaces an older shell helper while adding service discovery/reconciliation.

## Scope pattern

When replacing an existing host helper, preserve the legacy CLI surface first, then add the service-register suite. For DNSdish this meant keeping:

- `version`
- `selfcheck`
- `dry-run --config <path>`
- `apply --config <path> [--hosts /etc/hosts] [--rollback-dir <path>]`
- `rollback --record <path> [--hosts /etc/hosts]`

Then add:

- `services discover [--json]`
- `services register <name> --port N ...`
- `services list [--host HOST] [--json]`
- `services kill <name> [--force] [--yes]`
- `services reconcile`

This avoids breaking sudoers entries and existing automation while expanding capability.

## Implementation shape

A clean Go layout for this class:

- `cmd/<binary>/main.go`: stdlib `flag` CLI dispatch is enough for small helpers; Cobra is optional, not mandatory.
- `internal/hosts`: render/strip/compose/apply/rollback of managed hosts blocks.
- `internal/discover`: parsers for `ss -tlnp`, `docker ps --format json`, and `systemctl list-units` output.
- `internal/register`: thin HTTP client for Worker API; percent-escape path components and include bearer auth + user-agent.
- `internal/kill`: local kill executors and safety checks.
- `internal/config`: load `/etc/dnsdish/services.env` plus env overrides.
- `internal/model`: shared `ServiceEntry` schema.

## Verification checklist

Run all of these before calling the lane done:

```bash
go test -count=1 ./...
go build -o /tmp/dnsdish-linux-darwin ./cmd/dnsdish-linux
/tmp/dnsdish-linux-darwin version
/tmp/dnsdish-linux-darwin selfcheck
/tmp/dnsdish-linux-darwin services discover --json | python3 -m json.tool >/dev/null
CGO_ENABLED=0 GOOS=linux GOARCH=amd64 go build -trimpath -ldflags '-s -w' -o bin/dnsdish-linux ./cmd/dnsdish-linux
file bin/dnsdish-linux
```

Expected final binary for z is an ELF x86-64 statically linked executable.

## Systemd install shape

Ship units under `linux/systemd/`:

```ini
[Service]
Type=oneshot
EnvironmentFile=/etc/dnsdish/services.env
ExecStart=/usr/local/bin/dnsdish-linux services reconcile
```

Timer:

```ini
[Timer]
OnBootSec=30s
OnUnitActiveSec=60s
AccuracySec=5s
```

Install with root-owned `/etc/dnsdish/services.env` mode 0600 containing:

```bash
DNSDISH_TOKEN=<shared Worker bearer token>
DNSDISH_WORKER_URL=https://dns.a0k.dev
DNSDISH_HOST=z9t-hub
```

## Safety notes

- Protected names/processes should be refused by default: ssh/sshd, docker/containerd, tailscaled, systemd, NetworkManager, dbus, dnsdish*, and PID < 100.
- Process kill should be SIGTERM, bounded wait, then SIGKILL.
- Docker kill should be `docker stop --time 10`, never remove containers by default.
- Systemd kill should fail loud unless already running as root; do not silently sudo.
- Log kill attempts to `/var/log/dnsdish/kill.log` as root or user state dir otherwise.

## Pitfalls

- Do not capture missing Go/Homebrew as a durable skill rule; it is setup state. The durable verification pattern is the build/test/cross-build sequence above.
- Raw string JSON literals in Go tests should not contain escaped quotes. If generated via Python, check for accidental `\"` inside backtick strings.
- Avoid writing final artifacts with broad `make install` in a project where it may touch `/usr/local/bin`; build to `/tmp` and project `bin/` unless the user explicitly approves install/deploy.
