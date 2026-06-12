---
name: scraping-javascript-sites
description: "Use when scraping websites where content is rendered by JavaScript (React, Vue, SPAs, dynamic galleries). Covers tool selection, approach, and common pitfalls for JS-heavy sites."
---

# Scraping JavaScript-Rendered Sites

Not all sites serve content in the initial HTML. SPAs, dynamic galleries, and modern frameworks load data via XHR/fetch after the page loads.

## Tool Options

| Tool | Best For | Speed | Notes |
|------|----------|-------|-------|
| **Playwright** (direct) | Complex JS interactions, multi-page flows | Slow (~5-8s/page) | Most reliable. Good debugging with `page.screenshot()`. |
| **Crawlee + Playwright** | Multi-page crawls with politeness controls | Moderate (~3-8s/page) | Built-in retries, concurrency, stats. Used in 200ok project. |
| **Scrapy + Playwright** | Large-scale scrapy projects needing JS | Moderate | Scrapy's crawl command can be finicky with async handlers. Crawlee is often simpler. |
| **Firecrawl** (cloud) | Single page scrapes with JS support | Fast (~2-5s) | Proxied through their IP. Supports `waitFor` and custom `actions`. Best for quick one-offs. |

## SOCKS Tunnel Proxy (when Firecrawl not available)

When you need to scrape without Mullvad on this machine but want IP protection:

```bash
# Start tunnel through server with VPN
ssh -D 1080 -N -C z9t-hub

# Route playground/crawlee through tunnel
ALL_PROXY=socks5://127.0.0.1:1080 uv run --extra browser python3 script.py
```

Crawlee accepts proxy config: `ProxyConfiguration(proxy_urls=["socks5://127.0.0.1:1080"])`

## Approach: JS-Heavy Gallery/Listing Pages

### 1. Initial Recon
```bash
curl -s <url> | grep -c "my-content-class"        # Check if content is in HTML
curl -s <url> | grep -oP 'src="[^"]*\.js"' | head -5  # JS bundle size
```

### 2. Wait for Content
```python
await page.wait_for_selector("div.gallery-item", timeout=15000)  # Best: specific element
await page.wait_for_timeout(3000)                                   # Fallback: arbitrary wait
await page.goto(url, wait_until="networkidle")                      # For SPAs loading data
```

### 3. Extract
```python
links = await page.eval_on_selector_all("a[href]", "els => els.map(el => el.href)")
```

### 4. Pagination with Dedup

Galleries and listing pages recycle content across pages (featured sites, recommended items). This means you can't trust "no new sites found" as a stop signal.

**Recommended pattern: stop after 3 consecutive pages with 0 new domains**
```python
all_urls = set()
empty_pages = 0
page = 1
while empty_pages < 3 and page <= max_pages:
    page_url = f"{url}?page={page}" if page > 1 else url
    try:
        sites = extract_sites(page_url)
        before = len(all_urls)
        all_urls |= set(sites)
        if len(all_urls) == before:
            empty_pages += 1
        else:
            empty_pages = 0  # reset on any new content
        page += 1
    except (NotFound, HttpClientStatusCodeError):
        break  # 404 = definitive end
```

The 404 (end-of-pagination) is the ONLY reliable stop signal. Content-free pages with recycled sites are not the end — they're just pages where everything was already on earlier pages. Wait for 3 consecutive empty pages before giving up, or let the 404 do its job.

**Load-more buttons:**
```python
while True:
    try:
        await page.click("button.load-more", timeout=5000)
        await page.wait_for_timeout(2000)
    except:
        break
```

**Infinite scroll:**
```python
for _ in range(10):
    await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    await page.wait_for_timeout(2000)
```

## Do's and Don'ts

### Do
- ✅ Use `wait_for_selector` with a specific content element, not just timeout
- ✅ Check if Firecrawl works first — it handles JS and IP protection in one shot
- ✅ Test with a single page before scaling to 100+
- ✅ Save incremental results
- ✅ Extract only needed data, not full page HTML
- ✅ **Verify data quality before declaring it junk** — check actual URLs, count them, compare against ground truth. Some results that look like "nav/footer links" are real gallery sites.
- ✅ **Count your output before reporting quality** — a scraper that returned "237 URLs" needs verification, not reporting as fact. Always check the actual file.

### Don't
- ❌ Don't assume results are garbage before verifying — some galleries look like nav links but are real entries. Check actual output files before making quality claims.
- ❌ Don't build a new scraper from scratch — extend existing projects (200ok, receiverer)
- ❌ Don't kill a running scraper process without asking the user first
- ❌ Don't insert fallback data if the scraper returned nothing — surface the failure honestly
- ❌ Don't make architectural decisions about scraper changes without telling the user what you're about to do
- ❌ Don't use Selenium for new projects — Playwright is better in every way
- ❌ Don't download every page if a sitemap or API endpoint exists
- ❌ Don't assume pagination goes to page 100 — some categories have 1-2 pages only
- ❌ Don't use requests/httpx for JS-rendered sites — use Playwright or Crawlee

## Pitfalls

- **URL parsing**: JS-rendered pages mix nav, social, CDN URLs with real data. Always filter with a skip list.
- **IPv6 URLs**: Some scraped links have IPv6 format. Wrap `urlparse()` in try/except.
- **404 is end-of-pagination**, not an error — stop on first 404 while paginating
- **Don't stop on empty sites**: Galleries and listing pages often recycle featured content across pages. Later pages may return 0 new domains but valid content still exists. Continue until 404 regardless of `sites` being empty.
- **Rate limiting**: Stay at ~1 request per 2-3 seconds. Auto-rotate Mullvad relay on failures.
- **Data quality**: Just because you see the target site's domain in the output doesn't mean ALL links are junk. The gallery sites are mixed in with the nav — filter properly rather than dismissing the whole batch as "nav/footer junk."
- **Don't build from scratch**: When a scraping project already exists (200ok, receiverer), extend it rather than building a new one. 200ok has Crawlee + Playwright + CLI structure already wired.
- **Verify before declaring**: If you think scraped data is "nav/footer junk," check the actual URLs, count them, and compare against known ground truth. Don't dismiss results based on a hunch — you lose time and user trust.
- **The user's experience with their tools beats your README reading.** Don't claim operational familiarity with scrapers you've only read about. If the user says they've run similar scrapers before, believe them.

### User-Agent Rotation

JS-heavy sites fingerprint browsers aggressively. Rotate UAs per page:

```python
USER_AGENTS = [
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Safari/604.1",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/130.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:135.0) Gecko/20100101 Firefox/135.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:135.0) Gecko/20100101 Firefox/135.0",
]

await page.set_extra_http_headers({"User-Agent": random.choice(USER_AGENTS)})
```

### Mullvad IP Rotation

When scraping galleries with many categories (100+), rotate Mullvad's exit relay to avoid IP-based rate limiting:

```bash
mullvad relay set location jp-tky   # Japan Tokyo
mullvad relay set location us-lax   # US LA
mullvad relay set location au-syd   # Australia Sydney
mullvad relay set location gb-lon   # UK London
mullvad relay set location de-fra   # Germany Frankfurt
mullvad relay set location nl-ams   # Netherlands Amsterdam
mullvad relay set location ca-tor   # Canada Toronto
mullvad relay set location sg-sin   # Singapore (original)
```

In code:
```python
MULLVAD_RELAYS = ["sg-sin", "jp-tky", "us-lax", "au-syd", "gb-lon", "de-fra", "nl-ams", "ca-tor"]
_relay_index = 0

def mullvad_rotate_relay() -> str:
    import subprocess, time
    global _relay_index
    relay = MULLVAD_RELAYS[_relay_index % len(MULLVAD_RELAYS)]
    _relay_index += 1
    subprocess.run(["mullvad", "relay", "set", "location", relay], check=True, timeout=30)
    time.sleep(5)  # Wait for reconnection
    return relay
```

Each rotation takes ~3-5 seconds. Cycle every 5-10 categories for galleried lists.

## Reference Files

- [Awwwards scraper architecture](references/awwwards-scraper-architecture.md) — full details of the 108-category scraper built on Crawlee + Playwright
- [Crawlee v1.6 API quirks](references/crawlee-v1.6-api-quirks.md) — import paths, Request objects, timedelta config, closure bug fix, pagination pattern
- [Mullvad IP rotation](references/mullvad-rotation.md) — relay list, rotation pattern, integration with scraper
