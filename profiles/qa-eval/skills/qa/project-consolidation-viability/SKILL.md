---
name: project-consolidation-viability
description: Evaluate whether multiple local projects should be combined, kept separate, archived, or treated as data/prototype/donor repos. Use for portfolio cleanup, repo folding, consolidation planning, and migration QA.
---

# Project Consolidation Viability

Use this before merging or folding projects together.

## Classify each path

Assign exactly one primary role:

- nucleus: best canonical target repo/project
- donor: useful code/docs to cherry-pick after tests
- data_pack: source data/provenance/input, not app code
- prototype: concept/demo that should not drive architecture
- companion: separate layer that complements the core project
- archive: keep for reference only
- superseded: replaced by another path/project
- unknown: insufficient evidence

## Inventory first

For each path collect:

- exists / path
- own git repo or parent repo boundary
- dirty count
- last commit if available
- file count and top extensions
- tests/configs/package metadata
- README/spec claims
- existing test/check results
- generated/cache files in project surface

## Viability checks

### Repo boundary

WARNING if project resolves to a parent/home git repo. This makes release/change review unreliable.

### Maturity mismatch

BLOCKER for bulk merge if one project is a scaffold and another is a failing prototype. Prefer staged migration.

### Test status

BLOCKER if the proposed nucleus has failing core tests.
WARNING if donor code has failing tests but can be cherry-picked later.

### Architecture fit

Check whether each project’s responsibilities are distinct:

- core library/engine
- persona/product companion
- data/provenance pack
- UI/app shell
- scraper/fetcher
- parser/extractor
- storage/indexing

Distinct responsibilities may mean “separate but connected,” not merged.

### Safety fit

For scraping/security/network projects, identify active network, mass scan, proxy, browser, and full-corpus operations. These must remain explicit gates, not defaults.

## Output format

```text
Verdict: combine | keep separate | staged consolidation | archive/supersede

Recommended canonical target:
- <path>

Classification:
- <path>: nucleus/donor/data_pack/prototype/companion/archive/superseded — <why>

BLOCKERS:
- ...

WARNINGS:
- ...

Target architecture:
- ...

Migration milestones:
- M0: immediate hygiene/checks
- M1: canonical shell
- M2: migrate lowest-risk donor
- M3: QA gate
- M4: archive/supersede old paths
```

## Harsh rules

- Do not recommend bulk merge when tests are failing.
- Do not let a prototype dictate the nucleus architecture.
- Do not collapse a companion/product/persona layer into the foundation if the user says it complements it.
- Treat data packs as inputs, not codebases.
- Separate “current state” from “desired architecture.”
