# Org Structure Design Patterns

Patterns for designing knowledge organization trees like `/Users/max/org/`.

## Layered Inheritance (Delta-Only)

Only CHANGES recorded at each level. Everything else inherited from above.

```
org/global.env          ← Secrets ($VARIABLE refs only, values from Proton Pass)
org/master-config.yaml  ← All defaults: models, toolsets, skill collections
org/themes.yaml         ← Visual: colours, fonts, iTerm profiles, skins
org/<dept>/config.yaml  ← Only OVERRIDES from master
org/profiles/<name>/    ← Only OVERRIDES from dept
```

To resolve effective config: walk up, merge. Only deltas written.

## Three-Document Split

| Document | Concern | Backend |
|----------|---------|---------|
| `global.env` | Secrets, API keys, tokens | Proton Pass |
| `config.yaml` | Models, providers, toolsets, skills, cron | Git |
| `themes.yaml` | Colours, fonts, iTerm profiles, skins | Git |

## Progressive Disclosure

Level 1: README with links + 1-line descriptions + keywords
Level 2: Dept README — area of responsibility, profiles, projects  
Level 3: Dept config/projects/howto — extracted values, project details
Level 4: Profile folders — symlinks to live files, extracted values

## Isolation Pattern

Separate concerns that could confuse the main tree:
- Dr Tim → `org/max/drtim/` (linked, not inlined)
- z9t-hub → `org/ops/z9t-hub/` (linked, not inlined)

## Project Handling

- Existing projects NOT migrated — symlinks + docs only
- New projects MAY live in org/projects/
- Profiles reference projects with hashtags (#project-name)
- tracking.csv per project: date, files changed, summary, source

## Naming

- Macdaddy copies: `t-` prefix (t-perfeng, t-swiftui)
- Soop variants: `soop-<dept>` / alias `s-<short>`
- Aliases in _index.md

## Colour Convention

Soop family: yellow/brown (#D4A017/#8B6914) + single dept accent. All visually adjacent.
