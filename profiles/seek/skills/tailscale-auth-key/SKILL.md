---
name: tailscale-auth-key
description: Generate pre-authorized Tailscale auth keys for the z9t.github tailnet without logging into the admin console. Use TS_API_KEY from ~/.hermes/.env. Use when the user asks to add a device to Tailscale, create an auth key, or onboard Dad's Pi.
user-invocable: true
allowed-tools:
  - Bash(curl *)
  - Bash(ssh *)
  - Bash(grep *)
  - Bash(echo *)
  - Read
  - Write
---

# Tailscale Auth Key Generation

Generate pre-authorized auth keys for the z9t.github tailnet via the Tailscale API. No browser login required.

## Script

```
~/Documents/Code/utilities/tailscale-auth-key
```

Also on skillmd at `scripts/tailscale-auth-key`.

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
curl -fsSL https://tailscale.com/install.sh | sh
sudo tailscale up --authkey=<tskey-from-above>
tailscale ip -4
```

## Revoking

```bash
curl -X DELETE https://api.tailscale.com/api/v2/tailnet/z9t.github/keys/<key-id> \
  -H "Authorization: Bearer $TS_API_KEY"
```

## Dad's Pi

Current active key: `tskey-auth-kxQdiLX62d11CNTRL-LmSxs7UCsY5UCo387CTdY5i84eTz8NvM`
Expires 2026-08-20. Pre-authorized, reusable.

SSH once on Tailscale: `ssh-add /Users/max/.ssh/minidad_id_ed25519`

## Pitfalls

- Tags require prior ACL config — keys with unknown tags fail. This skill doesn't set tags.
- Descriptions: alphanumeric + hyphens only.
- `expirySeconds` max: 7776000 (90 days).
- API token at `~/.hermes/.env` — create scope only (not delete).
