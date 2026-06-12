# Knowledge gap audit + NotebookLM cleanup pattern (2026-06-11)

Use this reference when curating Max's scientific-paper/book library against active org/profile discussions.

## Library inspection pattern

Check all three layers before claiming a gap:

1. Filesystem inventory
   - Papers: `/Users/max/know/max_knowall/AI_Research/Papers/`
   - Paper drops: `/Users/max/know/max_knowall/AI_Research/Papers/00_Workflow/Inbox/Hermes_Drops/`
   - Books: `/Users/max/know/Books/` and `/Users/max/Know/Books/`
2. QMD / semantic index
   - Query `org-subject-notebooks`, `org`, `z9t-know`, and any configured paper/source collections.
   - On this Mac, prefer `qmd query ... --no-gpu --no-rerank` for stable retrieval.
3. NotebookLM/source-pack layer
   - Inspect subject notebooks and local packs under `/Users/max/know/org-subject-notebooks/`.
4. Session/discussion mining
   - Treat mined session files as clues, not authoritative source matter. Verify against project docs and library holdings.
5. External discovery
   - If web search or Semantic Scholar is unavailable/rate-limited, use OpenAlex for candidate gap-fill papers.

## Useful inventory output shape

Create both:

- `/Users/max/know/org/knowledge-gap-audit-YYYYMMDD.md` — human-readable conclusions and candidate fills.
- `/Users/max/know/org/knowledge-gap-audit-YYYYMMDD.json` — machine-readable counts, paths, keyword hits, examples.

Recommended sections:

- How inspected the store.
- Inventory found: papers/books/source packs/notebooks.
- Discussion-derived subjects and coverage judgement.
- Strong areas, medium/source-pack-only areas, weak areas.
- Sources added now.
- Candidate next fills.
- Caveats.

## NotebookLM cleanup pattern

If a batch operation creates many empty notebooks by mistake:

1. List notebooks and identify only the intended deletion class.
2. Save a manifest before deletion, e.g. `/Users/max/know/org-profile-notebooks/deleted-empty-profile-notebooks-manifest-YYYYMMDD.json`.
3. Delete only notebooks matching all filters, e.g. title starts with `Profile -` or `Profile:` AND `source_count == 0`.
4. Never delete non-empty notebooks or ambiguous empty notebooks without explicit user approval.
5. Verify final count and that the targeted class is gone.

## Subject-notebook lesson

For Max's org/profile knowledge, prefer subject-matter notebooks over profile notebooks:

- Profile docs/maps route to subjects.
- Subject notebooks hold source matter.
- If a profile notebook exists, it should be an index/route, not the primary working library.

## Gap-fill lesson from this session

A filename/QMD audit found strong coverage in:

- agent memory/skills/procedural knowledge
- evaluation/benchmarks
- agent orchestration/tool use
- design foundations/books

Weak coverage found in:

- ads/advertising/marketing science
- older-adult UX/accessibility/local-first assistive interfaces
- gamification/leaderboards/public eval motivation
- modern design-token/design-system engineering evidence
- knowledge-rotation/RAG source-set-size evidence

For ads, arXiv PDFs were dropped to Hermes_Drops and arXiv URL sources were added to NotebookLM subject notebooks. For DOI-only papers, add DOI/metadata text queues first, then acquire legal PDFs or stable URLs later.