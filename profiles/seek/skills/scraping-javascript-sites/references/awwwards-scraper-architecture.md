# Awwwards Scraper Architecture

Built inside the 200ok project (`src/ok200/awwwards.py`) using Crawlee + Playwright through Mullvad IP protection.

## Architecture

```
technologies-list-awwards.txt  (103 categories)
       │
       ▼
[run_all()] ── iterates categories, one PlaywrightCrawler per category
       │
       ├─ require_mullvad_connected() — exits if Mullvad not on
       ├─ load_existing_awwwards_urls() — dedup against previous runs
       ├─ load_gallery_urls() — for cross-ref whiffler eval
       │
       ▼
[PlaywrightCrawler per category]
       │
       ├─ navigates to https://www.awwwards.com/websites/{tech}/
       ├─ extracts all anchor hrefs
       ├─ filters via extract_site_origins() + _is_skipped_host()
       ├─ dedups against existing category_urls
       ├─ saves to scraped/{tech}.json
       └─ paginates until 3 consecutive empty pages or 404
```

## Key Design Decisions

### Per-category crawler instance
Each category creates its own `PlaywrightCrawler` (slow but isolated). Browser starts fresh per category. Avoids accumulated state / cookie issues across unrelated categories.

### Mullvad check at startup
`require_mullvad_connected()` checks `mullvad status` and refuses to run if not connected. No scraping without IP protection.

### Pagination: 3-empty-pages rule
Galleries recycle featured sites. To avoid stopping early: continue paginating until 3 consecutive pages return 0 new domains OR a 404 (end-of-pagination). The `empty_pages` counter is passed through `user_data` on each `add_requests()` call.

### IP rotation
Mullvad relay rotates every 10 categories (configurable). Cycle: sg-sin → jp-tky → us-lax → au-syd → gb-lon → de-fra → nl-ams → ca-tor → back. Each rotation takes ~5 seconds.

### User agent rotation
Random choice from 7 UAs per page: Mac Chrome/Safari, Windows Chrome, Linux Chrome. Set via `page.set_extra_http_headers()`.

### Output format per category
```json
{
  "tech": "react",
  "source": "https://www.awwwards.com/websites/react/",
  "updated_at": "2026-05-24T...",
  "total": 642,
  "new_total": 31,
  "urls": ["https://site1.com", ...],
  "new_urls": ["https://site2.com", ...]
}
```

## Data

- 108 tech categories scraped
- 25,975 total URLs
- 13,963 unique domains
- 6,899 multi-tech (2+ categories)
- 5 flagged as promoted/ads (10+ categories)
- Cross-referenced with 304 gallery URLs from minimal.gallery + land-book.com

Master dataset: `~/Documents/Code/Minimal Gallery Parser/awwards_labeled_master.json`
Live DB on z9t-hub: `~/know/fleet/data/site_eval.db`

## Run

```bash
# Local (with Mullvad on)
cd /Users/max/Documents/Code/200ok
uv run --extra browser python3 -c "
import asyncio
from ok200.awwwards import run_all
asyncio.run(run_all())
"

# Dry-run (no browser, just shows what would be scraped)
uv run --extra browser python3 -m ok200 awwwards --dry-run
```

## Cron

- Weekly: Sunday 4 AM (local machine, Mullvad check)
- Auto-pushes results to z9t-hub: `~/know/fleet/data/`
- Gallery URL refresh: Monday 5 AM
