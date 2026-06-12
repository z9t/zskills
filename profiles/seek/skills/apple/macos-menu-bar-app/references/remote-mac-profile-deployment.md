# Remote macOS Profile & Tool Deployment

Pattern for deploying Hermes profiles, dev tools, and project files to a remote
Mac via SSH. Distilled from the macdaddy (Dr Tim's Mac mini) setup, June 2026.

## Prerequisites

1. SSH key authorized on remote (`~/.ssh/authorized_keys`)
2. Remote host entry in local `~/.ssh/config`:
   ```
   Host minidad
       HostName 192.168.4.45
       User timoshaughnessy
       IdentityFile ~/.ssh/minidad_id_ed25519
       ConnectTimeout 10
       ServerAliveInterval 30
       StrictHostKeyChecking accept-new
   ```
3. **Check SSH config FIRST before claiming connectivity is broken.**
   Use `cat ~/.ssh/config | grep` to find the right host alias, key, and username.
   Different hosts use different keys — don't assume `id_ed25519` works everywhere.

## TCC Protection on Remote Macs

macOS TCC (Transparency, Consent, and Control) blocks SSH sessions from
accessing `~/Documents/`, `~/Desktop/`, `~/Downloads/` without Full Disk Access.

**Workaround:** Use `~/code/` instead of `~/Documents/Code/` for project files
deployed via SSH. The home directory root is accessible over SSH.

```bash
ssh remote-host "mkdir -p ~/code/"
scp -r /local/path remote-host:/Users/username/code/
```

## Profile Deployment

### What to copy (essentials only)

| Include | Exclude |
|---|---|
| `SOUL.md` | `state.db*` (500MB+) |
| `skills/` | `logs/` |
| `memories/` | `pastes/` |
| `config.yaml` | `lsp/` (node_modules) |
| `.env` | `.hermes_history` |
| `auth.json` | `processes.json` |
| | `interrupt_debug.log` |

### Method: tar + scp (preferred over rsync)

Rsync can have hostname resolution issues when the SSH config alias doesn't
match a real DNS name. scp with explicit IP or SSH config host works reliably.

```bash
# 1. Create focused tarball (skip huge state.db)
cd ~/.hermes/profiles
tar czf /tmp/profile-essentials.tar.gz \
  profilename/SOUL.md \
  profilename/skills/ \
  profilename/memories/ \
  profilename/config.yaml \
  profilename/.env \
  profilename/auth.json

# 2. Transfer
scp /tmp/profile-essentials.tar.gz remote-host:/tmp/

# 3. Extract on remote
ssh remote-host "
  mkdir -p ~/.hermes/profiles/
  cd ~/.hermes/profiles/
  tar xzf /tmp/profile-essentials.tar.gz
"
```

## Tool Installation Without sudo

### JDK (for Ghidra, Java tools)
Don't use sudo to install to `/Library/Java/`. Extract to user home:
```bash
curl -sL 'https://api.adoptium.net/v3/binary/latest/21/ga/mac/aarch64/jdk/hotspot/normal/eclipse' -o /tmp/jdk.tar.gz
mkdir -p ~/jdks
tar xzf /tmp/jdk.tar.gz -C ~/jdks/
```

### Ghidra
Download the zip from GitHub releases, extract to `~/tools/`, configure
`JAVA_HOME` in `support/launch.properties`, create a `~/bin/ghidra` launcher:
```bash
cd /tmp
curl -sL 'https://github.com/NationalSecurityAgency/ghidra/releases/download/Ghidra_12.1_build/ghidra_12.1_PUBLIC_20260513.zip' -o ghidra.zip
mkdir -p ~/tools
unzip -q ghidra.zip -d ~/tools/
echo "JAVA_HOME_OVERRIDE=\$HOME/jdks/jdk-21*/Contents/Home" >> ~/tools/ghidra_*/support/launch.properties
```

### Hermes
Standard install script works over SSH — no special handling needed:
```bash
ssh remote-host "curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash"
```
Note: `hermes` won't be in PATH until `source ~/.zshrc` or new shell.

## Pitfalls

1. **Wrong SSH key.** Different remote Macs use different keys. Check `~/.ssh/config`
   before assuming — the error "Connection closed" with no key offered means the
   key isn't authorized, not that SSH is broken.
2. **TCC blocks `~/Documents/` over SSH.** Use `~/code/` for deployed projects.
3. **`~` expansion in scp.** `scp file host:~/path` expands `~` locally, not remotely.
   Use explicit paths: `scp file host:/Users/name/path`.
4. **Rsync hostname resolution.** `rsync -e "ssh -i key" user@alias:path` bypasses
   SSH config. Use scp or add the IP directly.
5. **sudo without a TTY.** SSH sessions don't have a TTY by default. `sudo` fails
   with "a terminal is required." Install to user home instead.
6. **`~/bin` may not exist.** Create it: `mkdir -p ~/bin`.
