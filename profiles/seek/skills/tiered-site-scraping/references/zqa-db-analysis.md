# ZQA's Database Review — 2026-05-24

## Schema Gaps Identified

### Missing Indexes
The site_eval.db has no indexes on `whiffler_done`, `rizzfizz_done`, etc. At 14K rows this isn't a perf issue yet, but every engine will query in a "give me N undone sites" pattern (`WHERE whiffler_done=0 LIMIT N`) which requires a full table scan without indexes. Add before any engine starts scanning.

### Gallery URL gap
Minimal.gallery and land-book.com URLs weren't in the DB. They need provenance tracking (source column) and should be tagged as "unknown tech, good design reference" — separate from awwwards tech-labeled sites.

### Promoted site skip behavior
Need an explicit decision: when scanning, should promoted/ads be skipped entirely, flagged in results, or scanned but labeled separately?

## Engine-Specific Gaps

### Whiffler
- Needs a corpus-scale batch scanning milestone before M3
- DB column contract for `whiffler_techs` (JSON tech list format)
- Decide promoted-site skip behavior

### Rizzfizz
- Needs a sampling plan for 14K-scale design DNA extraction
- DB column output format needs documenting before M1

### Soop
- Natural home for eval-loader task that reads each engine's output and upserts into site_eval.db
- Already modified (3 boops ignored) — confirm DB loader doesn't regress

### Designlang
- No project owner
- DB column exists but orphaned (designlang_done, designlang_result)
- Needs either a project created or folding into soop as a subcommand

### Domain-intel
- No project owner
- DB column exists but orphaned (domain_intel_done, domain_intel_result)
- Needs either a project created or assignment to o0k with explicit eval scope

## Scaling Note
The original Stage 00 plans reference a ~222-site corpus. The actual corpus is now 14K. Scaling assumptions in every engine's command spec need updating.
