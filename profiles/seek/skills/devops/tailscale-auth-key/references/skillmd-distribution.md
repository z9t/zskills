# Skillmd Distribution

The `tailscale-auth-key` skill and script are distributed to the skillmd MCP
server on z9t-hub so all Hermes profiles and fleet nodes can access them.

## Locations

| Artifact | Path |
|---|---|
| Skill (local) | `~/.hermes/profiles/seek/skills/devops/tailscale-auth-key/SKILL.md` |
| Skill (skillmd) | `z9t-hub:/srv/skillmd/library/skills/tailscale-auth-key/` |
| Script (local) | `~/Documents/Code/utilities/tailscale-auth-key` |
| Script (hermes) | `~/.hermes/scripts/tailscale-auth-key` |
| Script (skillmd) | `z9t-hub:/srv/skillmd/library/scripts/tailscale-auth-key` |
| API key | `~/.hermes/.env` (`TS_API_KEY`) |

## How to push to skillmd

Skillmd runs on z9t-hub (100.123.250.84:8765), HTTP MCP transport, behind a
token at `/etc/skillmd/token`. Skills live in `/srv/skillmd/library/skills/<name>/`.

Each skill directory needs:
- `SKILL.md` — YAML frontmatter with `name`, `description`, `user-invocable`, `allowed-tools`
- `manifest.yaml` — `name`, `description`, `tags`, `vars`, `files`

Push workflow:
```bash
# Create directory
ssh z9t-hub 'mkdir -p /srv/skillmd/library/skills/<skill-name>'

# Copy SKILL.md and manifest.yaml
scp SKILL.md z9t-hub:/srv/skillmd/library/skills/<skill-name>/SKILL.md
scp manifest.yaml z9t-hub:/srv/skillmd/library/skills/<skill-name>/manifest.yaml

# Copy script if applicable
scp <script> z9t-hub:/srv/skillmd/library/scripts/<script-name>
ssh z9t-hub 'chmod +x /srv/skillmd/library/scripts/<script-name>'
```

## Fleet Context (2026-05-22)

Tailnet: `z9t.github`, MagicDNS: `tailb2aa70.ts.net`, UserID: `5162275895873660`.

Active fleet nodes (from `tailscale status`):

| Node | IP | Notes |
|---|---|---|
| maxs-macbook-pro | 100.104.64.99 | Max's MBP (this machine) |
| z9t-hub | 100.123.250.84 | Ubuntu 24.04, skillmd + Hermes gateway |
| z9t-Macmini | 100.111.88.69 | Ubuntu 22.04 |
| rend-wsl | 100.73.145.120 | Mike's WSL |
| REND | 100.79.233.68 | Mike's Windows, port 2222 |
| m2 | 100.89.103.68 | Temporary, being returned |
| Dad's Pi | NOT YET CONNECTED | Auth key ready, awaiting install |

## Dad's Pi Setup Reference

- **Device:** Raspberry Pi 5 (garage)
- **User:** timoshaughnessy
- **SSH key:** `~/.ssh/minidad_id_ed25519` (on Max's MBP)
- **Runs:** Portainer, Home Assistant, Grafana, InfluxDB, Pi-hole
- **Local IP:** 192.168.4.45 (unreachable remotely until Tailscale)
- **Auth key:** `tskey-auth-kxQdiLX62d11CNTRL-LmSxs7UCsY5UCo387CTdY5i84eTz8NvM`
- **Apple Notes:** Note #274 "Scout" — collaborative note with full reference for Dad
- **Project:** `~/Code/dad-homeops/` — plan and session docs
