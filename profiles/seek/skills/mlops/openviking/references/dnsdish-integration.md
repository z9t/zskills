# DNSdish Integration — Friendly Hostnames for z9t-hub Services

DNSdish is a macOS menu bar app + Linux CLI that manages `/etc/hosts` entries.
It gives z9t-hub Tailscale services friendly hostnames (like `ov.z9t.me`,
`skillmd.a-eyes.dev`) that resolve locally without Cloudflare tunnels.

## Architecture

```
DNSdish config (~/Library/Application Support/dnsdish/config.json)
        │
        ▼
dnsdish-linux apply --config <config> --hosts /etc/hosts
        │
        ▼
/etc/hosts entries (idempotent managed block)
        │
        ▼
DNS resolution: ov.z9t.me → 100.123.250.84 (locally, no tunnel needed)
```

## Key paths

| Path | Purpose |
|---|---|
| `~/Documents/Code/DNSdish/` | Project root |
| `~/Documents/Code/DNSdish/linux/bin/dnsdish-linux` | CLI binary (symlink to compiled darwin binary) |
| `~/Documents/Code/DNSdish/linux/bin/dnsdish-darwin` | macOS ARM64 binary (compiled from Go source) |
| `~/Documents/Code/DNSdish/linux/bin/dnsdish-apply-local-mac` | Apply script (sudo apply + flush DNS + smoke test) |
| `~/Library/Application Support/dnsdish/config.json` | Site entries config |

## Binary compilation

The `dnsdish-linux` binary in the repo is an ELF x86-64 Linux binary. It won't
run on macOS. Compile for macOS:

```bash
cd ~/Documents/Code/DNSdish/linux
GOOS=darwin GOARCH=arm64 go build -o bin/dnsdish-darwin ./cmd/dnsdish-linux/
ln -sf bin/dnsdish-darwin bin/dnsdish-linux  # so apply-local-mac script works
```

Requires Go (`brew install go`). The binary is statically linked.

## Config format

```json
{
  "redirectsEnabledGlobally": true,
  "sites": [
    {
      "applyMethod": "hosts",
      "enabled": true,
      "hostname": "ov.z9t.me",
      "id": "<UUID>",
      "lastCheck": {},
      "name": "OpenViking on z9t-hub",
      "notes": "OpenViking context database on z9t-hub via Tailscale.",
      "routeType": "tailscale",
      "target": "100.123.250.84"
    }
  ]
}
```

Fields:
- `hostname` — the DNS name to resolve locally
- `target` — the IP address (usually Tailscale IP `100.123.250.84` for z9t-hub)
- `enabled` — `true` to activate
- `routeType` — `"tailscale"` for Tailscale-routed services
- `applyMethod` — always `"hosts"` for DNSdish-managed entries

## Current z9t-hub entries

| Hostname | Target | Service |
|---|---|---|
| `skillmd.a-eyes.dev` | 100.123.250.84 | SkillMD MCP (port 8765) |
| `nblm.a0k.dev` | 100.123.250.84 | NotebookLM MCP (port 18028) |
| `ov.z9t.me` | 100.123.250.84 | OpenViking (port 1934) |

## Applying changes

After editing the config:

```bash
# Full apply (adds to /etc/hosts, flushes DNS, smoke tests skillmd)
~/Documents/Code/DNSdish/linux/bin/dnsdish-apply-local-mac

# Or manual:
sudo ~/Documents/Code/DNSdish/linux/bin/dnsdish-darwin apply \
  --config "$HOME/Library/Application Support/dnsdish/config.json" \
  --hosts /etc/hosts
dscacheutil -flushcache
sudo killall -HUP mDNSResponder
```

Verify: `dscacheutil -q host -a name ov.z9t.me` should show `ip_address: 100.123.250.84`.

## SkillMD server

The SkillMD MCP server runs on z9t-hub as a systemd service. See
`references/skillmd-server.md` for operational details.
