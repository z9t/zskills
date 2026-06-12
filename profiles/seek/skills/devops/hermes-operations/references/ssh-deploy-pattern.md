# SSH Remote Deployment Pattern

How to deploy a Hermes profile to a remote machine. Built during Scout
deployment to z9t-hub (Linux server).

## Prerequisites Check

```bash
# Check Hermes installed
ssh <host> 'which hermes && hermes --version'

# Check existing profiles (find source for cloning)
ssh <host> 'hermes profile list'

# Check available API keys
ssh <host> 'grep API_KEY ~/.hermes/.env | sed "s/=.*/=***/"'
```

## Credential Inheritance (Critical)

File copies (scp) do NOT set up OAuth credentials. Always clone from
a profile that already has auth working:

```bash
# Clone from source profile (inherits auth)
ssh <host> 'hermes profile create <target> --clone --clone-from <source>'
```

The source profile must have been configured via `hermes model` with
existing credentials. This copies the OAuth tokens, API keys, and
provider config that file copies miss.

## File Deployment

After cloning, deploy custom files:

```bash
# Config
scp config.yaml <host>:~/.hermes/profiles/<name>/config.yaml

# Personality
scp SOUL.md <host>:~/.hermes/profiles/<name>/SOUL.md

# API keys (if different from source)
scp ~/.hermes/.env <host>:~/.hermes/.env
# OR append specific keys:
grep DEEPSEEK_API_KEY ~/.hermes/.env | ssh <host> 'cat >> ~/.hermes/profiles/<name>/.env'
```

## SSH Key Setup

```bash
# Copy key
scp ~/.ssh/<key> <host>:~/.ssh/
ssh <host> 'chmod 600 ~/.ssh/<key>'

# Copy config
scp ~/.ssh/config <host>:~/.ssh/config
ssh <host> 'chmod 600 ~/.ssh/config'
```

## Start Gateway (Autonomous Mode)

```bash
ssh <host> 'hermes -p <name> gateway start'
```

This enables the profile to receive messages via Telegram/Discord/etc.
and spawn agent sessions autonomously.

## Common Failures

| Symptom | Cause | Fix |
|---|---|---|
| Auth 401 after scp | Credentials not inherited | Use `--clone --clone-from`, not scp |
| Model 404 | Wrong model name on that provider | Check `hermes model` on remote |
| SSH timeout | Different network | Install Tailscale on both ends |
| Gateway won't start | Port conflict or missing deps | Check `~/.hermes/logs/gateway.log` |
| Profile doesn't show | Wrong path or permissions | `ls ~/.hermes/profiles/` to verify |

## z9t-hub Specifics

- Hermes binary: `~/.local/bin/hermes`
- Source profile (auth): `supe` (GPT-5.5, full gateway, MCP servers)
- Target: `zscout` (cloned from supe, GPT-5.5 with auth inherited)
- SSH key: `~/.ssh/minidad_id_ed25519` (for Dad's Pi, not z9t-hub itself)
- Host alias: `z9t-hub` (in ~/.ssh/config, Tailscale IP)

## Cleanup

```bash
# Delete a broken profile
ssh <host> 'echo "<name>" | hermes profile delete <name>'
```
