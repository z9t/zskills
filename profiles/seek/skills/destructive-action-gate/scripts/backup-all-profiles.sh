#!/bin/bash
# Full Hermes profile backup — sessions, memories, skills, state.db, config, SOUL, .env, identity.db
# Run weekly via cron or manually before any restructuring

BACKUP_DIR="/Users/max/.hermes/profile-backups/$(date +%Y%m%d-%H%M%S)"
mkdir -p "$BACKUP_DIR"

for prof in /Users/max/.hermes/profiles/*/; do
    name=$(basename "$prof")
    dest="$BACKUP_DIR/$name"
    mkdir -p "$dest"
    
    [ -d "$prof/sessions" ] && cp -r "$prof/sessions" "$dest/sessions" 2>/dev/null
    [ -d "$prof/memories" ] && cp -r "$prof/memories" "$dest/memories" 2>/dev/null
    [ -d "$prof/skills" ] && cp -r "$prof/skills" "$dest/skills" 2>/dev/null
    [ -f "$prof/state.db" ] && cp "$prof/state.db" "$dest/state.db" 2>/dev/null
    [ -f "$prof/SOUL.md" ] && cp "$prof/SOUL.md" "$dest/SOUL.md" 2>/dev/null
    [ -f "$prof/config.yaml" ] && cp "$prof/config.yaml" "$dest/config.yaml" 2>/dev/null
    [ -f "$prof/.env" ] && cp "$prof/.env" "$dest/.env" 2>/dev/null
    [ -f "$prof/identity.db" ] && cp "$prof/identity.db" "$dest/identity.db" 2>/dev/null
    
    echo "$name"
done

cp -r /Users/max/.hermes/sessions "$BACKUP_DIR/central-sessions" 2>/dev/null
cp -r /Users/max/.hermes/skills "$BACKUP_DIR/central-skills" 2>/dev/null
cp -r /Users/max/.hermes/memories "$BACKUP_DIR/central-memories" 2>/dev/null
cp -r /Users/max/.hermes/scripts "$BACKUP_DIR/scripts" 2>/dev/null
cp /Users/max/.hermes/state.db "$BACKUP_DIR/central-state.db" 2>/dev/null

echo "Backup: $BACKUP_DIR ($(du -sh "$BACKUP_DIR" | cut -f1))"

# Sync to z9t-hub
rsync -avz "$BACKUP_DIR/" z9t-hub:~/hermes-profile-backups/$(basename "$BACKUP_DIR")/ 2>&1 | tail -3
