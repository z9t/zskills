# Site Evaluation Database (site_eval.db)

The central evaluation database lives on z9t-hub at `~/know/fleet/data/site_eval.db`. It holds all known sites with their source attribution, tech labels, and scan status columns.

## Schema

`sites` table:
- `url` — full URL (unique)
- `domain` — normalized domain
- `source` — 'awwwards', 'minimal.gallery', 'land-book.com'
- `tech_list` — JSON array of awwwards tech categories
- `is_promoted` — 1 if flagged as ad/template marketplace (10+ tech lists)
- Scan columns: `whiffler_done`, `rizzfizz_done`, `designlang_done`, `domain_intel_done` (all 0 until run)
- Scan result columns: `whiffler_techs`, `rizzfizz_techs`, `designlang_result`, `domain_intel_result` (JSON, null until run)
- `created_at`, `updated_at`

## Stats (as of May 24)

- Total domains: 13,963
- Real sites (non-promoted): 13,958
- Multi-tech (2+ techs): 6,899
- Promoted/ads flagged: 5 (readymag.com, animaapp.com, obriy.design, family.ikea.es, selectrealestate.ca)
- Source: awwwards.com (108 categories), minimal.gallery (226), land-book.com (78)

## Seed Script

`~/know/fleet/data/import-master.py` — reads `awwards_labeled_master.json` and upserts into `site_eval.db`.

## Automatic Updates

Weekly pipeline:
1. Awwwards scraper (this machine, Sun 4AM) → pushes master JSON to z9t-hub
2. Import script runs → new sites added to DB
3. Gallery refreshes (Mon 5AM) → same pipeline
