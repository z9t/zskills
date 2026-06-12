---
name: profile-creation
description: Create, clone, configure, and theme Hermes profiles with skins, iTerm2 setup, character theming, and SOUL.md. The umbrella skill for all profile bootstrapping and visual identity work.
trigger: profile creation, cloning, skin setup, iTerm2 profile generation
---

# Profile Creation & Configuration

## Creating a New Profile
```bash
hermes profile create <name> --clone-from <source> --clone-all
```
This copies config, skills, sessions, memories — full state. Use `hermes profile alias` to add a shortcut.

## NEVER Delete to Fix Naming
If you need a different name, clone first, then verify the clone has all data, then ask the user. Never `hermes profile delete -y` — this is banned.

## Skin Setup
Each profile's skin engine reads from `HERMES_HOME/skins/`, NOT the root `~/.hermes/skins/`. After creating a profile:

```bash
mkdir -p ~/.hermes/profiles/<name>/skins
cp ~/.hermes/skins/<skin>.yaml ~/.hermes/profiles/<name>/skins/
```

Then set in config.yaml:
```yaml
display:
  skin: <skin-name>
```

Skins must have at minimum: `name`, `description`, `colors` section with hex values. All other fields (spinner, branding, banner) are optional and inherit from default.

## iTerm2 Dynamic Profiles
JSON files in `~/Library/Application Support/iTerm2/DynamicProfiles/`. Each profile entry needs:
- `Name`: display name
- `Guid`: unique identifier (e.g. `hermes-<name>`)
- `Command`: the wrapper alias (e.g. `clim`, `eva`)
- `Tab Color`: sRGB components
- `Tags`: `["hermes"]`

**Never** use `Initial Text` with `/skin` — slash commands can't execute before the REPL starts. Colors are set via `display.skin` in config.yaml, not injected commands.

## Backup
Before any profile restructuring, run the full backup:
```bash
# All profiles: sessions, memories, skills, state.db, SOUL, config, .env
# Goes to ~/.hermes/profile-backups/TIMESTAMP/
```
Weekly cron runs Saturdays 3am (job `4c7e0de4002e`). Verify latest backup exists before any profile operation.

## Pitfalls
- Skins placed in root `~/.hermes/skins/` won't show up for profiles with their own `HERMES_HOME`
- `Initial Text: /skin` in iTerm2 profiles is broken — the REPL isn't ready
- `hermes profile delete -y` is banned — never use it
- Partial backups that exclude `sessions/` and `state.db` are not backups
- `/tmp` is not a backup destination — use `~/.hermes/profile-backups/`

---

# Profile Theming System

Automated theming pipeline: iTerm tab colour → Hermes skin → SOUL.md persona. Turns each profile into a character with matching visual identity.

## Design Rules

### Colour Depth System
Related profiles share a hue family with depth variations: senior/darker, junior/lighter.

### Character Assignment
- Each profile gets a movie/book/comic character with home country
- Catchphrase becomes welcome message, personality informs spinner verbs

## Scripts

### vibe-theme.py — auto character from vibe or random
```bash
# Match vibe to character in the 212-entry database
python3 scripts/vibe-theme.py proofreader --main "#E85D04" --accent "#4DCCBD" --vibe "shy librarian who hates bad spelling"

# Schitzo mode — random character from 212 across 12 categories, 57 countries
python3 scripts/vibe-theme.py chaos --main "#FF00FF" --accent "#00FF00" --schitzo
```

### theme-profile.py — manual assignment
```bash
python3 scripts/theme-profile.py <profile> <hex> "<character>" "<catchphrase>" "<country>"
```

### regenerate-all.py — bulk rebuild from master map
```bash
python3 scripts/regenerate-all.py
```

### backup-all-profiles.sh — full backup before any destructive operation
```bash
bash scripts/backup-all-profiles.sh
```

### ascii-script.py — multi-script ASCII art with ISF real-time mode
```bash
# CLI mode — static art
python3 scripts/ascii-script.py --cli --width 60 --height 12 --main "#FF4444" --accent "#44AAFF"

# Web mode — interactive WebGL real-time + ISF shader
python3 scripts/ascii-script.py --web
```

## Character Database
`references/character-database.json` — 212 eccentric characters from 12 categories:
manga/anime (28), European cinema (29), Korean cinema (20), Australian cult (19),
horror (25), western comics (17), B-grade/trash (17), Indian arthouse (14),
Latin American (13), silent era (12), African cinema (12), Bollywood (6).

See `references/character-database-reference.md` for full details.

## Files Created by Theming
- `~/.hermes/skins/<name>.yaml` — Hermes skin
- `~/.hermes/profiles/<profile>/SOUL.md` — character persona
- `~/Library/Application Support/iTerm2/DynamicProfiles/hermes-<profile>.json` — tab colour

## Theming Pitfalls
- iTerm profiles need a Guid field — scripts add UUIDs. Missing GUID floods iTerm logs with "Dynamic profile is missing the Guid field" errors.
- Never put subdirectories in DynamicProfiles — iTerm scans everything there. Archive elsewhere.
- Character SOULs should be 200-2000 chars.
- **CRITICAL: `/skin` in Initial Text is unreliable.** iTerm sends keystrokes before Hermes is ready. Set `display.skin: <name>` in the profile's config.yaml instead. See `references/iterm2-skin-initial-text-fix.md`.
- **Root config override**: if `~/.hermes/config.yaml` has a `skin:` directive, it overrides all profile skins. Comment it out.
- Skin YAML filenames must exist in `~/.hermes/skins/` before `/skin <name>` can load them.
- **CRITICAL: profile-specific skins directory.** When a profile has its own `HERMES_HOME`, the skin engine looks in `HERMES_HOME/skins/`, NOT root. Copy skin YAMLs to BOTH locations.
- Profile backup before any destructive operation — use `scripts/backup-all-profiles.sh`.
