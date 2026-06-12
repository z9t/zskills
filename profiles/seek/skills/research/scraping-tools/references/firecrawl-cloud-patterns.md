# Firecrawl Cloud API Patterns

## Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `https://api.firecrawl.dev/v2/scrape` | POST | Scrape single URL |
| `https://api.firecrawl.dev/v2/map` | POST | Discover URLs on a site |
| `https://api.firecrawl.dev/v2/crawl` | POST | Start a crawl job |
| `https://api.firecrawl.dev/v2/crawl/<id>` | GET | Check crawl status |

## Auth

Header: `Authorization: Bearer <fc-...>`
Content-Type: `application/json`

Key is found in project `.env` files as a `fc-...` line. NOT in the Hermes main `.env`.

## Scraping JS-rendered gallery sites (land-book.com, awwwards)

These sites load content dynamically. Use `waitFor` to let JS render:

```python
data = json.dumps({
    "url": "https://land-book.com/",
    "formats": ["markdown"],
    "waitFor": 8000,  # ms to wait for JS render
    "actions": [{"type": "wait", "milliseconds": 8000}]
}).encode()
```

## URL extraction from gallery content

After scraping, extract external site URLs with regex:

```python
for m in re.finditer(r'https?://[^\s"\'<>\)]+', markdown):
    url = m.group(0).rstrip('/.,)')
    parsed = urllib.parse.urlparse(url)
    domain = parsed.netloc.split(':')[0]
    if domain in skip_domains: continue
    if any(ext in url for ext in image_extensions): continue
    urls.add(f"https://{domain}")
```

Also check markdown link syntax `[Title](url)`:

```python
for m in re.finditer(r'\[([^\]]+)\]\(https?://([^/)]+)\)', markdown):
    domain = m.group(2).split('/')[0]
```

## Handling gallery pagination

Gallery sites often have `/page/N/` URLs. Scrape pages until you get no results:

```python
for page in range(1, 11):
    url = f"https://gallery.com/page/{page}/"
    result = firecrawl_scrape(url)
    urls = extract_urls(result)
    if not urls: break
```

## Filtering out known-tech sites for clean test sets

When building a test set of unknown gallery sites, filter against the awwwards labeled dataset:

```python
awwards_domains = {domain(u) for u in awwards_urls}
test_urls = [u for u in gallery_urls if domain(u) not in awwards_domains]
```

See `references/awwards-labeled-dataset.md` for the dataset format.

## Common pitfalls

- **waitFor is critical for JS SPAs** — 5-8 seconds. Without it, you only get the loading shell.
- **Self-hosted Firecrawl may be down** — check config. Fall back to `https://api.firecrawl.dev`.
- **Don't use MCP if connection refused** — use the cloud API directly with urllib instead.
- **No fallback data** — if scraping returns empty, report the failure. Do not inject fake URLs.
- **Credit monitoring** — Firecrawl returns `creditsUsed` in metadata. Track against 1,000/month free tier.
- **No direct curl** — always proxy through Firecrawl cloud. Direct hits expose the IP.
