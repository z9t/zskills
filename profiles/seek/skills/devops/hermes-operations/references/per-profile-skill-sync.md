# Per-Profile Skill Sync from GitHub

Pattern for assigning a subset of a GitHub skill library to specific Hermes profiles.

## Setup

1. Push skill library to GitHub (e.g. `z9t/skillmd`)
2. Add `skills.assigned` list to each profile's `config.yaml`:
```yaml
skills:
  assigned:
  - skill-name-one
  - skill-name-two
  external_dirs:
  - ~/.hermes/skills-synced/<profile-name>
```
3. Run sync script: pulls repo, copies only assigned skills per profile

## Sync script

Lives at `~/.hermes/scripts/sync-profile-skills.py`. Clones/pulls the GitHub skillmd repo to a cache, reads each profile's `skills.assigned` list, copies only those skills to `~/.hermes/skills-synced/<profile>/`.

```bash
python3 ~/.hermes/scripts/sync-profile-skills.py          # all profiles
python3 ~/.hermes/scripts/sync-profile-skills.py seek soop # specific ones
```

## Changing assignments

Edit the `skills.assigned` list in the profile's `config.yaml`, re-run the sync script. No GitHub push needed unless adding new skills to the library.

## Token note

For private repos, set `GITHUB_TOKEN` in `~/.hermes/.env`. The sync script uses unauthenticated HTTPS for public repos.

## Pitfall: external_dirs + local skills tree collision

If a profile has BOTH a local skills tree (e.g. `skills/` directory with many
categories) AND `external_dirs` pointing to synced skills, and the `assigned`
skills already exist in the local tree, Hermes loads the skill twice — once
from the local tree, once from the external dir. This causes `[error]` at
load time with 0.0s duration (immediate parse/collision failure).

**Symptoms:**
```
📚 skill  task-decomposition-and-routing  0.0s [error]
📚 skill  /path/to/profile/skills/task-decomposition-and-routing/SKILL.md  0.0s [error]
📚 skill  task-decomposition-and-routing/task-decomposition-and-routing  0.0s [error]
```

The same skill loads from 3+ different resolution paths.

**Fix:** Remove `external_dirs` from the profile's config if the assigned
skills already exist in the profile's local skills tree:

```yaml
# BEFORE — collision
skills:
  external_dirs:
  - ~/.hermes/skills-synced/soop
  assigned:
  - task-decomposition-and-routing

# AFTER — clean
skills:
  # no external_dirs — skills already in local tree
  assigned:
  - task-decomposition-and-routing
```

**When to keep external_dirs:** Only when the assigned skills do NOT exist
in the profile's local skills tree. This is common for lean profiles
(like seek's 15 curated skills) where the synced dir is the sole source.
