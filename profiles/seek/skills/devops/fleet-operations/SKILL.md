---
name: fleet-operations
description: Operate the z9t fleet — SSH to nodes, check CANONICAL_FLEET.md before connecting, create Hermes profiles remotely, run service recon, manage Tailscale health. Use when the user says 'connect to Z', 'check the fleet', 'create a profile on z9t-hub', or 'what's running over there'.
version: 1.0.0
platforms: [macos, linux]
metadata:
  hermes:
    tags: [fleet, ssh, operations, z9t, profiles, infrastructure]
    related_skills: [systematic-debugging, profile-distribution]
---

# Fleet Operations

Operate the z9t fleet — SSH to nodes, verify against the canonical fleet
document, create profiles remotely, run service reconnaissance.

## When to Use

- User asks to "connect to Z" / "connect to z9t-hub" / "check what's running"
- Creating or configuring Hermes profiles on remote fleet nodes
- Running service inventories or health checks on fleet machines
- Debugging SSH or connectivity issues to any fleet node

## Iron Rule: CANONICAL_FLEET.md First

Before attempting SSH to any fleet node, check the canonical access document:

```
https://github.com/z9t/fleet/blob/main/CANONICAL_FLEET.md
```

This document is the source of truth for:
- Username (e.g., `z9t-hub` NOT `max` on Z)
- IP/hostname (Tailscale and LAN)
- Port
- Preferred SSH key
- Short aliases

Never assume you know the username, key, or hostname. The fleet document wins
over memory, session history, or assumptions. A wrong username can waste 10+
tool calls and user patience.

## Certainty Rule

State what you observe, not what you conclude. This applies to ALL findings,
not just connectivity.

- ✓ "I couldn't find 'embed' in the 358 model IDs returned by the API"
- ✗ "OpenRouter has no embedding models" (user may know of models by
  different naming conventions — check the website, not just the API)
- ✓ "The key returned 'API key not valid'"
- ✗ "The API key is invalid" (could be the wrong auth method, expired,
  or the endpoint expects a different credential format)

### Specific patterns that trigger this rule

| Trigger | Right response |
|---|---|
| User says a provider supports feature X | "Let me check" — not "It doesn't support X" |
| API returns an error | Quote the actual error. Don't summarise it as a conclusion. |
| A tool or endpoint doesn't respond | State what you sent and what came back. Don't declare the tool broken. |
| User contradicts a claim you made | Assume you're wrong. Say so. Don't defend or explain. |
| User mentions something you haven't verified | Say "I don't know" or "Let me check." Don't fill in with plausible-sounding certainty. |

If the user says it should work, believe them. You're missing information.
Own it quickly: "You're right, sorry." No qualifiers, no defences.

## Fleet Nodes

Current fleet from CANONICAL_FLEET.md:

| Short | Hostname | User | IP | Port | When to use |
|---|---|---|---|---|---|
| Z / z | z9t-hub | z9t-hub | 10.0.0.17 (LAN) | 22 | Home network only |
| zi | z9t-hub | z9t-hub | 100.123.250.84 (Tailscale) | 22 | Anywhere — bypasses MagicDNS |
| MM | mac-mini | z9t | 100.111.88.69 | 22 | Always via Tailscale |
| MBP | maxs-macbook-pro | max | 100.104.64.99 | n/a | Local only |
| M2 | m2.local | z9t | 100.89.103.68 | 22 | Always via Tailscale |
| R | REND | Mike | 100.79.233.68 | 2222 | Always via Tailscale |

**Dual-path for z9t-hub:** Use `ssh z` from home (LAN), `ssh zi` from everywhere else (Tailscale). When Mullvad VPN is active on either end, Tailscale may be unreliable — prefer LAN. When Mullvad is off, Tailscale works fine (25-60ms).

## SSH Config

Maintain SSH config entries for both LAN and Tailscale paths:

```
# LAN path — fast, only works on home network
Host z9t-hub Z z
    HostName 10.0.0.17
    User z9t-hub
    IdentityFile ~/.ssh/id_ed25519

# Tailscale direct — works from anywhere, no MagicDNS dependency
Host zi
    HostName 100.123.250.84
    User z9t-hub
    IdentityFile ~/.ssh/id_ed25519
    ConnectTimeout 10
    ServerAliveInterval 30
```

Use `ssh z` from home, `ssh zi` from everywhere else. `ssh MM` works from anywhere (mac-mini has no LAN path).

## Remote Profile Creation

To create a Hermes profile on a fleet node:

```bash
# 1. SSH to the node
ssh Z

# 2. Create the profile
/home/z9t-hub/.hermes/hermes-agent/venv/bin/hermes profile create <name>
```

For long-running remote research tasks, use tmux + `hermes -z` instead of
`delegate_task` — tmux sessions persist independently. See `references/remote-tmux-task-spawning.md` for the full pattern including auth verification and process monitoring.

```bash
# Quick spawn:
ssh zi "tmux new-session -d -s task-name && tmux send-keys -t task-name 'HERMES_HOME=... ~/.local/bin/hermes -z \"\$(cat /tmp/prompt.md)\"' Enter"
```

Always verify the profile's API keys match its configured provider BEFORE
spawning. Mismatch (e.g., MINIMAX_API_KEY in .env but `provider: openai-codex`
in config) causes silent API-call hangs. Check with:
# 3. Set model (prefer MiniMax for cost)
/home/z9t-hub/.hermes/hermes-agent/venv/bin/hermes -p <name> config set model.default MiniMax-M2.7
/home/z9t-hub/.hermes/hermes-agent/venv/bin/hermes -p <name> config set model.provider minimax
/home/z9t-hub/.hermes/hermes-agent/venv/bin/hermes -p <name> config set model.base_url https://api.minimax.io/anthropic

# 4. Set alias
/home/z9t-hub/.hermes/hermes-agent/venv/bin/hermes -p <name> profile alias <name> --name <letter>

# 5. Copy API keys from an existing profile
source /home/z9t-hub/.hermes/profiles/supe/.env
echo "MINIMAX_API_KEY=$MINIMAX_API_KEY" >> /home/z9t-hub/.hermes/profiles/<name>/.env

# 6. Write SOUL.md
cat > /home/z9t-hub/.hermes/profiles/<name>/SOUL.md << 'EOF'
...
EOF

# 7. Create cron jobs
/home/z9t-hub/.hermes/hermes-agent/venv/bin/hermes -p <name> cron create "schedule" "prompt" --name "job-name"
```

## Service Recon Commands

Quick inventory on z9t-hub:

```bash
# Running services
sudo systemctl list-units --state=running

# Docker containers
docker ps --format 'table {{.Names}}\t{{.Status}}\t{{.Ports}}'

# Listening ports
ss -tlnp

# Tailscale status
tailscale status

# Disk
df -h /

# RAM
free -h
```

### Key services and ports on z9t-hub

| Service | Port | Bound to | Auth |
|---------|------|----------|------|
| OpenViking (Caddy) | 1934 | 0.0.0.0 | API key (`X-API-Key` / `Authorization: Bearer`) |
| SkillMD MCP | 8765 | 100.123.250.84 | Bearer token (`/etc/skillmd/token`) |
| Caddy (general) | 80, 443 | 0.0.0.0 | Varies |
| SSH | 22 | 0.0.0.0 | SSH key |

OpenViking internal port 1933 is container-only — always go through Caddy on 1934.
SkillMD has allowed hosts: `z9t-hub`, `z9t-hub.tail-scale.ts.net`, `skillmd.a-eyes.dev`, `skillmd.z9t.me`.

## Profile Types on z9t-hub

Common profile roles for fleet deployment:

| Type | Example | Model | Role |
|---|---|---|---|
| Network ops | theo_netops | MiniMax-M2.7 | Service inventory, DNS, ports, Tailscale |
| Knowledge keeper | noel_knowall | MiniMax-M2.7 | Software docs, session archives, DB health |
| Recon | zscout | gpt-5.5 | SSH to remote systems, audits, fixes |
| Orchestrator | zsoop | gpt-5.5 | Task routing, Kanban oversight |

Prefer MiniMax for maintenance profiles (cheaper). Reserve GPT-5.5 for
reasoning-heavy profiles. Never use OpenRouter for GPT-5.5 — it's too
expensive via that provider.

## SSH Troubleshooting

Pulled from the now-absorbed `fleet-ssh-access` and `remote-system-access` skills.

### Connection Diagnostics

```bash
# 1. Can you reach the target at all?
tailscale ping --c 3 <hostname>

# 2. Is the route correct?
netstat -rn -f inet | grep <target-ip>

# 3. Check Mullvad settings on server (if applicable)
ssh <server> 'mullvad lan get'  # Must say "allow"

# 4. Try LAN IP directly when Tailscale is flaky with Mullvad
ssh -o HostName=<lan-ip> <user>@<server> 'hostname'
```

### Common SSH Failure Patterns

| Symptom | Likely cause | Fix |
|---------|-------------|-----|
| `Permission denied (publickey)` | Wrong username or key | Re-check CANONICAL_FLEET.md for correct user/key |
| `Connection timed out` | Firewall, Mullvad, or wrong IP | Try LAN IP, check Mullvad `lan set allow` on both ends |
| `Connection refused` | SSH daemon not running / port wrong | Check `systemsetup -setremotelogin on` on macOS, verify port |
| Host key changed | Machine was reimaged | `ssh-keygen -R <hostname>` then reconnect |
| `node already exists` on Tailscale | Stale Tailscale state | Wipe `/Library/Tailscale` (macOS) or `/var/lib/tailscale` (Linux) and re-auth |

**Sandbox caveat:** When Mullvad is connected on this machine, the sandbox terminal's TCP to fleet nodes may fail. This is a sandbox routing issue, not a general incompatibility. If SSH works from your real terminal but not from the agent, that's the sandbox.

### Mullvad + Tailscale Connectivity

Mullvad can disrupt SSH in two ways:
1. **On the server:** Mullvad's "Allow local network sharing" must be ON (`mullvad lan get` shows "allow"). Fix: `mullvad lan set allow` on the server.
2. **On this machine (client):** Mullvad's `Allowed IPs: 0.0.0.0/0` can override the Tailscale route. Verify with `netstat -rn -f inet | grep 100.`.

### macOS SSH Setup

- **Remote Login:** `sudo systemsetup -setremotelogin on` on the target Mac
- **authorized_keys:** Append the public key, chmod 700/600
- **Firewall:** `sudo /usr/libexec/ApplicationFirewall/socketfilterfw --add /usr/sbin/sshd && sudo /usr/libexec/ApplicationFirewall/socketfilterfw --unblockapp /usr/sbin/sshd`
- **App Store Tailscale:** No `--ssh` flag. Use website-installed Tailscale for `tailscale up --ssh`.
- **Bitdefender:** Their firewall controls are Windows-only — native macOS firewall is what blocks sshd.

### Fleet Node Quick Reference

| Machine | SSH alias | User | Key | Port |
|---------|-----------|------|-----|------|
| z9t-hub (LAN) | `Z` / `z9t-hub` | `z9t-hub` | `~/.ssh/id_ed25519` | 22 |
| z9t-hub (Tailscale) | `zi` | `z9t-hub` | `~/.ssh/id_ed25519` | 22 |
| Mac Mini | `MM` / `macmini` | `z9t` | `~/.ssh/id_ed25519_z9t` | 22 |
| Max's MBP | `maxs-macbook-pro` | `max` | z9t-hub's key in Mac's authorized_keys | 22 |
| Dad's Mac Mini | `macdaddy` / `macdad` | `timoshaughnessy` | `~/.ssh/minidad_id_ed25519` | 22 |
| Dad's Pi | relay via macdaddy | `tim` on Pi | `pi_sandringham` key on macdaddy | 22 |
| REND | `rend` | `Mike` | `~/.ssh/id_ed25519_z9t` | 2222 |
| REND WSL | `rend_wsl` | `mike` | `~/.ssh/id_ed25519_z9t` | 22 |
| M2 | `m2.local` | `z9t` | `~/.ssh/id_ed25519_z9t` | 22 |

z9t-hub owns its own `~/.ssh/config` at `/home/z9t-hub/.ssh/config` with additional entries.

## Pitfalls

- **Wrong username.** Always check CANONICAL_FLEET.md. z9t-hub uses `z9t-hub` not `max`. This wasted 10+ tool calls in one session.
- **Hermes CLI not in PATH.** Use the venv path:
  `/home/z9t-hub/.hermes/hermes-agent/venv/bin/hermes`
- **OpenRouter costs.** GPT-5.5 via OpenRouter is expensive. Set provider
  to `minimax` for all profiles unless the user explicitly requests otherwise.
- **Separate OpenRouter keys per use case for cost tracking.** The user may
  create multiple labeled API keys on openrouter.ai (e.g., "embedding", "chat")
  specifically so costs can be attributed per use case. When wiring a new
  service that uses OpenRouter, check if there's a use-case-specific key.
  Embedding keys go in the service config (OpenViking ov.conf, etc.), not
  in Hermes .env. Chat keys go in Hermes .env as OPENROUTER_API_KEY. This
  lets the user see exactly which service is driving costs on the OpenRouter
  dashboard without implementing per-request routing.
- **Profile wrappers outside PATH.** After creating a profile with an alias,
  the wrapper goes to `~/.local/bin/` which may not be in PATH. Use the
  full venv path until PATH is configured.
- **SSH key sandboxing.** When running from Hermes, `~/.ssh/` resolves to
  the profile sandbox. Use absolute paths: `/Users/max/.ssh/id_ed25519`.
- **Off-network: `ssh z` fails silently.** `ssh z` uses Tailscale Magic DNS (`z9t-hub`) which can flap — DNS resolves one minute, fails the next. When away from home LAN, prefer `ssh zi` (direct Tailscale IP). If `z` starts failing but `zi` works, Magic DNS is flapping. Fix: update `~/.ssh/config` Host Z entry to use the IP directly: `HostName 100.123.250.84`.
- **Tailscale works fine without Mullvad.** The Tailscale path is only flaky
  when Mullvad VPN is active and overrides routes. Without Mullvad, Tailscale
  SSH is fast and reliable (25-60ms typical). Don't avoid it preemptively.
- **Fleet doc staleness.** CANONICAL_FLEET.md is maintained by Noel (from
  Theo's verified data). If something doesn't match, the doc may be stale —
  report it, don't silently override it.
- **SSH heredocs with JSON/YAML config shells are escape-hell.** Passing a JSON
  or YAML config file via `cat > file << 'EOF' ... EOF` inside an SSH command
  string almost always breaks on special characters, variable interpolation,
  or quote nesting. Instead: write the config to a local temp file (via Python
  `json.dump` / YAML dump / `write_file`), then `scp` it to the remote. This
  is dramatically more reliable than any heredoc approach.
  See `references/remote-config-writing.md`.
- **`hermes profile create` clones the origin profile's config.** The new
  profile inherits model, toolsets, agent settings — often not what you want.
  Always overwrite `config.yaml` and `SOUL.md` after creation. The profile
  create command is a directory scaffold, not a complete setup.
- **Alias path may not be in PATH.** `hermes profile alias <name> --name <letter>`
  creates a wrapper script in `~/.local/bin/`, which is often not in the
  non-interactive SSH session PATH. Either export PATH explicitly, or use the
  venv path directly: `~/.hermes/hermes-agent/venv/bin/hermes -p <name>`.
- **Profile create with --clone --clone-from skips .env.** API keys from the
  source profile are NOT copied. You must either symlink the .env or manually
  append them from the source profile.
- **`hermes mcp add` mangles array args.** `--args '["mcp"]'` saves the args
  as a literal JSON array string, not as individual args. Pass plain values
  without brackets: `--args mcp`. The `hermes mcp add` CLI also prompts
  interactively for tool enablement — pipe `echo "y" | hermes mcp add ...` to
  skip the prompt.
- **HERMES_HOME sandbox hides files from `find`/`ls`.** When running under a
  profile sandbox (HERMES_HOME set), `find ~/Documents` may resolve to
  `~/.hermes/profiles/<name>/home/Documents` instead of the real home directory.
  Always use absolute paths (`/Users/<name>/...`) for file searches when
  HERMES_HOME is overridden. Failing to do this caused two false-negative
  claims in one session: "Mac mini is asleep" (it was off after an update)
  and "DNSdish directory is empty" (it had 36 files — the sandbox path was wrong).
- **OpenViking on z9t-hub.** OpenViking runs in Docker as part of the fleet.
  Config lives at `/home/z9t-hub/.openviking/ov.conf` (bind-mounted). For
  embedding issues: test the API key directly against the provider endpoint to
  distinguish key-wrong from format-incompatible from rate-limited. See
  `references/openviking-operations.md`.
- **qmd local knowledge base.** The fleet has a local search engine (qmd)
  indexing ~11k files across 4 collections. MCP server available. See
  - `references/qmd-knowledge-base.md` — setup, sync pattern, and pitfalls.
  - `references/pi-worker-deployment.md` — lightweight cron-based worker for resource-constrained Raspberry Pis
  - **Kanban reliability config.** Set `failure_limit: 5` and `on_failure_assignee: zsoop` in the kanban config.
- **Kanban DB corruption.** The SQLite kanban DB on z9t-hub (`~/.hermes/kanban.db`)
  is prone to index corruption (`wrong # of entries in index idx_events_run`).
  When this happens, Hermes refuses to open it and creates a backup. Recovery:
  - Auto-backups are created at `~/.hermes/kanban.db.corrupt.*.bak`
  - Restore from the most recent pre-corruption backup
  - If no clean backup exists, initialize a fresh DB with `hermes kanban init`
  - Cards may be lost — check the latest corrupt backup for task data via
    `sqlite3 <backup> ".dump events"` before discarding
  - The DB seems to corrupt during power cycles or when Mullvad kills the
    network mid-write
  - **Prevention:** After restore, switch WAL→DELETE journal mode for crash safety
    (see `references/kanban-db-corruption.md` for the PRAGMA commands)
- **Session DB fragmentation.** Sessions can appear missing when they're actually
  in another profile's state.db. See `references/session-db-management.md`.
- **Services down after z9t-hub reboot.** Several systemd services may be `inactive (dead)` and/or `disabled` after a host reboot — Docker containers restart (auto-start policy) but systemd units may not. Check with `sudo systemctl list-units --state=inactive | grep -E 'skillmd|openviking|gateway'`. Common victims:
  - `skillmd.service` — SkillMD MCP server on port 8765 (Tailscale IP). Start: `sudo systemctl start skillmd && sudo systemctl enable skillmd`
  - All z9t-hub systemd services require `sudo` — `systemctl start` without it returns "Interactive authentication required"
