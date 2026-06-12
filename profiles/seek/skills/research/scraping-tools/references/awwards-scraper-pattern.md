# Awwwards Tech Category Scraper

## Purpose
Build a labeled dataset of sites tagged with known technologies from awwwards.com. Each site URL is paired with the technology it was found under (e.g., a site on the three-js category page is tagged with `three-js`).

## Source URL Structure
```
https://www.awwwards.com/websites/{category}/
https://www.awwwards.com/websites/{category}/?page=2
https://www.awwwards.com/websites/{category}/?page=3
```

## Full Category List
At `/Users/max/Documents/Code/Minimal Gallery Parser/awwards-tech-lists/technologies-list-awwards.txt` (103 categories). Only tech-defining categories should be scraped (skip design tools like photoshop, infrastructure like nginx, generic like html5).

## Scraper Script
At `/Users/max/Documents/Code/Minimal Gallery Parser/scrape_awwards_categories.py`

Key design:
- **Firecrawl cloud only** — no direct IP hits
- **Paginates** through `?page=N` until a page returns 0 new URLs
- **Skips already-had categories** — GSAP, anime-js, elementor, motion, rellax-js, three-js, tween-js
- **Saves per-category** — each category gets its own `{cat}_new.json` in the tech-lists directory

## Output Format
Per-category file (`{cat}_new.json`):
```json
{
  "tech": "three-js",
  "source": "https://www.awwwards.com/websites/three-js/",
  "total": 127,
  "urls": ["https://site1.com", "https://site2.com", ...]
}
```

## Combined Labeled Dataset
At `/Users/max/Documents/Code/Minimal Gallery Parser/awwards_labeled.json`:
```json
{
  "total": 4938,
  "sites": [
    {"url": "https://site1.com", "tech": "three-js"},
    {"url": "https://site2.com", "tech": "gsap"}
  ]
}
```

## Per-Tech Clean Files
At `/Users/max/Documents/Code/Minimal Gallery Parser/awwards-tech-lists/{tech}_clean.json`:
```json
{
  "tech": "GSAP",
  "total": 4134,
  "urls": ["https://site1.com", ...]
}
```

## Usage for Eval
Run whiffler/rizzfizz against known-tech sites to verify detection accuracy:
```bash
# Test whiffler against a known three-js site
node /Users/max/Documents/Code/whiffler/src/cli/whiffler.js --json https://known-threejs-site.com
# Check if whiffler reports "Three.js" in the technologies list
```

## Pitfalls
- IPv6 malformed URLs can crash urlparse — wrap in try/except
- Each category has 1-10+ pages; check `added == 0` to stop pagination
- Some categories return 0 results (dead category) — the pagination loop naturally terminates
- Keep source lists separate per gallery (minimal.gallery vs land-book.com) — do not merge into one file
