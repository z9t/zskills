#!/bin/bash
# backup-all-profiles.sh — Full backup of all Hermes profiles before destructive operations.
# Usage: ./backup-all-profiles.sh
# Output: ~/.hermes/profile-backups/YYYYMMDD-HHMMSS/

BACKUP_DIR="$HOME/.hermes/profile-backups/$(date +%Y%m%d-%H%M%S)"
mkdir -p "$BACKUP_DIR"

for prof in "$HOME/.hermes/profiles"/*/; do
    name=$(basename "$prof")
    dest="$BACKUP_DIR/$name"
    mkdir -p "$dest"
    
    [ -d "$prof/sessions" ] && cp -r "$prof/sessions" "$dest/sessions" 2>/dev/null
    [ -d "$prof/memories" ] && cp -r "$prof/memories" "$dest/memories" 2>/dev/null
    [ -d "$prof/skills" ] && cp -r "$prof/skills" "$dest/skills" 2>/dev/null
    [ -f "$prof/state.db" ] && cp "$prof/state.db" "$dest/state.db" 2>/dev/null
    [ -f "$prof/SOUL.md" ] && cp "$prof/SOUL.md" "$dest/SOUL.md"
    [ -f "$prof/config.yaml" ] && cp "$prof/config.yaml" "$dest/config.yaml"
    [ -f "$prof/.env" ] && cp "$prof/.env" "$dest/.env"
    [ -f "$prof/identity.db" ] && cp "$prof/identity.db" "$dest/identity.db"
    
    echo "  $name ✓"
done

[ -d "$HOME/.hermes/sessions" ] && cp -r "$HOME/.hermes/sessions" "$BACKUP_DIR/central-sessions" 2>/dev/null
[ -d "$HOME/.hermes/skills" ] && cp -r "$HOME/.hermes/skills" "$BACKUP_DIR/central-skills" 2>/dev/null
[ -d "$HOME/.hermes/memories" ] && cp -r "$HOME/.hermes/memories" "$BACKUP_DIR/central-memories" 2>/dev/null
[ -f "$HOME/.hermes/state.db" ] && cp "$HOME/.hermes/state.db" "$BACKUP_DIR/central-state.db" 2>/dev/null

echo "Backup: $BACKUP_DIR"
du -sh "$BACKUP_DIR"