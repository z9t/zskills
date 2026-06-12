# Hub Deployment Pattern

For agents that manage remote systems without running on the target machines.

## When to Use

- Recon/maintenance agent that SSHes into remote systems
- Fleet overseer monitoring multiple devices
- Any agent where targets never run Hermes themselves

## Architecture

```
Your machine (z9t-hub)
  └── Recon agent (scout profile)
        ├── SSH → Dad's Pi (Portainer, HA, Pi-hole, etc.)
        ├── SSH → Mac Mini (lounge)
        └── API → Tesla Powerwall (local API)
```

The agent lives on the hub. Targets just need SSH access + Tailscale.
No Hermes install on target machines. No end-user onboarding.

## Distribution Shape

Hub distributions are operational tools, not products:

```yaml
# distribution.yaml — stripped down
name: scout
version: 0.1.0
description: Recon and maintenance agent. SSHes into remote systems.
env_vars:
  - DEEPSEEK_API_KEY
```

README is for the operator (you), not a recipient:
- Which systems it manages
- SSH key setup (symlink into profile home)
- How to test connectivity
- Cron jobs to activate after first connect

## Pre-Deploy Checklist

Do ALL of this before connectivity is available:

1. **SSH keys:** Symlinked into profile home (`~/.hermes/profiles/<name>/home/.ssh/`)
2. **SSH config:** Host entries with hostname, user, key path, timeouts
3. **Key validation:** `ssh-keygen -l -f ~/.ssh/target_key`
4. **Tailscale check:** If the target is behind NAT, run `tailscale status` and confirm the target device appears in the tailnet. If it's absent, SSH will time out regardless of config — the recipient needs to install Tailscale and join. This is faster to diagnose than waiting for an SSH timeout.
5. **Distribution files:** distribution.yaml, .env.EXAMPLE, .gitignore, README.md
6. **Skills:** Only what the agent needs — strip creative/gaming/ML
7. **Git committed, remote set, ready to push**

## Activation (When Connectivity is Available)

One-shot, no debugging during the window:

```bash
# 1. Test SSH
ssh target-alias 'hostname && uptime'

# 2. Push distribution
cd ~/Code/scout-dist && git push -u origin main

# 3. First recon run
hermes -p scout chat -q "Full recon of target system"

# 4. Wire cron after confirming agent works
hermes -p scout cron create "every 6h" --prompt "Health sweep on all configured systems"
```

## Anti-Patterns

- **Cron before connectivity.** Don't schedule recurring jobs until SSH is confirmed working. Error spam wastes tokens and makes logs unreadable.
- **End-user README for a hub agent.** No install guide, no onboarding, no personality tips. This is infrastructure, not a product.
- **All skills bundled.** A recon agent doesn't need article illustrators or Minecraft servers. Copy only mission-relevant skills into the dist.
- **Nested git repos.** The live profile at `~/.hermes/profiles/<name>/` may be inside a home-dir git repo. Build the distribution in a clean directory (`~/Code/<name>-dist/`).
