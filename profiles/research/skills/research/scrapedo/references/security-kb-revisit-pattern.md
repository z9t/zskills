# Scrape.do Security KB Revisit Pattern

Use this when a research/knowledge-base build was weakened by a failing default web backend, access-friction pages, or timeout-prone workers.

## Trigger

- A source pack has mostly hand-curated URLs because `web_search` / `web_extract` failed.
- A profile lane timed out but left partial artifacts.
- NotebookLM import plans exist but sources were not verified or extracted.
- The user says to "go nuts" with Scrape.do credits or explicitly asks to revisit earlier weak lanes.

## Workflow

1. Pick the weakest lanes first: import-plan-only profiles, timed-out profiles, or obviously one-sided source packs.
2. For each lane, run a bounded revisit:
   - 5-8 focused Scrape.do Google searches.
   - 8-15 Scrape.do extractions.
   - Save raw artifacts under `raw/scrapedo-revisit/`.
   - Append only genuinely useful non-duplicate rows to `sources/source-manifest.csv`.
   - Write `docs/scrapedo-revisit-report.md`.
   - Update `docs/notebooklm-import-plan.md` and mirror to `notebooklm/import-plan.md` when present.
3. Keep source classes balanced: papers, talks, books/specs, tools/docs, current practitioner research, and cautious public community/adversarial metadata.
4. Preserve safety boundaries: public/read-only, no login, no stolen data, no malware/kit retrieval, no live targeting.
5. After all revisits, update the cross-profile synthesis with new manifest counts and import priorities.

## Report Skeleton

```markdown
# <profile> Scrape.do Revisit Report

## Scope
<what was weak and what was revisited>

## Search Passes
<queries, artifact paths, status>

## Extraction Results
<URLs, local paths, status, content quality>

## Sources Added Or Refreshed
<source IDs and why they matter>

## Top NotebookLM Imports
<numbered list of best sources plus this report>

## Eval Fixtures Suggested
<Red/Blue battle fixtures unlocked by new sources>

## Issues / Access Friction
<bot checks, weak metadata pages, PDFs that need direct import>
```

## Lessons From 2026-06-12 Security KB Revisit

- Scrape.do was useful for replacing a failed Firecrawl-backed default search/extract pass.
- The strongest improvement came from revisiting the weakest lanes first: `sec-re`, `sec-firmware`, `sec-social-honeypot`, `sec-webapp`, and the timed-out `sec-js-php-api` lane.
- If a delegated worker times out but wrote artifacts, inspect and continue manually rather than discarding the lane.
- For NotebookLM, revisit reports are good import anchors because they point to the top source URLs and local extracts.
