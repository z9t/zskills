---
name: scraping-tools
description: Use Firecrawl and scrape.do efficiently — targeted extraction, credit tracking, minimal data pulls. Load when scraping websites for structured data, especially when credits/requests are limited.
---

# Scraping Tools — Efficient Targeted Extraction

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

## scrape.do comparison

scrape.do is an alternative scraping API. Key differences:
- scrape.do: proxy-based, good for JS-rendered pages, simpler API
- Firecrawl: LLM-powered extraction, better for structured data, higher credit cost

For listing/gallery pages where you need structured data: Firecrawl JSON extraction.
For simple HTML fetch of JS-heavy pages: scrape.do may be cheaper/faster.

## XPath targeting

When you know the page structure, describe the target section in the extraction prompt. Firecrawl's LLM extraction understands XPath-like descriptions:

> "Extract from /html/body/div[4]/section[3]/div[*]/div/a structure — each div is a gallery item, grab the href from the <a> tag and the text from the <h2>"

This narrows the extraction scope and improves accuracy.

## Pitfalls

- **Self-hosted Firecrawl may be down** — check `FIRECRAWL_API_URL`; default to cloud `https://api.firecrawl.dev` 
- **MCP firecrawl tools may point at self-hosted** — if connection refused, use cloud API directly with urllib
- **Credits burn fast on JSON extraction** — 5 credits per page. Budget accordingly against 1,000/month free tier
- **Referral URL suffixes** — strip `?ref=...` from extracted URLs before saving
- **Don't scrape individual item pages when listing page has the data** — single biggest credit waste
