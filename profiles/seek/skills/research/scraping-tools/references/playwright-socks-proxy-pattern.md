# Playwright SOCKS Proxy Scraper Pattern

Full script template for scraping JS-heavy awwwards category pages through the z9t-hub SOCKS tunnel.

## Prerequisites

```bash
# Start SOCKS tunnel in background terminal
ssh -D 1080 -N -C z9t-hub

# Verify Mullvad exit IP
curl -s --socks5 127.0.0.1:1080 https://ifconfig.me
```

## Script structure

```python
import asyncio, json
from pathlib import Path
from playwright.async_api import async_playwright

PROXY = {"server": "socks5://127.0.0.1:1080"}
OUT = Path("/path/to/output/dir")
LIST_FILE = Path("/path/to/categories/list.txt")
SKIP = {'categories', 'already', 'have'}

async def scrape_category(browser, cat):
    url = f"https://www.awwwards.com/websites/{cat}/"
    all_sites = set()
    page_num = 1
    
    while True:
        page_url = f"{url}?page={page_num}" if page_num > 1 else url
        ctx = await browser.new_context(proxy=PROXY)
        page = await ctx.new_page()
        try:
            await page.goto(page_url, wait_until="networkidle", timeout=30000)
            await page.wait_for_timeout(3000)
            
            skip = ['awwwards.com', 'facebook.', 'twitter.', 'instagram.', 'linkedin.']
            links = await page.eval_on_selector_all("a[href]", "els => els.map(el => el.href)")
            
            before = len(all_sites)
            for href in links:
                if any(s in href for s in skip):
                    continue
                if '//' in href:
                    domain = href.split('/')[2]
                    if '.' in domain:
                        all_sites.add(f"https://{domain}")
            
            if len(all_sites) == before:
                break
            page_num += 1
            await asyncio.sleep(2)
        finally:
            await ctx.close()
    
    # Save per-category JSON
    f = OUT / f"{cat}.json"
    existing = json.load(open(f))["urls"] if f.exists() else []
    with open(f, 'w') as fh:
        json.dump({"tech": cat, "total": len(all_urls), "urls": sorted(all_urls)}, fh, indent=2)

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for cat in categories:
            await scrape_category(browser, cat)
        await browser.close()

asyncio.run(main())
```

## Why this works

- **Playwright** renders full JS — catches gallery items Firecrawl misses
- **SOCKS proxy** routes through z9t-hub Mullvad — no IP exposure
- **Per-category JSON** keeps tech labels attached to each URL
- **Pagination loop** (`?page=N`) continues until no new sites found

## Why NOT Scrapy

Scrapy's `scrapy crawl` command had issues calling `start_requests` on this project's spider — the import-direct approach worked (`list(spider.start_requests())`) but the crawl command finished in 0.2s without scheduling anything. Root cause wasn't fully diagnosed. **Workaround:** use CrawlerProcess directly, or skip Scrapy entirely and use raw Playwright.
