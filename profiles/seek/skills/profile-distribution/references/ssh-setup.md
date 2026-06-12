# SSH Setup for Remote-Access Profiles

When a profile distribution needs to SSH into remote systems, the agent's
SSH keys must be reachable from within the profile's home directory.

## Why This Matters

A Hermes profile's `~/.ssh/` resolves to:
```
~/.hermes/profiles/<profile-name>/home/.ssh/
```

NOT the host user's `~/.ssh/`. If the SOUL.md says "SSH key at ~/.ssh/target_key"
that path will fail at runtime because it resolves to the profile's home, which
is empty by default.

## Setup (On the Host Machine)

```bash
# Create the profile's .ssh directory
mkdir -p ~/.hermes/profiles/<profile-name>/home/.ssh

# Symlink the key pair
ln -sf ~/.ssh/target_key     ~/.hermes/profiles/<profile-name>/home/.ssh/target_key
ln -sf ~/.ssh/target_key.pub ~/.hermes/profiles/<profile-name>/home/.ssh/target_key.pub

# Symlink the SSH config (if it has Host entries the agent needs)
ln -sf ~/.ssh/config ~/.hermes/profiles/<profile-name>/home/.ssh/config

# Verify
ls -la ~/.hermes/profiles/<profile-name>/home/.ssh/
```

## SSH Config Pattern

Keep Host entries minimal — the agent just needs hostname, user, key path:

```
Host target-alias
    HostName 192.168.x.x
    User remote-username
    IdentityFile ~/.ssh/target_key
    ConnectTimeout 10
    ServerAliveInterval 30
    StrictHostKeyChecking accept-new
```

## README Documentation

The distribution README should include these setup steps so the installer
knows to symlink their own keys:

```markdown
## SSH Setup (for remote access)

This agent SSHes into remote systems. Symlink your keys:

```bash
mkdir -p ~/.hermes/profiles/scout/home/.ssh
ln -sf ~/.ssh/your-key ~/.hermes/profiles/scout/home/.ssh/
```

Add your remote hosts to `~/.hermes/profiles/scout/home/.ssh/config`.
```

## Pre-Flight Test

Before deploying cron jobs or automation, test the connection from within
the profile's context:

```bash
ssh -F ~/.hermes/profiles/<name>/home/.ssh/config target-alias 'hostname && uptime'
```

If this fails, the agent won't be able to connect either. Fix connectivity first.
