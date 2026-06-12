# KNOW Source-of-Truth + Profile Notebook Packs

Session lesson: when curating profile/department knowledge and NotebookLM source packs for Max's org, the canonical location for knowledge-based documents is lowercase `/Users/max/know`, not `/Users/max/Know` and not `/Users/max/org`.

## Durable rule

- Papers, knowledge banks, source packs, research notes, and NotebookLM seed documents live under `/Users/max/know/...` as the source of truth.
- `/Users/max/org/...` is an organization map/control surface. It may contain symlinks or pointers to canonical knowledge docs, but should not become the authoritative knowledge store.
- Preserve original org files before replacing them with symlinks, e.g. `file.md.pre-know-canonical`.
- Do not delete or move unknown originals; copy into `/Users/max/know` first, verify, then symlink/pointer outward.

## Working pattern

1. Choose or create the canonical root, e.g. `/Users/max/know/org/` or `/Users/max/know/org-profile-notebooks/`.
2. Copy curated knowledge docs/source packs there.
3. Write a manifest in the canonical root explaining the rule and listing source/canonical mappings.
4. Replace org/project copies with symlinks to canonical `/Users/max/know/...` paths only after preserving backups.
5. Verify symlinks resolve to `/Users/max/know/...` before reporting completion.

## NotebookLM profile pack pattern

For relevant profiles, create focused source-pack files under `/Users/max/know/org-profile-notebooks/`, then create NotebookLM notebooks from those packs. More than one notebook per profile is fine when it reduces overload.

Avoid comma-separated batch titles containing commas: NotebookLM batch-create parsing may split a single intended title like `Profile: designer — Design Systems, UI, Visual QA` into multiple unintended notebooks (`Profile: designer — Design Systems`, `UI`, `Visual QA`). Prefer individual notebook creation or sanitize titles without commas before batch create.

If NotebookLM file upload fails, do not mark the notebook complete just because it exists. Either add the pack as a text source, use the CLI/browser path, or report that notebooks were created but source upload is still pending.
