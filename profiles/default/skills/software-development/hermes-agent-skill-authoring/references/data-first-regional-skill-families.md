# Data-First Regional Skill Families

Use this pattern when a task starts as one skill but clearly becomes a family of installable regional/jurisdictional variants, such as AU/US/UK/CA English packs.

## Core lesson

Do not hand-maintain four large sibling SKILL.md files if they share the same capability shape. That creates drift: one region gains generation layers, another gains cultural references, another gets a better installer, and future agents cannot tell which skill is authoritative.

Instead:

```text
project/
  core/
    scripts/
      build_skills.py
      install_regions.py
      validate.py
    templates/
      SKILL.md.tpl
  regions/
    au/
      manifest.json
      data/*.csv
    us/
      manifest.json
      data/*.csv
    uk/
      manifest.json
      data/*.csv
    ca/
      manifest.json
      data/*.csv
```

## Rules

1. Shared behaviour goes in central scripts only.
2. Shared output structure goes in central templates only.
3. Region-specific content goes in `regions/<code>/data/` and `manifest.json`.
4. Generated `build/` output is not the source of truth.
5. If a capability exists for one region, represent it as a common table/field for every region, even if some regions are sparse at first.
6. Specialist domains belong in overlays, not in the base region skill. For example, keep ordinary AU English separate from Australian legal vocabulary.
7. Install selected regions by copying only generated region skill folders to the target skill directory.

## Minimum data tables for language simulation packs

- `spelling.csv`
- `vocabulary.csv`
- `registers.csv` — casual, social/business, formal
- `generations.csv` — Gen Z, Millennial, Boomer/older
- `regions.csv` — internal regional differences
- `sociolects.csv` — class-coded/rural/urban voice notes, with cautions
- `cultural_references.csv` — films, TV, comedy, sport, food, quotes, humour
- `false_friends.csv` — cross-jurisdiction traps

## Scope guard

If the repo context suggests a domain, do not automatically make the skill domain-specific. Ask before expanding scope, or keep domain material in a separate reference/overlay.
