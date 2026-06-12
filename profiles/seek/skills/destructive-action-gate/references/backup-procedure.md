# Hermes Profile Backup Procedure

The backup pattern that must run BEFORE any destructive operation,
and as a weekly cron (`0 3 * * 6`).

## Quick backup (all profiles)

```bash
BACKUP="$HOME/.hermes/profile-backups/$(date +%Y%m%d-%H%M%S)"
mkdir -p "$BACKUP"

for prof in ~/.hermes/profiles/*/; do
    name=$(basename "$prof")
    dest="$BACKUP/$name"
    mkdir -p "$dest"
    [ -d "$prof/sessions" ] && cp -r "$prof/sessions" "$dest/sessions"
    [ -d "$prof/memories" ] && cp -r "$prof/memories" "$dest/memories"
    [ -d "$prof/skills" ] && cp -r "$prof/skills" "$dest/skills"
    [ -f "$prof/SOUL.md" ] && cp "$prof/SOUL.md" "$dest/"
    [ -f "$prof/config.yaml" ] && cp "$prof/config.yaml" "$dest/"
    [ -f "$prof/.env" ] && cp "$prof/.env" "$dest/"
    [ -f "$prof/identity.db" ] && cp "$prof/identity.db" "$dest/"
    [ -f "$prof/state.db" ] && cp "$prof/state.db" "$dest/"
done

# Central files
[ -d ~/.hermes/sessions ] && cp -r ~/.hermes/sessions "$BACKUP/central-sessions"
[ -d ~/.hermes/memories ] && cp -r ~/.hermes/memories "$BACKUP/central-memories"
[ -d ~/.hermes/skills ] && cp -r ~/.hermes/skills "$BACKUP/central-skills"
[ -d ~/.hermes/scripts ] && cp -r ~/.hermes/scripts "$BACKUP/scripts"
[ -f ~/.hermes/state.db ] && cp ~/.hermes/state.db "$BACKUP/central-state.db"
```

## Verification

- `state.db` is the largest file (550MB+ for active profiles) — if backup completes in under 30 seconds, state.db was likely skipped
- Session JSON files alone are NOT enough — they're request dumps (~180KB each), not full conversations
- `state.db` holds the actual conversation history
- Profile sessions count vs state.db session count should be inspected: JSON files may be 8% of actual data

## Pitfalls

- `/tmp` is NOT a backup destination — it's staging trash. Use `~/.hermes/profile-backups/` or absolute durable path
- Skin files must be copied to per-profile `skins/` directory, not just root `~/.hermes/skins/` — the skin engine resolves from `get_hermes_home()/skins/`
- `hermes profile delete -y` does `shutil.rmtree` — hard delete, no recovery
- The DELETE RULE and FLEET DIRECTIVE existed in memory but were ignored during action — procedural memory alone is insufficient

## History

- 30 May 2026: builder profile deleted, sessions + memories permanently lost. Backup was incomplete (no sessions, no memories, went to /tmp). Weekly cron and destructive-action-gate skill created in response.
