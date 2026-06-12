---
name: full-page-screenshots
description: "Use when taking full-page screenshots of websites — headless, fast, callable from Agent Eyes. Script at ~/.hermes/scripts/screenshot.py. Supports CLI, Python import, and batch mode."
---

# Full-Page Screenshots

Headless full-page screenshot tool built with Playwright 1.60+ and Python 3.11. 
Designed for the awwwards scraper pipeline and callable from Agent Eyes.

## Location

- Script: `~/.hermes/scripts/screenshot.py`
- Docs: `~/.hermes/scripts/README.screenshot.md`
- Requires: **Python 3.11** (`/opt/homebrew/bin/python3.11`) + `playwright` + Chromium
- Install: `pip3.11 install playwright && python3.11 -m playwright install chromium`

## CLI

```bash
# Single page
~/.hermes/scripts/screenshot.py https://example.com

# Output directory
~/.hermes/scripts/screenshot.py https://example.com --out ~/Desktop

# Mobile viewport (iPhone 14 Pro)
~/.hermes/scripts/screenshot.py https://example.com --mobile

# Batch mode (file with URLs)
~/.hermes/scripts/screenshot.py urls.txt --out ~/Desktop/screenshots
```

## Python Import (for Agent Eyes integration)

```python
from screenshot import fullpage_screenshot

meta = await fullpage_screenshot(
    url="https://example.com",
    out_dir="/tmp/screenshots",
    width=1920,
    mobile=False,
    browser=browser,  # optional: reuse existing Playwright browser
)
```

Returns metadata dict with url, title, screenshot_path, timings (nav_ms, settle_ms, screenshot_ms, total_ms), error (or None).

## Architecture

- Navigation: `wait_until="load"` + best-effort 5s `networkidle` settle (avoids hanging on analytics connections)
- Screenshot: native Playwright `full_page=True` with 120s timeout for huge pages
- Batch mode: sequential, sharing one browser (avoids EPIPE race conditions with concurrent pages)
- Browser args: `--no-sandbox --disable-setuid-sandbox` only (no `--disable-gpu` — causes crashes on macOS arm64 with newer Chromium)

## Performance

- Simple pages: ~2s (incl browser startup)
- Heavy pages: nav ~2-3s, screenshot varies by page height (e.g. 39K px Wikipedia → 24s screenshot)
- Batch (N pages): ~2s + (N-1) × avg per-page-without-browser-startup

## Future: Motion Detection

Planned enhancement: detect animation/motion on pages during screenshot.

Techniques to explore:
- CSS animation detection: `document.querySelector('[style*="animation"], [style*="transition"]')`
- Canvas/WebGL detection: `document.querySelector('canvas, video')`
- Scroll-triggered animation: capture at multiple scroll positions
- Page transitions: observe `DOMContentLoaded` and navigation events
- Motion localization: capture region of screen that changed between states

This will be called from Agent Eyes as a separate function. Track motion data alongside screenshots in metadata JSON.

## Integration with Tiered Scraper

The screenshot function will eventually be called during Tier 3 of the tiered scraping pipeline (Playwright rendering phase). When a page is loaded for content extraction, a full-page screenshot is taken simultaneously. This avoids a separate browser launch for just the screenshot.

The screenshot metadata (dimensions, timings, detected motion) feeds into the site_eval.db on z9t-hub alongside the whiffler/rizzfizz/designlang/domain-intel results.

## See also

- `~/.hermes/scripts/README.screenshot.md` for full details
- `tiered-site-scraping` skill for the pipeline that will call this function
- Kanban card t_5a56b900 for tracking this work
