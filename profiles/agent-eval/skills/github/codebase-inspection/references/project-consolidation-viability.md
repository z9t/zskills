# Project consolidation viability review

Use this when the user asks whether several local projects should combine, be folded into one product, or remain separate.

## Core pattern

1. Inventory before judging.
   - For each path capture: exists, git boundary, dirty count, last commit, file count/language mix, tests/configs, docs, declared commands, and current check results.
   - Explicitly identify repo-boundary risk when `git rev-parse --show-toplevel` points above the project directory.

2. Classify each project by role, not by name.
   - **Nucleus**: cleanest canonical target; has package shape, specs, tests, CLI, or most coherent architecture.
   - **Data/provenance pack**: manifests, samples, checksums, corpora, source docs; should be imported as data, not app code.
   - **Module donor / parts bin**: useful implemented modules but broken tests, flat imports, dependency sprawl, or unsafe defaults; cherry-pick only after gates pass.
   - **Spec / prompt pack**: design docs and prompts; absorb under `docs/` or `references/`, not as runtime functionality.
   - **Prototype / future app shell**: thin implementation with ambitious plans; preserve concepts, do not let it drive architecture.
   - **Archive / superseded**: keep only for history; mark as replaced.

3. Separate conceptual viability from direct-merge viability.
   - A combination can be viable while a bulk merge is not.
   - Prefer staged migration into the nucleus with explicit acceptance gates.
   - Call out when a repo adds only design intent, not working functionality.

4. Run safe existing gates.
   - Existing tests, dry-run sync/check commands, checksum validation, syntax checks, package CLIs, and no-network smoke checks.
   - For source/data packs, checksum/provenance validation matters more than unit tests.
   - For scraper/network projects, verify that passive/offline defaults remain offline and active network work requires explicit gates.

5. Deliver the recommendation as two layers.
   - **Classification**: what each project is now.
   - **Target architecture**: what the combined project should become.
   - Then list blockers, QA gates, and milestones in priority order.

## Reporting shape

```text
Verdict:
- Combine under <nucleus>, but not as a bulk merge.

Current roles:
- <path>: nucleus / data pack / module donor / spec pack / prototype / archive

Findings:
- BLOCKER/WARNING/NOTE: <issue>
  Why it matters: ...
  Repro/evidence: ...
  Suggested fix: ...

Target architecture:
- <module/dir>: purpose

Migration gates:
- M0: immediate blockers
- M1: establish clean nucleus
- M2: migrate data/specs
- M3: migrate modules one-by-one with tests
- M4+: optional UI/bot/infra after contracts stabilize
```

## Pitfalls

- Do not equate “same domain/problem” with “same maturity.” One repo may be a package, another just prompts, another just samples.
- Do not let the most ambitious plan become the architecture if its implementation is thin.
- Do not import dependency-heavy scraping stacks wholesale. Preserve safety defaults and optional extras.
- Do not treat a passing tiny test suite as product completeness; state exactly what it proves.
- Do not bury repo-boundary problems. Parent/home git worktrees make release review and dirty counts misleading.
