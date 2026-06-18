# KNOW artifact placement + profile NotebookLM lap (2026-06-11)

Session learning from org/profile curation work.

## User correction: `$HOME/know` is the root, not a flat bucket

The user corrected an over-broad interpretation of “centralize in know.” The durable rule is:

- Scientific papers stay with all other scientific papers:
  `$HOME/know/max_knowall/AI_Research/Papers/`
- Paper drops / newly delivered papers go to:
  `$HOME/know/max_knowall/AI_Research/Papers/00_Workflow/Inbox/Hermes_Drops/`
- Books stay with all other books:
  `$HOME/know/Books/`
- Principles stay in:
  `$HOME/know/principles/`
- Org/profile knowledge docs, source banks, overlays, distillations, and NotebookLM seed packs can live under:
  `$HOME/know/org/`
  `$HOME/know/org-profile-notebooks/`
- `$HOME/org` and project folders are maps/launchpads; use symlinks or pointers back to `$HOME/know`, not independent source-of-truth copies.

Do not flatten PDFs/books into `$HOME/know/org` merely because they relate to org/profile work.

## Useful local artifacts produced in the session

- Placement convention:
  `$HOME/know/KNOW_PLACEMENT_CONVENTION.md`
- Profile operations map:
  `$HOME/know/org/profile-operations/PROFILE_OPERATIONS_MAP.md`
- Profile operations manifest:
  `$HOME/know/org/profile-operations/PROFILE_OPERATIONS_MANIFEST.json`
- Scientific-paper distillation:
  `$HOME/know/org/distillations/SCIENTIFIC_PAPERS_BY_DEPARTMENT.md`
- Book/longform distillation:
  `$HOME/know/org/distillations/BOOKS_AND_LONGFORM_SOURCES_BY_DEPARTMENT.md`
- NotebookLM creation/seed manifest:
  `$HOME/know/org-profile-notebooks/NOTEBOOKLM_CREATION_AND_SEED_MANIFEST.md`

## NotebookLM operational quirks observed

- Batch-create titles are comma-split by some NotebookLM MCP paths. Avoid commas inside titles; prefer stable forms such as:
  - `Dept - design`
  - `Profile - dev - builder`
- File-source upload failed in this session with a generic `Could not add file source`, while `source_type=text` worked.
- Do not encode “file upload is broken” as a permanent constraint. Use this as a fallback pattern: if file upload fails, add the local seed pack content as a text source and record which notebook was seeded.
- Verify with `notebook_list` and source counts. A created zero-source notebook is not complete.

## Recommended profile notebook pattern

1. Build canonical source-pack MDs under `$HOME/know/org-profile-notebooks/`.
2. Create clean notebook names without internal commas.
3. Seed department notebooks first.
4. Seed high-signal profiles next: `soop`, `builder`, `architect`, `qa-eval`, `know-skill`, `soop-design`, `soop-marketing`, ads/analytics, `macsec`, `swiftui`, `ui-design`.
5. Keep a manifest of notebook IDs, source counts, and seed status.

## Relevant project roots added to profile maps

- `$HOME/Documents/projects/sites`
- `$HOME/Documents/projects/Design`
- `$HOME/Documents/Code/soop`
- `$HOME/Documents/Code/LLMia`
- `$HOME/Documents/Code/pidge`
- `$HOME/Documents/Code/a-eyes`
- `$HOME/Documents/Code/a-eyes_mk2`
- `$HOME/Documents/Code/z9t-core`
- `$HOME/Documents/Code/z9t-site`
