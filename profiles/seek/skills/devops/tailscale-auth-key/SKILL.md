---
name: tailscale-auth-key
description: Generate pre-authorized Tailscale auth keys for the z9t.github tailnet. Uses TS_API_KEY from ~/.hermes/.env or env var. Creates reusable, pre-authorized keys that require no manual device approval.
version: 1.0.0
platforms: [macos, linux]
metadata:
metadata:
  hermes:
    tags: [tailscale, networking, fleet, dad-pi]
---

# Tailscale Auth Key Generation

Generate pre-authorized auth keys for adding devices to the `z9t.github` tailnet without logging into the Tailscale admin console.

For the full Dad Pi onboarding flow (watcher cron job, Hermes setup via SSH, Scout profile creation, blue theme), see `references/dad-pi-onboarding.md`.

Full fleet context and skillmd distribution workflow: `references/skillmd-distribution.md`.

## Prerequisites

- `TS_API_KEY` set in `~/.hermes/.env` (or as env var)
- `curl`, `python3`, `jq` (optional, for pretty output)

## Script

```
~/Documents/Code/utilities/tailscale-auth-key
```

Also available at `~/.hermes/scripts/tailscale-auth-key`.

## Usage

```bash
# Default: 90-day reusable pre-authorized key
tailscale-auth-key

# Custom description
tailscale-auth-key --desc "MacBook-Air-M2"

# Short-lived one-off key (24 hours)
tailscale-auth-key --hours 24 --no-reuse

# Ephemeral node (auto-removed when offline)
tailscale-auth-key --ephemeral --desc "CI-runner"
```

Outputs the auth key and the `tailscale up` command ready to paste on the target machine.

## Direct API (no script)

```bash
source ~/.hermes/.env  # loads TS_API_KEY
curl -X POST https://api.tailscale.com/api/v2/tailnet/z9t.github/keys \
  -H "Authorization: Bearer $TS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"capabilities":{"devices":{"create":{"reusable":true,"ephemeral":false,"preauthorized":true}}},"description":"Device-name","expirySeconds":7776000}'
```

## On the target machine

```bash
# macOS — install from website (App Store version lacks --ssh, --authkey flags work fine)
# Linux
curl -fsSL https://tailscale.com/install.sh | sh

# Join the tailnet
sudo tailscale up --authkey=<tskey-from-above>

# Verify
tailscale ip -4
```

## Troubleshooting Node Conflicts

If `tailscale up` fails with "node already exists" or the logout command errors:

**macOS:**
```bash
sudo tailscale down
sudo rm -rf /Library/Tailscale
sudo tailscale up --authkey=<key>
```

**Linux:**
```bash
sudo tailscale down
sudo rm -rf /var/lib/tailscale
sudo tailscale up --authkey=<key>
```

This wipes the stale node key and starts fresh. The auth key is reusable so re-auth works immediately.

## macOS SSH Access

Once on Tailscale, SSH may be blocked even though the machine is connected. Common fixes:

```bash
# Enable Remote Login (SSH server)
sudo systemsetup -setremotelogin on

# Add SSH key to authorized_keys
echo "ssh-ed25519 AAA..." >> ~/.ssh/authorized_keys
chmod 700 ~/.ssh && chmod 600 ~/.ssh/authorized_keys

# Allow sshd through macOS firewall
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --add /usr/sbin/sshd
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --unblockapp /usr/sbin/sshd
```

Bitdefender "firewall advice only applies to Windows" — macOS native firewall is the gatekeeper.

## Revoking a key

```bash
curl -X DELETE https://api.tailscale.com/api/v2/tailnet/z9t.github/keys/<key-id> \
  -H "Authorization: Bearer $TS_API_KEY"
```

## Dad's Pi

Current active key (created 2026-05-22, expires 2026-08-20):
```
tskey-auth-kxQdiLX62d11CNTRL-LmSxs7UCsY5UCo387CTdY5i84eTz8NvM
```

SSH once on Tailscale:
```bash
ssh-add /Users/max/.ssh/minidad_id_ed25519
ssh timoshaughnessy@<tailscale-ip>
```

Full Dad onboarding flow (auto-detect + setup): `references/dad-pi-onboarding.md`

## Pitfalls

- Tags require prior ACL configuration — keys with `"tags":["tag:something"]` fail if the tag isn't defined in the ACL policy. The script intentionally doesn't set tags.
- Descriptions must be alphanumeric (hyphens OK, no spaces or special chars in some cases).
- The API token at `~/.hermes/.env` has key creation scope but may not have delete scope — expired keys self-revoke.
- `expirySeconds` maximum is 7776000 (90 days).

## Related: Device Watcher

When onboarding a device that's expected to appear later (like Dad's Pi), pair this
skill with the watcher pattern in `remote-system-access`: a `no_agent` cron job running
`watch-dad-pi` (checks `tailscale status --json` for the hostname) chained via
`context_from` to an LLM-driven recon job. Device appears → detection within 2 min →
full recon within 5 min. Zero manual polling.
