# Per-Profile Skill Sync from GitHub

When skills live in a GitHub skillmd library and each Hermes profile needs
only its subset, use the `skills.assigned` config pattern with a sync script.

## Config

Each profile's `config.yaml` gets `skills.assigned`:

```yaml
skills:
  assigned:
  - agent-eval
  - agent-pipeline-spawning
  - deep-research
  - localiser
  external_dirs:
  - ~/.hermes/skills-synced/seek
```

Available skills: browse `github.com/z9t/skillmd/tree/main/library/skills`

## Sync

```bash
python3 ~/.hermes/scripts/sync-profile-skills.py              # all profiles
python3 ~/.hermes/scripts/sync-profile-skills.py seek soop    # specific
python3 ~/.hermes/scripts/sync-profile-skills.py --dry-run    # preview
```

## Adding Skills to a Profile

1. Add skill name to `skills.assigned` in the profile's `config.yaml`
2. Run `sync-profile-skills.py <profile-name>`
3. Restart gateway or `/reset`

## Notes

- AGENTS.md governance skills (script-first, modular-first) are skipped
- `.j2` template skills (localiser, localiser-light) are handled
- Old catch-all `skills-synced/skillmd` is cleaned on sync
