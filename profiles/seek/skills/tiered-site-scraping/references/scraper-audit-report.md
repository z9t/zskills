# Scraper Architecture Audit — Tiered Model Comparison

This is a summary of the four scraper projects audited on 2026-05-24.
Full report at `~/know/hermes-ref/scraper-audit-report.md`.

## The Four Projects

| Project | Core Tech | Focus |
|---------|-----------|-------|
| **200ok** | Crawlee + Playwright + Common Crawl | AU web intelligence (most mature, actively developed) |
| **MetaSeek** | aiohttp + Playwright + MongoDB + Redis | Mass AU domain scraper (research phase, strong architecture) |
| **receiverer** | Scrapy + FastAPI + Wappalyzer | API-based URL receiver (early scaffold, Dockerized) |
| **o0k** | Python stdlib | Offline domain-wall source pack (not a scraper) |

## Tier Coverage

| Tier | 200ok | MetaSeek | receiverer |
|------|-------|----------|------------|
| 0 (liveness) | ❌ | Planned (masscan) | ❌ |
| 1 (headers) | httpx planned | aiohttp ✅ | ❌ |
| 2 (static HTML) | Scrapy planned | aiohttp + BS4 ✅ | Scrapy scaffold |
| 3 (Playwright) | Crawlee ✅ | Optional ✅ | ❌ |
| 4+ (interactive, LLM) | ❌ | ❌ | ❌ |

## Key Findings

- **200ok** is the right foundation — has tiered philosophy documented. Just needs implementation.
- **MetaSeek** has the best infra design (proxy rotation, rate limiting, bloom filters). Worth porting concepts.
- **receiverer** has Docker + Elasticsearch + Wappalyzer (Whiffler-compatible). Good for the server side.
- **Whiffler = Wappalyzer** — same tech detection engine, don't run both.
- **200ok's awwwards scraper** is the only actually-operational scraper. Lives at `src/ok200/awwwards.py`.
