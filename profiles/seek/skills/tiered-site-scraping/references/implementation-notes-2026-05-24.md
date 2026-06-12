# Tiered Scraping — Implementation Notes (2026-05-24)

## Session Context

This session built the awwwards tech category scraper (108 categories, Crawlee + Playwright) and discussed the next phase: scraping individual sites for structured data. The user outlined a 7-tier escalation system.

## Key Decision: Crawlee over Scrapy

200ok project uses Crawlee + Playwright, not Scrapy. Scrapy's `scrapy crawl` command was unreliable with the async Playwright download handler — the `start_requests` method never fired via `CrawlerProcess` despite working when imported directly. Crawlee worked first time.

See `scraping-javascript-sites` skill and its `references/crawlee-v1.6-api-quirks.md` for the specific API issues.

## Tiered System (as discussed)

| Tier | Method | Speed | Cost | Purpose |
|------|--------|-------|------|---------|
| 0 | Masscan TCP probe | ms | Minimal | Check if site is up, returns 200 |
| 1 | Headers + DNS | <1s | Minimal | IP, CDN, GeoIP, server info |
| 2 | Static HTML (requests) | 1-2s | Low | Text content, meta, links |
| 3 | Playwright (JS) | 3-8s | Moderate | Full rendered page |
| 4 | Interactive (click around) | 10-30s | High | SPA detection, dynamic content |
| 5 | LLM-assisted (local Ollama) | 30s-2m | Very high (compute) | Classify, design parser variants |
| 6 | LLM-assisted (API) | 5-30s | High ($) | Same as 5 but API model |
| 7 | Human | Minutes | Highest | Manual analysis |

## Integration Points

- **Tier 0-1**: Already partially in whiffler (headers) and domain-intel (DNS)
- **Tier 2-3**: 200ok project (Crawlee + Playwright)
- **Tier 5**: mia-ollama profile (night-runner, local LLM)
- **Database**: site_eval.db on z9t-hub has columns for all scan results
- **Screenshots**: full-page screenshot script at ~/.hermes/scripts/screenshot.py

## What's Not Built Yet

- Masscan (Tier 0) — dangerous, needs careful safety gates
- Tier 4 (interactive clicking) — may need Playwright's `page.click()` patterns
- Tier 5 (LLM parser design) — the mia profile is scaffold but not populated
- The structured HTML → fields extraction logic is the core unsolved problem
- Crawlee's built-in `Router` with per-category handlers blocks closure capture (`cat=cat` fix needed)
