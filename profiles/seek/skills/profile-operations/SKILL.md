---
name: profile-operations
description: Export, import, deploy, backup, and clone Hermes profiles between machines. Use when moving profiles between macOS machines, backing up before destructive operations, or deploying profiles to Dr Tim's Mac mini (macdaddy).
triggers: profile export, profile import, profile deploy, profile backup, scp profiles, clone profile
---

# Profile Operations — Export, Import, Deploy, Backup

## Golden Rule
NEVER delete a profile. Never `hermes profile delete`. Never `rm -rf` a profile directory. If a profile name conflicts, rename or use a different target name. Deletion is not an option.

## Export a Profile
```bash
hermes profile export <name> -o <name>.tar.gz
```
This creates a self-contained archive with sessions, memories, skills, config, .env, SOUL.md, and state.db.

## Deploy to macdaddy (Dr Tim's Mac mini)
```bash
# 1. Export locally
hermes profile export clim -o clim.tar.gz

# 2. SCP to macdaddy
scp -i ~/.ssh/minidad_id_ed25519 clim.tar.gz timoshaughnessy@192.168.4.45:/tmp/

# 3. Import on macdaddy (hermes binary at venv path)
ssh macdaddy "~/.hermes/hermes-agent/venv/bin/hermes profile import /tmp/clim.tar.gz"
```

## Backup All Profiles on macdaddy
```bash
ssh macdaddy "
BACKUP=~/.hermes/profile-backups/\$(date +%Y%m%d-%H%M%S)
mkdir -p \$BACKUP
for prof in ~/.hermes/profiles/*/; do
    name=\$(basename \$prof)
    mkdir -p \$BACKUP/\$name
    [ -d \$prof/sessions ] && cp -r \$prof/sessions \$BACKUP/\$name/sessions
    [ -d \$prof/memories ] && cp -r \$prof/memories \$BACKUP/\$name/memories
    [ -d \$prof/skills ] && cp -r \$prof/skills \$BACKUP/\$name/skills
    [ -f \$prof/SOUL.md ] && cp \$prof/SOUL.md \$BACKUP/\$name/
    [ -f \$prof/config.yaml ] && cp \$prof/config.yaml \$BACKUP/\$name/
    [ -f \$prof/.env ] && cp \$prof/.env \$BACKUP/\$name/
    [ -f \$prof/state.db ] && cp \$prof/state.db \$BACKUP/\$name/
done
"
```

## Pull Profiles Back to Your Machine
```bash
scp -r -i ~/.ssh/minidad_id_ed25519 timoshaughnessy@192.168.4.45:~/.hermes/profile-backups/LATEST ~/backups/macdaddy/
```

## Skins — Must Copy to Profile-Specific Directory
The skin engine loads from `$HERMES_HOME/skins/`, not the root `~/.hermes/skins/`. When deploying skins for a profile:
```bash
# Copy skin to both locations
cp skin.yaml ~/.hermes/skins/
cp skin.yaml ~/.hermes/profiles/<profile>/skins/
```

## Deploying to Another Machine

### Prerequisites
- SSH access to destination
- `hermes` binary available on both machines
- Profile exports (`.tar.gz`) ready on source

### Steps

1. **Backup destination first:**
```bash
ssh user@destination "
BACKUP=\$HOME/.hermes/profile-backups/\$(date +%Y%m%d-%H%M%S)
mkdir -p \$BACKUP
for prof in ~/.hermes/profiles/*/; do
    name=\$(basename \$prof)
    mkdir -p \$BACKUP/\$name
    cp -r \$prof/sessions \$BACKUP/\$name/sessions 2>/dev/null
    cp -r \$prof/memories \$BACKUP/\$name/memories 2>/dev/null
    cp -r \$prof/skills \$BACKUP/\$name/skills 2>/dev/null
    cp \$prof/SOUL.md \$BACKUP/\$name/ 2>/dev/null
    cp \$prof/config.yaml \$BACKUP/\$name/ 2>/dev/null
    cp \$prof/.env \$BACKUP/\$name/ 2>/dev/null
    cp \$prof/state.db \$BACKUP/\$name/ 2>/dev/null
done
"
```

2. **Export from source:** `hermes profile export <name> -o /tmp/<name>-destination.tar.gz`

3. **Transfer:** `scp /tmp/<name>-destination.tar.gz user@destination:/tmp/`

4. **Import on destination:** `ssh user@destination "hermes profile import /tmp/<name>-destination.tar.gz"`

5. **Copy skins** to the profile's skins directory (NOT root skins):
```bash
scp ~/.hermes/skins/<skin>.yaml user@destination:~/.hermes/profiles/<profile>/skins/
```

### Macdaddy-Specific
- SSH: `ssh -i ~/.ssh/minidad_id_ed25519 timoshaughnessy@192.168.4.45`
- Hermes path: `~/.hermes/hermes-agent/venv/bin/hermes`
- Profiles deployed: clim, eva, cass
- Existing: minimax27 (primary), scout, deepseek, gpt55, grok
- Backup: `~/Documents/Code/claude-capture/dad-raw/macdaddy-profiles-20260531/`

## Full Local Backup + Remote Rsync

For a complete snapshot of ALL profiles plus central data, backed up both locally and to z9t-hub:

```bash
PROFILES_DIR="$HOME/.hermes/profiles"
CENTRAL_DIR="$HOME/.hermes"
TIMESTAMP=$(date '+%Y%m%d-%H%M%S')
BACKUP_DIR="$HOME/.hermes/profile-backups/$TIMESTAMP"

mkdir -p "$BACKUP_DIR/central" "$BACKUP_DIR/profiles"

# 1. Central data (state.db, sessions, skills, scripts, memories)
cp -a "$CENTRAL_DIR/state.db" "$BACKUP_DIR/central/"
cp -a "$CENTRAL_DIR/memories/" "$BACKUP_DIR/central/"
cp -a "$CENTRAL_DIR/scripts/" "$BACKUP_DIR/central/"
cp -a "$CENTRAL_DIR/sessions/" "$BACKUP_DIR/central/"
cp -a "$CENTRAL_DIR/skills/" "$BACKUP_DIR/central/"

# 2. Each profile: SOUL.md, config.yaml, .env, identity.db, state.db, sessions, memories, skills
for p in "$PROFILES_DIR"/*/; do
  name=$(basename "$p")
  profile_dir="$BACKUP_DIR/profiles/$name"
  mkdir -p "$profile_dir"
  for f in "SOUL.md" "config.yaml" ".env" "identity.db" "state.db"; do
    [ -e "$p/$f" ] && cp -a "$p/$f" "$profile_dir/"
  done
  for d in "sessions" "memories" "skills"; do
    [ -d "$p/$d" ] && cp -a "$p/$d" "$profile_dir/"
  done
done

# 3. Rsync entire backup to z9t-hub
rsync -avh "$BACKUP_DIR/" "z9t-hub:~/hermes-profile-backups/$TIMESTAMP/"

echo "Backup complete: $BACKUP_DIR ($(du -sh "$BACKUP_DIR" | cut -f1))"
```

This pattern backs up all 32+ profiles regardless of profile type (full Hermes vs. lite profiles with identity.db). Profiles fall into two categories:
- **Full profiles** (e.g. seek, soop, designer): have state.db, SOUL.md, config.yaml, .env, sessions, memories, skills
- **Lite profiles** (e.g. cass, clim, eva): have identity.db instead of state.db, plus SOUL.md, config.yaml, sessions, memories, skills

### Rsync to z9t-hub

The destination path on the remote: `~/hermes-profile-backups/<YYYYMMDD-HHMMSS>/`. The remote retains all historical backups — rsync creates a new directory each run.

Prerequisites:
- SSH key-based auth to `z9t-hub` configured
- `mkdir -p ~/hermes-profile-backups/` on z9t-hub (done once)
- Sufficient disk space: a full snapshot is ~7 GB

## Pitfalls
- **Never delete a profile.** Never `hermes profile delete`. Never `rm -rf` a profile directory.
- `hermes` binary not in PATH on macdaddy — use full venv path
- SCP with raw IP may trigger security blocks — use ssh alias
- Profile import requires the profile NOT to already exist — check first
- Skins go to profile's `HERMES_HOME/skins/`, not root `~/.hermes/skins/`
- SCP transfers over dad's network are slow (66-186ms latency) — use background mode
- Export can fail on socket files (cua-driver.sock) — the archive still works
- `hermes profile import` refuses to overwrite existing profiles
- `--clone --clone-from` skips .env — API keys must be copied separately
- Full local backup skips socket files and temp caches — runs `cp -a` on the specific assets rather than the raw profile directory
- Some small/lite profiles lack state.db or .env — check for the file before copying (`[ -e "$f" ] && cp`)
- rsync transfer of 7 GB can take several minutes at typical WiFi speeds — set terminal timeout >= 600s
- Session files (JSON) and skill directories account for most of the transfer count (37,000+ files); actual data is dominated by state.db files (393 MB central, variable per profile)
