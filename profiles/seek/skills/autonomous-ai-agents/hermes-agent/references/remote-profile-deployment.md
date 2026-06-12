# Deploying Hermes Profiles to Remote Servers

How to copy a profile and its dependencies to a remote machine (Linux server,
Raspberry Pi, etc.) without using `hermes profile export/import` for one-off
deployments.

## Steps

### 1. Install Hermes on target
```bash
ssh remote-host "curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash"
```

### 2. Copy the profile
```bash
scp -r ~/.hermes/profiles/<name> remote-host:~/.hermes/profiles/
```

### 3. Copy SSH keys and config (if the agent needs SSH access)
```bash
scp ~/.ssh/<key> remote-host:~/.ssh/
scp ~/.ssh/config remote-host:~/.ssh/config
ssh remote-host "chmod 600 ~/.ssh/<key> ~/.ssh/config"
```

### 4. Copy API keys (.env)
```bash
scp ~/.hermes/.env remote-host:~/.hermes/.env
# Or profile-specific:
scp ~/.hermes/profiles/<name>/.env remote-host:~/.hermes/profiles/<name>/.env
```

### 5. Verify
```bash
ssh remote-host '~/.local/bin/hermes profile list | grep <name>'
ssh remote-host '~/.local/bin/hermes -p <name> chat -q "echo hello from remote"'
```

## Pitfalls

- **Profile sandboxing.** When the profile's `terminal.backend: local` and the
  agent runs `~/.ssh/`, the path resolves to the profile's sandboxed home, not
  the real home. Use absolute paths (`/home/user/.ssh/`) or copy keys to both.
- **API keys per profile.** If the target profile doesn't have its own `.env`,
  it inherits from the main `~/.hermes/.env`. Always verify with
  `hermes -p <name> config env-path`.
- **Linux vs macOS differences.** Paths like `~/Library/Caches/` don't exist on
  Linux. Adjust Stanza model paths and other platform-specific config.
- **SSH key permissions.** Must be 600. Always `chmod 600` after SCP.
- **Credential pools.** `hermes model` with OAuth-based providers (OpenAI Codex)
  stores tokens in `~/.hermes/auth.json`. Copy that too if using OAuth.

## For Production Deployments

Use `hermes profile create <newname> --clone --clone-from <source>` on the
target machine instead of manual SCP. This properly handles:
- Credential inheritance from the source profile
- OAuth token migration
- Path remapping for the local OS

Then copy only the SOUL.md, skills, and cron configs to customise.

## Remote Control Pattern

Once deployed, a remote profile can be controlled via:
1. **SSH + one-shot:** `ssh remote-host 'hermes -p <name> chat -q "task"'`
2. **Gateway:** Start the gateway on the remote, message via Telegram/Discord
3. **Kanban:** The gateway-embedded dispatcher picks up tasks assigned to that
   profile. Create tasks from your local machine via the shared Kanban DB or
   via `ssh remote-host 'hermes kanban create "..." --assignee <name>'`
