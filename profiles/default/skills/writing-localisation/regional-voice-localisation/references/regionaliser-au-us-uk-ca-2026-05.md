# Regionaliser AU/US/UK/CA expansion — 2026-05

Context: The user asked to complete `/Users/max/Code/vibelaw/docs/prompt-au-english-skill.md`, which led to expanding `/Users/max/Code/regionaliser` regional data for AU, US, UK, and Canada. The important reusable lesson was not the specific row contents, but the shape of the data and safeguards needed to avoid shallow national caricature.

## Useful project pattern

When a project generates regional prompt skills from structured data:

1. Inventory current CSV schemas and row counts first.
2. Add new dimensions only if the renderer/build scripts are updated too.
3. Keep regional source notes next to each region, e.g. `regions/<code>/SOURCES.md`.
4. Validate raw data, then build generated skills, then inspect generated output for new sections.

Observed commands in this project:

```bash
python3 core/scripts/validate.py
python3 core/scripts/build_skills.py --regions au,us,uk,ca
```

## Data files expanded in that session

Per region:

- `vocabulary.csv`
- `lexicon.csv` — newly added richer vernacular layer
- `cultural_references.csv`
- `false_friends.csv`
- `foreign_tropes.csv`
- `generations.csv`
- `regions.csv`
- `registers.csv`
- `sociolects.csv`
- `spelling.csv`
- `urban_rural.csv`

## Durable schema ideas

`lexicon.csv` worked best with:

- `term`
- `category`
- `register`
- `region_or_group`
- `meaning`
- `usage_notes`
- `avoid_when`

`foreign_tropes.csv` should force alternatives, not just warnings:

- outsider projection / trope
- why it is false or incomplete
- real local signal
- what to use instead

`urban_rural.csv` should avoid binary city/country framing:

- capital / large-city
- suburban
- regional centre
- rural / remote

## Reporting shape the user accepted

Short, direct plain-text summary:

- regions changed
- files changed
- anti-trope safeguards added
- per-region row counts
- validation/build commands run
- whether committed

Avoid long narrative about research process unless asked.
