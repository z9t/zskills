# Remote Profile Deployment via SSH

Pattern for creating and configuring Hermes profiles on a remote machine
(z9t-hub, Raspberry Pi, etc.) when the remote Hermes CLI isn't in PATH.

## Prerequisites

- SSH access to the target machine
- Hermes installed on the target (even if not in PATH)
- API keys available on the target (copy from existing profile)
- Fleet doc with correct SSH username (never assume the local username)

## Find the Hermes Binary

```bash
ssh <host> 'find ~/.hermes -name hermes -type f 2>/dev/null | head -5'
# Typical: ~/.hermes/hermes-agent/venv/bin/hermes
```

## Full Profile Creation Sequence

```bash
ssh <host> "
HERMES=~/.hermes/hermes-agent/venv/bin/hermes

# 1. Create
\$HERMES profile create <profile_name>

# 2. Model — use cheap provider, avoid OpenRouter
\$HERMES -p <profile_name> config set model.default MiniMax-M2.7
\$HERMES -p <profile_name> config set model.provider minimax
\$HERMES -p <profile_name> config set model.base_url https://api.minimax.io/anthropic

# 3. Alias for quick terminal access
\$HERMES -p <profile_name> profile alias <profile_name> --name <alias>

# 4. Copy API keys from an existing working profile
source ~/.hermes/profiles/<existing>/.env
echo \"MINIMAX_API_KEY=\$MINIMAX_API_KEY\" >> ~/.hermes/profiles/<profile_name>/.env

# 5. Write SOUL.md
cat > ~/.hermes/profiles/<profile_name>/SOUL.md << 'EOF'
...personality and role description...
EOF

# 6. Verify
\$HERMES -p <profile_name> config | grep -A3 Model
"
```

## Cron Jobs

```bash
ssh <host> "
HERMES=~/.hermes/hermes-agent/venv/bin/hermes

\$HERMES -p <profile_name> cron create '<schedule>' '<prompt>' --name '<name>'
"
```

## Kanban Task Seeding

```bash
ssh <host> "
HERMES=~/.hermes/hermes-agent/venv/bin/hermes
\$HERMES kanban init
\$HERMES kanban create '<title>' --assignee <profile> --body '<description>'
"
```

## SSH Key Discovery

Always check the fleet canonical doc before troubleshooting SSH. The CANONICAL_FLEET.md contains correct usernames, keys, IPs, and ports. Never assume the local username matches the remote.

## Pitfalls

- **PATH:** `hermes` often not in PATH. Use venv binary path.
- **Wrong username:** Check fleet doc. Case: z9t-hub user is `z9t-hub`, not `max`.
- **OpenRouter cost:** Set `model.provider` to minimax, not openrouter.
- **API keys:** Copy from existing profile `.env`, never hardcode.
