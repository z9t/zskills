---
name: tailscale-ssh
description: SSH into fleet devices via Tailscale, with diagnosis for macOS GUI/CLI conflicts
category: devops
---

# Tailscale SSH to fleet devices

## Canonical fleet source

Before making claims about fleet names, usernames, active devices, or retired aliases, check the canonical fleet repo when local config is unclear or connectivity fails:

```sh
gh repo clone z9t/fleet /tmp/fleet -- --depth 1
sed -n '1,160p' /tmp/fleet/CANONICAL_FLEET.md
```

Current canonical `Z` / `z9t-hub` details from fleet: Ubuntu 24.04, user `z9t-hub`, Tailscale `100.123.250.84`, LAN `10.0.0.17`, SSH port `22`. LAN port 22 may connect but hang before banner when the hub is unhealthy; treat that as not SSH-ready rather than an auth/key issue. See `references/z9t-hub-reachability.md` for the observed failure pattern and probe commands.

## Target-scoping safety rule

When the user names a fleet host (for example `Z`, `MM`, `REND`, or `z9t-hub`), all process inspection, killing, restarts, config edits, and service actions are scoped to that host only. If that host is unreachable, stop and report the reachability failure. Do **not** substitute the local machine or another reachable host without explicit permission, even if the same process name is present locally.

Before destructive or disruptive remote actions, echo the resolved target in one line (host, user, IP/alias, and command class) and verify the shell prompt/hostname after connection.

## SSH targets

```
ssh Z                                                        # z9t-hub via Tailscale (preferred alias)
ssh z9t-hub-lan                                             # z9t-hub via LAN fallback
ssh -i ~/.ssh/id_ed25519_z9t mike@100.73.145.120         # REND WSL (preferred maintenance path, currently intermittent)
ssh -i ~/.ssh/id_ed25519_z9t z9t@100.94.236.127          # REND1 WSL (preferred maintenance path)
ssh -o StrictHostKeyChecking=no REND@100.79.233.68:2222 Mike  # REND Windows (Mike user; auth fail if key mismatch—add ~/.ssh/id_ed25519_z9t.pub to authorized_keys)
ssh -o StrictHostKeyChecking=no REND2@100.91.111.102     # REND2 Windows host (excluded unless user re-enables)
ssh z9t@100.109.171.109                                   # Michael's MacBook Pro 2 (macOS)
```

### REND SSH details
- Preferred maintenance path: direct WSL SSH to `mike@100.73.145.120` on port `22`
- User: `mike`
- Key auth: `~/.ssh/id_ed25519_z9t`
- Windows and WSL still have separate Tailscale IPs — Windows: `100.79.233.68`, WSL: `100.73.145.120`
- Connectivity from this machine is intermittent, so verify live before planning around it

## Auth key

Auth keys are **one-time use** — each use invalidates the key. Get fresh key from [login.tailscale.com/admin/settings/keys](https://login.tailscale.com/admin/settings/keys).

## macOS GUI vs Homebrew CLI conflict

**Symptom**: `tailscale status` shows "You are logged out" with "context canceled" on control key fetch. `tailscale up` hangs at "waiting for Running state".

**Root cause**: macOS GUI installs a Network Extension (`io.tailscale.ipn.macsys.network-extension` via `systemextensionsctl list`) which intercepts TUN traffic and cancels the Homebrew tailscaled's control plane requests.

**Diagnosis**:
- `systemextensionsctl list` shows the extension as "activated enabled"
- `/var/run/tailscale/` has no socket (tailscaled not logged in)
- `ps aux | grep tailscaled` shows Homebrew daemon running
- `ps aux | grep network-extension` shows the system extension running

**Fix (kill system extension, use CLI)**:
```sh
sudo kill $(ps aux | grep 'io.tailscale.ipn.macsys.network-extension' | grep -v grep | awk '{print $2}')

# Then connect (auth key must be fresh — one-time use)
tailscale up --reset --auth-key=tskey-auth-NEWKEY
```

**SIP limitation**: Cannot `systemextensionsctl uninstall` while SIP is enabled. Must kill the process to disable.

**Known issues**:
- `--tun=userspace-networking` flag does NOT exist in Homebrew tailscale 1.96.2
- `tailscaled --socket /var/run/tailscale/tailscaled.sock status` fails because GUI-based setup uses a different socket path

## Hermes Profile SSH Bridge Pattern

Use this when converting a local Hermes profile into a bridge to a fleet machine (for example a local coordinator profile that should operate in the Knowledge area of `Z` / `z9t-hub`). This is different from merely SSHing once: the profile's terminal backend should execute tools on the remote host while profile identity and non-secret metadata remain local.

Safe workflow:

1. Confirm the remote target first with a direct SSH probe, scoped to the named host:
   ```sh
   ssh -o BatchMode=yes -o ConnectTimeout=5 Z 'hostname && whoami && pwd'
   ```
2. Back up the local profile files before editing: `config.yaml`, `profile.yaml`, and `SOUL.md`.
3. Set the profile's `terminal` config in `config.yaml` using config keys, not `.env` secrets:
   ```yaml
   terminal:
     backend: ssh
     cwd: /home/z9t-hub
     timeout: 180
     lifetime_seconds: 300
     ssh_host: 100.123.250.84
     ssh_user: z9t-hub
     ssh_port: 22
   ```
   Add `ssh_key` only if the profile needs a specific non-default key; otherwise rely on SSH config/agent.
4. Update `profile.yaml` tags to make the bridge role explicit, e.g. `knowledge`, `z9t-hub`, `ssh-bridge`, `dynamic`, `hermes`.
5. Update `SOUL.md` to distinguish local profile identity from remote state. The profile should verify `hostname`, `whoami`, and `pwd` before consequential remote actions and must not substitute local execution if the remote host is unreachable.
6. Do not copy remote `.env`, tokens, credentials, or other secrets into the local profile.
7. When creating a *local bridge* to an already-existing remote profile, prefer cloning the closest local profile shape (for model/tool defaults) but immediately remove any copied local `.env` into a backup folder; bridges must not duplicate local or remote secrets.
8. For remote-profile bridges, set `terminal.cwd` to the remote profile directory (for example `/home/z9t-hub/.hermes/profiles/zqa-eval`) rather than the remote home, so file/terminal tools land in the right identity workspace.
9. If renaming a profile, update stale wrapper aliases too; check `~/.local/bin/<alias>` for old `hermes -p <old-name>` targets.
10. After patching config, run `hermes -p <profile> config migrate` and then `hermes -p <profile> config check`; a bridge that works over SSH but carries stale config can still surprise future sessions.
11. Verify:
   ```sh
   hermes profile show <profile>
   python3 - <<'PY'
   import yaml, pathlib
   cfg=yaml.safe_load(pathlib.Path('~/.hermes/profiles/<profile>/config.yaml').expanduser().read_text())
   print(cfg.get('terminal'))
   PY
   ssh -o BatchMode=yes -o ConnectTimeout=5 Z 'hostname && whoami && pwd'
   ```

## Diagnosing connectivity issues

1. For fleet machines, first confirm canonical target data if there is any ambiguity or the user's hint mentions fleet: `gh repo clone z9t/fleet /tmp/fleet -- --depth 1` and read `CANONICAL_FLEET.md`.
2. Run the fleet status probe when available: `python3 /Users/max/.claude/skills/agent-status/scripts/check_agent_status.py --machines z9t-hub`. This checks A2A and SSH and writes/reads `/Users/max/.config/z9t/fleet-status.json`.
3. Run `tailscale status` — if logged out with "context canceled", CLI is likely conflicting with the GUI system extension.
4. On macOS with GUI, the Network Extension runs separately from Homebrew's tailscaled and intercepts TUN traffic.
5. Workaround: `tailscale up --reset --auth-key=<key>` — system extension handles the connection.
6. If still "context canceled", kill the system extension first: `sudo kill <pid of network-extension>`.
7. If TCP connects but SSH hangs during banner exchange, test with a raw socket/banner read and treat it as a remote sshd/host health problem, not a key problem.

## WSL2 External Access

**Tailscale in WSL2**:
1. Install: wsl.exe -e bash -c \"curl -fsSL https://tailscale.com/install.sh | sh\"
2. Auth: wsl.exe -e bash -c \"tailscale up --ssh\"
3. SSH: ssh <wsl_user>@<wsl_tailscale_ip>

Bypasses netsh portproxy NAT limitation.

5. Check `tailscale ping <IP>` to verify routing works; if ping works but SSH fails, check SSH port/username/auth
6. On the Windows fleet, prefer direct WSL SSH where available rather than old Windows-side ports
7. REND1 is currently the most reliable Windows+WSL worker; REND2 remains excluded until the user re-enables it

## REND (MAV-Rendezvous1) Specifics

**Windows (rend, 100.79.233.68:2222)**:
- User: Mike
- Key: ~/.ssh/id_ed25519_z9t
- Command: ssh -o ConnectTimeout=5 -o StrictHostKeyChecking=no -i ~/.ssh/id_ed25519_z9t -p 2222 Mike@100.79.233.68

**WSL (mavrendezvous1, 100.73.145.120:2223)**:
- User: mike
- Password: oKnu7t
- Command: sshpass -p 'oKnu7t' ssh -o StrictHostKeyChecking=no -p 2223 mike@100.73.145.120

**Troubleshooting**:
- Windows Firewall block port 2222: netsh advfirewall firewall add rule name=\"SSH2222\" dir=in action=allow protocol=tcp localport=2222
- Tailscale SSH intercept on port 22: use 2222/2223 explicitly.

