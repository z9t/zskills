# Crawlee v1.6 + Playwright Scraping Pattern (200ok project)

The 200ok project (`/Users/max/Documents/Code/200ok/`) has crawlee 1.6.3 installed with Playwright support. This is the preferred foundation for JS-heavy site scraping.

## Installation

```bash
cd /Users/max/Documents/Code/200ok
uv sync --extra browser  # installs crawlee + playwright
```

## API Differences from Online Docs

Crawlee v1.6 uses different import paths and object types than many online examples:

### Imports

```python
# CORRECT (v1.6):
from crawlee.crawlers import PlaywrightCrawler
from crawlee import Request
from datetime import timedelta

# WRONG (old docs):
from crawlee.playwright_crawler import PlaywrightCrawler  # ModuleNotFoundError
from crawlee.requests import Request  # ModuleNotFoundError
```

### Request Objects

```python
# CORRECT:
r = Request.from_url("https://example.com", user_data={"key": "value"})
await crawler.run([r])
await context.add_requests([r])

# WRONG:
crawler.run([{"url": "...", "user_data": {...}}])  # ValueError: Invalid request type: <class 'dict'>
```

### Timeout Values

```python
# CORRECT:
PlaywrightCrawler(request_handler_timeout=timedelta(seconds=60))

# WRONG:
PlaywrightCrawler(request_handler_timeout=60)  # TypeError: '>' not supported between timedelta and int
```

### Router Registration

The router handler must be registered BEFORE calling `crawler.run()`. Use the decorator pattern:

```python
c = PlaywrightCrawler(...)

@c.router.default_handler
async def handler(context):
    page = context.page
    # your logic here
    await context.add_requests([next_request])

await c.run([initial_request])
```

## Running with SOCKS Proxy

```bash
# Terminal 1: SOCKS tunnel to z9t-hub (routes through Mullvad)
ssh -D 1080 -N -C z9t-hub

# Terminal 2: Run the scraper
cd /Users/max/Documents/Code/200ok
ALL_PROXY=socks5://127.0.0.1:1080 uv run --extra browser python3 -c "
import asyncio
from ok200.awwwards import run_all
asyncio.run(run_all())
"
```

## Project Integration

Add new modules under `src/ok200/`. Wire CLI commands into `src/ok200/cli.py`:

```python
from ok200.awwwards import run_all
import asyncio
ap = subparsers.add_parser("awwwards", help="Description")
ap.set_defaults(fn=lambda args: asyncio.run(run_all()))
```

## Pitfalls

- Kill switch: killing the SOCKS tunnel + having Mullvad active = losing SSH to z9t-hub
- First scrape of a new category often gets a 404 (some category slugs don't have pages) — that's normal
- Each category has pagination via `?page=N` — iterate until 0 new sites found
- Expected speed: ~4 requests/minute (each request opens a full browser context)
