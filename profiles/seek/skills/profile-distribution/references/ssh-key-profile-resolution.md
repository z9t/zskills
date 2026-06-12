# SSH Key Resolution in Hermes Profiles

## Problem

Hermes profiles resolve `~/.ssh/` to `<profile>/home/.ssh/`, NOT the host's
`~/.ssh/`. When a profile (like a recon/maintenance agent) needs to use the
host's SSH keys to reach remote systems, `ssh -i ~/.ssh/some_key` will fail
because that path doesn't exist inside the profile's home dir.

This bit us deploying Scout — the profile's SOUL.md referenced
`~/.ssh/minidad_id_ed25519` but the profile's `home/.ssh/` was empty.

## Detection

Before deploying a profile that uses SSH, verify the key path resolves:

```bash
# Check what the profile sees
ls -la ~/.hermes/profiles/<name>/home/.ssh/
```

If it's empty but the profile references keys, you need symlinks.

## Fix

```bash
# Create the profile's .ssh dir and symlink host keys
mkdir -p ~/.hermes/profiles/<name>/home/.ssh
ln -sf ~/.ssh/target_key ~/.hermes/profiles/<name>/home/.ssh/target_key
ln -sf ~/.ssh/target_key.pub ~/.hermes/profiles/<name>/home/.ssh/target_key.pub

# Also symlink the SSH config if the profile needs host aliases
ln -sf ~/.ssh/config ~/.hermes/profiles/<name>/home/.ssh/config
```

The symlink approach means the profile always uses the current host key —
no stale copies. Key rotation on the host automatically propagates.

## Verification

From within the profile context:

```bash
ssh -i ~/.ssh/target_key user@host 'hostname'
```

Should work identically to the host-level `ssh target_alias`.
