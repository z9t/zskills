# Crawlee v1.6 API Quirks

Discovered while building the awwwards tech category scraper. These are specific to Crawlee v1.6.3 (Python).

## Import Paths

| What | Correct import | Wrong import |
|------|----------------|--------------|
| PlaywrightCrawler | `from crawlee.crawlers import PlaywrightCrawler` | `from crawlee.playwright_crawler import PlaywrightCrawler` (doesn't exist) |
| Request | `from crawlee import Request` | `from crawlee.requests import Request` (doesn't exist) |
| ProxyConfiguration | `from crawlee.proxy_configuration import ProxyConfiguration` | |

## Request Objects

Crawlee v1.6 requires `Request` objects, not dicts:

```python
from crawlee import Request

# Correct:
request = Request.from_url(
    "https://www.awwwards.com/websites/react/",
    user_data={"tech": "react", "page": 1}
)

# Wrong:
request = {"url": "https://...", "user_data": {"tech": "react"}}
```

## Timeout Configuration

`request_handler_timeout` requires a `timedelta` object, not an int:

```python
from datetime import timedelta

# Correct:
PlaywrightCrawler(
    request_handler_timeout=timedelta(seconds=60),
    max_requests_per_crawl=200,
    headless=True,
)

# Wrong:
PlaywrightCrawler(
    request_handler_timeout=60,  # TypeError: '>' between timedelta and int
)
```

## Statistics Access

After a run, access failed request count via the statistics object, not the crawler:

```python
# Correct:
failures = crawler.statistics.state.requests_failed

# Wrong:
failures = crawler.run_result.requests_failed  # AttributeError: no 'run_result'
```

## Handler Closure Bug

When defining handlers inside a loop, the `cat` variable must be captured by value using a default argument:

```python
# Correct — captures `cat` by value at definition time:
@crawler.router.default_handler
async def handler(context, cat=cat):
    ...

# Wrong — captures `cat` by reference, all handlers use the last value:
@crawler.router.default_handler
async def handler(context):
    # uses outer `cat` which has changed by the time this runs
    ...
```

## User-Agent in Playwright

Set user agent in the handler via page headers, not in the crawler constructor:

```python
async def handler(context):
    await page.set_extra_http_headers({"User-Agent": random.choice(USER_AGENTS)})
```

There's no built-in UA rotation in Crawlee. You must implement it yourself per-page.

## Pagination Pattern

The 404 at end-of-pagination is handled by Crawlee as a failed request, not a graceful stop. This means:
- Every category's last page counts as a "failed" request
- The crawler retries the failed 404 page 2-3 times before giving up
- This adds ~5-10 seconds per category at the end
- Don't use failed-request counts for Mullvad relay rotation — 404s are expected, not real failures

The cleanest pattern: keep paginating until 3 consecutive pages return 0 new URLs, or until Crawlee hits the 404 and stops.

```python
empty_pages = context.request.user_data.get("empty_pages", 0)
if not new_urls:
    empty_pages += 1
else:
    empty_pages = 0

if page_num < config.max_pages and empty_pages < 3:
    await context.add_requests([Request.from_url(next_url, user_data={"empty_pages": empty_pages})])
```
