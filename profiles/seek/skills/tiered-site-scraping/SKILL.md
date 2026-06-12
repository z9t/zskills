---
name: tiered-site-scraping
description: "Architecture for the next phase: scraping individual sites (not just listing pages) for structured data. Tiered escalation from fast/cheap to expensive/deep. Called from the site_eval.db pipeline when ready."
---

# Tiered Site Scraping Architecture

After collecting URLs from awwwards, minimal.gallery, and land-book.com, the next phase is scraping each site for structured data. This requires a tiered approach to handle the enormous variety in site architectures.

## The Tiered Pipeline

Each site progresses through escalating levels of effort. Stop at the first tier that succeeds.

### Tier 0: Liveness Check (masscan)

Quick TCP scan to check if the site is up.

```bash
# Single site check
curl -sI --connect-timeout 5 https://example.com | head -1
```

Output: 200/30x/40x/50x or timeout. Skip dead/redirected sites early.

### Tier 1: Headers + Metadata (cheapest)

Fetch HTTP headers, meta tags, favicon, robots.txt, sitemap.xml. No page content.

```python
import requests
resp = requests.head(url, timeout=10)
# Content-Type, Server, X-Powered-By, cookies, CSP headers
```

Output: tech hints from headers, content type, size estimate.

### Tier 2: Static HTML (no JS rendering)

One GET request, parse the raw HTML. Works for server-rendered sites, blogs, most informational pages.

```python
resp = requests.get(url, timeout=15)
# Parse with BeautifulSoup or lxml
# Extract: title, meta description, h1-h6, all text, all links, structured data (JSON-LD, microdata)
```

**Filters:**
- Skip video files (>10MB or video content-type)
- Skip image-only pages
- Skip ad/tracker iframes
- Skip social media embeds

### Tier 3: Playwright (JS rendered)

For SPAs and JS-heavy sites. Full page render, wait for network idle, extract after JS executes.

```python
await page.goto(url, wait_until="networkidle", timeout=30000)
await page.wait_for_timeout(2000)
content = await page.content()
# Also: full-page screenshot, meta extraction
```

### Tier 4: Interactive (click around)

For sites with modals, load-more buttons, tabbed content. Scripted interactions.

```python
# Click "Load more" until all content loaded
# Click through tabs/sections
# Handle cookie consent banners
# Scroll to bottom for infinite scroll
```

### Tier 5: LLM-assisted parsing (mia-ollama)

When standard extraction fails to find structured data, the **mia** profile (mia-ollama on this Mac, runs via Ollama — no API keys) tries to:
- Classify the site type (portfolio, ecommerce, blog, SaaS, agency)
- Identify content sections (hero, about, contact, services)
- Design parser variants tailored to the site's structure
- Extract structured data from the rendered content

**Note:** z9t-hub CANNOT run local LLMs (NVIDIA GT 750M GPU, 2GB VRAM, OOM issues). All Ollama-based inference runs on this Mac. Use `miaup` to update Ollama models, `miamod` to switch models.

### Tier 6: Full model escalation

If LLM-assisted fails, send to minimax/deep-reasoner for deeper analysis. Track which sites fall through so we can build better parsers.

### Tier 7: Human review

Last resort. Flag for human inspection. Only the most stubborn sites reach here.

## Bucket-Based Parsing

Most sites fall into a few structural patterns:

- **Portfolio/agency**: hero section, work samples, about, contact
- **Ecommerce**: product grid, product page, cart, checkout
- **Blog/news**: article list, single article, categories
- **SaaS/landing**: feature sections, pricing, testimonials, CTA
- **Single page**: everything on one scrollable page

Each bucket has its own extraction strategy. Start with the most common bucket, fall back to generic extraction.

## Do's and Don'ts

### Do
- ✅ Exit early — if Tier 0/1 fails, don't waste resources on Tier 3-6
- ✅ Bucket sites by structure, not by domain
- ✅ Save partial results at every tier
- ✅ Playwright screenshot at Tier 3 (full-page, for later motion detection)
- ✅ Track which tier each site succeeded at

### Don't
- ❌ Don't download videos, large images, or heavy assets
- ❌ Don't follow every link — stay on the main page initially
- ❌ Don't get stuck on one site — timeout per tier is essential
- ❌ Don't hammer the same domain — respect robots.txt and rate limits
- ❌ Don't use masscan without Mullvad or IP protection

## Reference

- `references/scraper-audit-report.md` — comparison of the four scraper projects (200ok, MetaSeek, receiverer, o0k) against this tiered model

## Integration with site_eval.db

Each site in the DB has columns for tracking tier progress:
- `tier_0_done`, `tier_1_done`, ..., `tier_6_done`
- `tier_result` — JSON blob with extracted data
- `screenshot_path` — full-page screenshot
- `motion_detected` — whether animation was found

## Motion Detection

When taking screenshots at Tier 3, also check for:
- CSS animations/infinity animations
- Canvas/WebGL usage
- Video elements
- Scroll-triggered animations
- Page transitions

This can be done client-side via Playwright:
```python
has_animations = await page.evaluate("""
    document.querySelectorAll('*').length > 0 &&
    (document.querySelector('canvas, video, [style*=\"animation\"], [style*=\"transition\"]') !== null)
""")
```

## Daily research pipeline integration

The daily research cron (`research-daily-session-scan`, 2AM daily) populates an
inbox on z9t-hub. Research findings flow to knowledge distillation downstream.

### Inbox structure (flat, dated filenames)

Files land in `~/know/fleet/inbox/` on z9t-hub. **Flat structure — no nested
folders.** Filenames carry the date:

- `papers_YYYY-MM-DD.md` — arXiv papers relevant to today's work
- `books_YYYY-MM-DD.md` — reference books from Anna's Archive
- `github_YYYY-MM-DD.md` — GitHub repos worth reviewing
- `daily_YYYY-MM-DD.md` — short daily research report

No subdirectories per date, per source, or per category. The date in the
filename is sufficient for downstream workers to know what's new.

### Downstream pipeline

| Worker | Frequency | Action |
|--------|-----------|--------|
| noel-knowall | daily | Reviews papers/books inbox, writes relevance report |
| zarchitect | daily | Reviews github inbox, classifies repos (adopt/borrow/skip) |
| zsoop | weekly | Distills findings into NotebookLM notebooks |

### Research cron prompt

The research profile is instructed to:
1. Read today's central session files (`~/.hermes/sessions/session_$(date +%Y%m%d)*.json`)
2. Identify topics, projects, areas discussed
3. If sessions are thin: cast wider — older sessions, state.db, knowledge gaps
4. For each topic: search arXiv, Anna's Archive, GitHub
5. Place results in the flat inbox with dated filenames

## Post-Scrape Enrichment

After scraping, two enrichment phases apply. References in this skill:

- **`references/categorization-strategy.md`** — mechanistic keyword-bucket industry classification (no AI)
- **`references/localization-strategy.md`** — IP geolocation, CDN detection, DNS clues, linguistic localization

| Profile | Where | Tier | Responsibility |
|---------|-------|------|----------------|
| builder / zbuild | local / z9t-hub | 0-2 | Implementation of tiered scraper pipeline |
| mia (mia-ollama) | local (this Mac) | 5 | Night-runner Ollama classification, stubborn-site parsing |
| seek | local (this Mac) | all | Architecture, design, code review |
| zscout | z9t-hub | Spec | Design spec for each tier |
| zqa | z9t-hub | Verify | Verify tier implementation works |
| noel | z9t-hub | Approve | Approve spec before build |
| zsoop | z9t-hub | Sign-off | Final sign-off on tier deployment |

**Cost Budgeting**

| Tier | Cost | Sites/hour (est) |
|------|------|------------------|
| 0 | near-zero | millions |
| 1 | near-zero | thousands |
| 2 | low | hundreds |
| 3 | moderate | 50-100 |
| 4 | high | 10-20 |
| 5-6 | expensive | 1-5 |

Spend 90% of budget on Tiers 0-2. Only escalate the promising ones.
