---
name: scraping-tools
description: Use Firecrawl and scrape.do efficiently — targeted extraction, credit tracking, minimal data pulls. Load when scraping websites for structured data, especially when credits/requests are limited.
---

# Scraping Tools — Efficient Targeted Extraction

## CRITICAL RULE: Never scrape without a proxy

Scraping from this machine exposes the user's IP. Consequences of blacklisting are severe and irreversible.

**ALWAYS use one of:**
1. **Firecrawl cloud** (preferred) — `https://api.firecrawl.dev/v2/scrape`, key in project `.env` as `fc-...`
2. **Mullvad VPN exit node on this machine** — ask the user before enabling
3. **SOCKS tunnel through z9t-hub** — `ssh -D 1080 -N -C z9t-hub` (routes through Mullvad on z9t-hub)

**NEVER:**
- Use `curl` or `urllib` directly against target sites
- Inject fallback/hallucinated data when scraping returns empty
- Assume you know which sites to scrape without checking which proxy is safe
- Merge source datasets from different origins into a single file without asking
- Kill a running scrape/batch process without asking — even if the output looks like junk, the user may want partial results over none

If a site can't be reached via Firecrawl cloud, report the failure. Do not work around it.

## When to use
- Extracting structured data from listing/gallery/catalogue sites
- Any scraping task where API credits are limited (Firecrawl free tier: 1,000/month)
- Need titles, URLs, metadata from paginated listing pages
- Comparing Firecrawl vs scrape.do for a task

## Core principle: one request per listing page, not per item

Never scrape each individual item page when the listing page contains the data you need. Use Firecrawl's JSON extraction with a schema to pull structured data from the listing page in a single request.

**Wrong:** 1 request per website → 23 requests for page 1 of minimal.gallery → 115 credits
**Right:** 1 request for the listing page with targeted JSON extraction → 5 credits

## Firecrawl JSON extraction pattern

```python
import json, urllib.request

with open(".env") as f:
    api_key = f.read().strip()

req = urllib.request.Request(
    "https://api.firecrawl.dev/v1/scrape",
    data=json.dumps({
        "url": "https://example.com/listing-page/",
        "formats": ["json"],
        "jsonOptions": {
            "prompt": "Extract title and URL from each item. Strip referral suffixes.",
            "schema": {
                "type": "object",
                "properties": {
                    "items": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "title": {"type": "string"},
                                "url": {"type": "string"}
                            },
                            "required": ["url"]
                        }
                    }
                }
            }
        },
        "onlyMainContent": True
    }).encode(),
    headers={
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
)

with urllib.request.urlopen(req, timeout=30) as resp:
    data = json.loads(resp.read())
    items = data["data"]["json"]["items"]
    credits_used = data["data"]["metadata"]["creditsUsed"]
```

## Firecrawl cloud API key location

The Firecrawl cloud API key is typically stored in the project's `.env` file as a `fc-...` line. Check these locations:

- `/Users/max/Documents/Code/<project>/.env` — look for a line starting with `fc-`
- `FIRECRAWL_API_KEY` env var in Hermes `.env`
- The MCP config (`config.yaml`) may also have a reference

The key format is `fc-...` (not a standard Bearer token format). It's used with `Authorization: Bearer <key>` in API calls.

**Always check the project .env first** before assuming no key exists.

## Credit tracking

Firecrawl returns `creditsUsed` in the metadata of every scrape response. Typical costs:
- Basic scrape (markdown): 1 credit
- JSON extraction with schema: 5 credits
- Screenshot: 5 credits
- Agent/research: 10+ credits

Track usage with `firecrawl-status` script at `~/.hermes/scripts/firecrawl-status`:
```sh
firecrawl-status              # one-shot display
watch -n 300 firecrawl-status # refresh every 5 min
```

Reads API key from `.env` file (first `fc-` line), `FIRECRAWL_API_KEY` env var, or `hermes config`.

## scrape.do vs Firecrawl — CLI/API comparison (2026-05-25)

Both services offer free tiers. Here's the head-to-head for CLI/API-only usage.

| Dimension | Firecrawl | scrape.do |
|---|---|---|
| **Free tier** | 1,000 credits/month (no CC) | Free-forever account (no CC) |
| **API style** | POST JSON to REST endpoint | `GET /?token=X&url=Y` |
| **Auth** | Bearer token (`fc-...`) | Query param `token=` |
| **Output** | Markdown, HTML, JSON, screenshot | Raw HTML (you parse it) |
| **LLM extraction** | Built-in JSON extraction with schema | Not available — raw HTML only |
| **JS rendering** | Built-in (waitFor + actions) | `render=true` param |
| **Proxies** | auto/enhanced/basic (auto-retry) | datacenter (1cr), residential (10cr), mobile |
| **Credit cost (basic)** | 1 credit for markdown scrape | 1 credit for datacenter proxy |
| **Credit cost (JSON)** | 5 credits for schema extraction | N/A (no LLM extraction) |
| **Credit cost (JS)** | 1 credit + waitFor | 5 credits (render=true) |
| **Credit cost (residential)** | Up to 5 credits (enhanced proxy) | 10 credits (super=true) |
| **Credit cost (resid + JS)** | Same as enhanced (5cr) | 25 credits (super + render) |
| **Fail cost** | Charged even on failure? | Charged only on success (2xx/400/404/410) |
| **Credit headers** | `creditsUsed` in response body | `Scrape.do-Request-Cost` + `Scrape.do-Remaining-Credits` |
| **Usage API** | MCP server status endpoints | Response headers only |
| **Search** | `POST /v2/search` (built-in) | N/A (scrape only) |
| **Batch** | `POST /v2/batch-scrape` | Async API (30% concurrency pool) |
| **Map (sitemap)** | `POST /v2/map` | N/A |
| **Per-domain pricing** | N/A (same for all) | Yes — some domains cost 25–200cr |
| **Concurrency** | High (plan-dependent) | Free: 5 concurrent, Async: 2 |
| **API key location** | `~/.env` or project `.env` | Dashboard / env var |
| **API endpoint** | `https://api.firecrawl.dev/v2/scrape` | `https://api.scrape.do/` |

### When to use which

**Pick Firecrawl when:**
- You need structured JSON from a page (LLM extraction with schema)
- You need search capability (web search → results in one call)
- You need crawl/map/sitemap discovery
- You have complex extraction with prompts
- Credit budget is flexible (1,000 free/mo)

**Pick scrape.do when:**
- You just need raw HTML from JS-heavy pages (cheaper JS rendering: 5cr vs Firecrawl's enhanced 5cr ≈ equal)
- Target sites have aggressive anti-bot (scrape.do's residential/mobile + per-domain profiles)
- You need per-domain cost optimization (only pay for what's needed)
- You want charge-on-success billing (no waste on failures)
- You need a simpler GET-based API

**Verdict for CLI/API-only:** If you need structured data → **Firecrawl**. If you need raw HTML bypassing anti-bot → **scrape.do**. They complement each other — Firecrawl for extraction, scrape.do for access.

### API examples

Both are documented with live examples on z9t-hub:

| Service | Docs path |
|---|---|
| Firecrawl | `~/know/fleet/services/firecrawl/` |
| scrape.do | `~/know/fleet/services/scrapedo/` |

## XPath targeting

When you know the page structure, describe the target section in the extraction prompt. Firecrawl's LLM extraction understands XPath-like descriptions:

> "Extract from /html/body/div[4]/section[3]/div[*]/div/a structure — each div is a gallery item, grab the href from the <a> tag and the text from the <h2>"

This narrows the extraction scope and improves accuracy.

## Local documentation (fleet services)

Full docs for both Firecrawl and Scrape.do have been downloaded and indexed on z9t-hub at:

```
/home/z9t-hub/know/fleet/services/firecrawl/
  01-introduction.md  02-mcp-server.md  03-api-scrape.md
  04-api-crawl.md     05-api-map.md     06-api-search.md
  07-api-batch-scrape.md  08-advanced-scraping.md

/home/z9t-hub/know/fleet/services/scrapedo/
  01-getting-started.md  02-api-parameters.md  03-proxy-settings.md
  04-async-api.md        05-request-costs.md   06-headless-browser.md
```

These are searchable via qmd on z9t-hub (BM25 keyword search; no vector embeddings due to GPU constraints). SSH to z9t-hub and use `qmd search "query" --collection fleet-services` to look things up without hitting the live API.

## OpenViking embedding reference

See `references/openviking-embedding-providers.md` for provider configs, supported provider list, and Docker setup notes for the OpenViking v0.3.17 server on z9t-hub.

## Playwright direct scraping (fallback for JS-heavy sites)

When Firecrawl can't extract gallery items from JS-heavy SPAs (awwwards, land-book.com), use Playwright directly through the SOCKS proxy tunnel.

**Architecture:** `local script → SOCKS5 → z9t-hub SSH tunnel → Mullvad VPN → target site`

```python
# Prerequisites: SOCKS tunnel to z9t-hub
# ssh -D 1080 -N -C z9t-hub (run in background terminal)

import asyncio
from playwright.async_api import async_playwright

PROXY = {"server": "socks5://127.0.0.1:1080"}

async def scrape_gallery_page(browser, url):
    ctx = await browser.new_context(proxy=PROXY)
    page = await ctx.new_page()
    await page.goto(url, wait_until="networkidle", timeout=30000)
    await page.wait_for_timeout(3000)
    links = await page.eval_on_selector_all("a[href]", "els => els.map(el => el.href)")
    await ctx.close()
    return links
```

See `references/playwright-socks-proxy-pattern.md` for full script with pagination, file output, and category iteration.

**Key differences from Firecrawl:**
- Playwright renders full JS — catches gallery items Firecrawl misses
- Slower (seconds per page vs milliseconds)
- Requires the SOCKS tunnel to be running: `ssh -D 1080 -N -C z9t-hub`
- Each category has pagination: `?page=1`, `?page=2` — iterate until no new sites

**Never use Playwright without the SOCKS proxy active.** The tunnel routes through z9t-hub's Mullvad. Direct IP exposure risks blacklisting.

## JS-rendered gallery/listing scraping (Firecrawl)

JS-heavy gallery sites (land-book.com, awwwards) load content dynamically. Strategies:

1. **Firecrawl map** — `POST /v2/map` discovers indexed URLs without scraping full pages. Good for sitemap-level discovery.
2. **Firecrawl scrape with waitFor** — use `waitFor: 5000-8000` ms to let JS render before extraction. More reliable than instant scrape for SPAs.
3. **Actions pipeline** — use `actions: [{"type": "wait", "milliseconds": 5000}]` to ensure full render.

Pattern for JS galleries:
```python
data = json.dumps({
    "url": "https://gallery-site.com",
    "formats": ["markdown"],
    "waitFor": 8000,
    "actions": [{"type": "wait", "milliseconds": 8000}]
}).encode()
```

## Labeled test datasets

When evaluating tool accuracy, use known-tech sites as ground truth. The awwwards-tech-lists directory contains curated lists of sites tagged with the specific technology they use:

- `/Users/max/Documents/Code/Minimal Gallery Parser/awwards-tech-lists/` — 108 tech categories scraped from awwwards (Crawlee + Playwright)
- `/Users/max/Documents/Code/Minimal Gallery Parser/awwards_labeled_master.json` — combined labeled dataset (13,963 domains, 6,899 multi-tech)
- `/Users/max/Documents/Code/Minimal Gallery Parser/awwards-tech-lists/scraped/<tech>.json` — per-category files
- z9t-hub `~/know/fleet/data/site_eval.db` — SQLite database with all sites, source attribution, ad flagging, and scan status columns

See `references/awwards-category-list.md` for the full category list, tech-only filter, pagination pattern, and per-category file format.

See `references/awwards-labeled-dataset.md` for dataset format, whiffler accuracy testing, and gallery test filtering patterns.
See `references/awwards-scraper-pattern.md` for the paginated awwwards category scraper script, category list, and filter logic.

**CRITICAL — keep source lists separate.** When processing gallery URLs from different sources (minimal.gallery, land-book.com), do not merge them into a single file. Save each source's filtered URLs to its own file (`gallery_filtered.json`, `landbook_filtered.json`) so the user can trace each URL back to its origin.

These let you test whiffler/rizzfizz detection accuracy: run the tool against known-tech sites and verify it detects the expected technology.

For finding multi-tech sites (sites on 2+ lists = known multi-tech ground truth), see `references/awwards-cross-reference.md`.

For filtering gallery URL lists to remove awwwards-known sites (so they serve as blind test sets), see `references/gallery-awwwards-filtering.md`.

## Multi-tool eval pipeline

For thorough site analysis, combine tools:
1. **whiffler** — tech fingerprinting: `node /Users/max/Documents/Code/whiffler/src/cli/whiffler.js --json <url>`
2. **designlang** — design language extraction: `npx designlang <url> --out <dir>`
3. **domain-intel** — passive OSINT: `python3 /Users/max/.hermes/skills/research/domain-intel/scripts/domain_intel.py dns <domain>`
4. **rizzfizz tech-scan** — wraps whiffler output: `cd ~/Code/rizzfizz && node bin/cli.js tech-scan --url <url>`

## JS-Rendered Gallery Sites

For JS-heavy gallery sites (land-book.com, awwwards), the gallery items load dynamically and Firecrawl markdown scraping catches nav/footer links instead of actual listings. Strategies ranked by reliability:

1. **Official list downloads (best)** — awwwards.com provides downloadable tech-category txt files. These contain thousands of real gallery sites. Always prefer these over scraping the site.
2. **Firecrawl map** — `POST /v2/map` discovers indexed URLs of the gallery itself (not the external sites listed within it). Good for understanding the site's URL structure.
3. **Firecrawl scrape with waitFor** — `waitFor: 8000` helps sometimes but still may fail to extract gallery items from heavy JS SPAs.

**Key lesson from awwwards:** The original txt files (GSAP: 4,134 sites, anime-js: 78, etc.) are the real ground-truth data. Firecrawl scraping of the same awwwards category pages returns ~10-15 junk domains per category (nav links, social media icons, footer content). Do not rely on scraping for awwwards — the official lists are the source of truth.

## Existing project architecture

Rather than building a new scraper from scratch, use **200ok** (`/Users/max/Documents/Code/200ok/`) which has crawlee 1.6.3 + playwright + proxy support already wired:

- `uv sync --extra browser` to install browser deps
- `uv run --extra browser python3 ...` to run scripts
- Modules at `src/ok200/` — add a new module for each scraping target
- Proxy via `ALL_PROXY=socks5://127.0.0.1:1080` env var pointing at z9t-hub SSH tunnel

SOCKS tunnel to z9t-hub: `ssh -D 1080 -N -C z9t-hub` (runs in background). Traffic routes through z9t-hub's Mullvad VPN. **Killing the tunnel = losing SSH access if Mullvad was blocking Tailscale.**

**Never build a new scraper from scratch when 200ok already has the infrastructure.** Look at 200ok's `src/` structure first. Add a module there with `run_all()` and wire it into `cli.py`.

## Pitfalls

### Credibility & Process

- **DO NOT speak with certainty about unverified claims.** Never state "X does not have Y" or "X is broken" based on a partial check. Say "I checked X and found Z" — report what you found, not what you conclude. Let the user decide what it means. The user has corrected this multiple times. It is their #1 pet peeve.
- **NEVER kill background processes without asking.** This is the most destructive action you can take. If a scrape or eval is running and the output looks bad, bad data, or like junk — **ask the user before killing it**. They may want low-quality partial results over no results. Killing prematurely discards work already done, wastes tokens already spent, and forces a re-run from scratch. The ONLY exception is an obvious unrecoverable error (infinite loop, personal data leak), and even then announce before killing. This was corrected twice in one session — the user wanted the scraper to keep running despite getting only nav links.
- **NEVER inject fallback/fake data.** If scraping returns empty results, report the failure. Do not make up a fallback list of URLs, sites, or data. The user would rather see 0 results than fabricated data that wastes their time.
- **NEVER merge source datasets without asking.** Gallery URLs from different sources (minimal.gallery, land-book.com, awwwards) belong in separate files. The user needs to trace each URL back to its origin. Save as `gallery_filtered.json`, `landbook_filtered.json` etc. — never a combined file without explicit approval.
- **Communicate what you're about to do before doing it.** The user has explicitly asked for this. If you're about to start a scrape, install something, or change config, say what you're about to do first.
- **When asked a question about state, check the actual state — don't assume.** "I don't know, let me check" is always better than stating something as fact.

### Proxy & Security

- **ALWAYS use a proxy for direct scraping.** Firecrawl cloud first. Mullvad on this machine is an option but ask first. SOCKS tunnel through z9t-hub (`ssh -D 1080 -N -C z9t-hub`) routes through Mullvad there.
- **SOCKS tunnel management:** The SOCKS tunnel (`ssh -D 1080 -N -C z9t-hub`) and SSH to z9t-hub share the same connection. If Mullvad is active on this machine, it can block Tailscale — meaning killing the tunnel also kills your ability to SSH back in. The only way back is the z9t-hub console.
- **Firecrawl cloud API key is often in project .env files** — check `/Users/max/Documents/Code/<project>/.env` for `fc-...` lines before assuming none exist.
- **Firecrawl MCP can point at dead self-hosted** — if `mcp test firecrawl` fails, check `config.yaml` for `FIRECRAWL_API_URL`. Either fix self-hosted or switch to cloud `https://api.firecrawl.dev`.

### Tool-Specific

- **Awwwards official list downloads beat JS scraping every time.** The awwwards downloadable category txt files are the source of truth (GSAP: 4,134 sites). Firecrawl scraping of the same category pages returns 10-15 junk domains (nav/footer links). Never rely on scraping for awwwards.
- **Crawlee v1.6 API differences from docs:** Use `from crawlee.crawlers import PlaywrightCrawler` (not `crawlee.playwright_crawler`). Use `from crawlee import Request` with `Request.from_url(url, user_data={})`. Timeouts use `timedelta(seconds=N)`. Requests are `Request` objects, not dicts. These differ from online examples.
- **Credits burn fast on JSON extraction** — 5 credits per page. Budget accordingly against 1,000/month free tier
- **Referral URL suffixes** — strip `?ref=...` from extracted URLs before saving.
- **Don't scrape individual item pages when listing page has the data** — single biggest credit waste.
- **Awwwards has 103 tech categories** — full list at `awwards-tech-lists/technologies-list-awwards.txt`. Ground-truth dataset for tech detection accuracy testing.

## Full-Page Screenshot Capture

Absorbed from the now-archived `full-page-screenshots` skill. Headless full-page screenshot tool built with Playwright.

### CLI Usage
```bash
~/.hermes/scripts/screenshot.py https://example.com --out ~/Desktop
~/.hermes/scripts/screenshot.py urls.txt --out ~/Desktop/screenshots  # batch
```

### Python Import
```python
from screenshot import fullpage_screenshot
meta = await fullpage_screenshot(url="https://example.com", out_dir="/tmp/screenshots")
```

### Architecture
- Navigation: `wait_until="load"` + best-effort 5s `networkidle` settle
- Screenshot: native Playwright `full_page=True` with 120s timeout
- Retry: if networkidle times out, retry with `wait_until='load'` and 60s timeout
- Browser: `--no-sandbox --disable-setuid-sandbox` (no `--disable-gpu` on macOS arm64)
- Requires: Python 3.11, playwright, Chromium
- **NEVER merge source datasets without asking.** Gallery URLs from different sources (minimal.gallery, land-book.com, awwwards) belong in separate files. The user needs to trace each URL back to its origin. Save as `gallery_filtered.json`, `landbook_filtered.json` etc. — never a single `combined_test_set.json` without explicit approval.
- **Official list downloads beat JS scraping every time.** For awwwards, the downloadable technology category txt files are the only reliable source. Firecrawl scraping of the same categories returns nav/footer noise.
- **NO FALLBACK DATA** — if scraping returns empty or few results, report the failure honestly. Do not inject fallback lists of URLs, sites, or data. The user would rather see 0 results than fabricated data that wastes their time.
- **Firecrawl cloud API key is often in project .env files** — check `/Users/max/Documents/Code/<project>/.env` for `fc-...` lines before assuming none exist.
- **Firecrawl MCP can point at dead self-hosted** — if `mcp test firecrawl` fails, check `config.yaml` for `FIRECRAWL_API_URL`. Either fix self-hosted or switch to cloud `https://api.firecrawl.dev`.
- **Awwwards has 103 tech categories** — full list at `awwards-tech-lists/technologies-list-awwards.txt`. Ground-truth dataset for tech detection accuracy testing.
