# Land-book.com Scraping Pattern

## Site structure

land-book.com is a curated website design gallery. It lists ~80 sites per page. JS-rendered gallery — requires `waitFor` for dynamic content.

## URL format

- Home page: `https://land-book.com/`
- Paginated: `/page/N/`
- Individual entries: `/websites/<id>-<slug>/`

But the external site URLs are only on the main gallery feed page, not individual entry pages.

## Firecrawl approach

Use Firecrawl cloud with 8 second wait for JS render:

```python
data = json.dumps({
    "url": "https://land-book.com/",
    "formats": ["markdown"],
    "waitFor": 8000
})
```

Then extract external site URLs from the markdown output. Site URLs appear as `[Title](https://actual-site.com)` format or as raw `https://sitename.com` in the text.

## Results per scrape

~80 external site URLs per scrape of the main page. No pagination needed for initial batch — the main feed shows the most recent 80 entries.

## Known output path

`/Users/max/Documents/Code/Minimal Gallery Parser/landbook_urls.json`

## Filtered version

`/Users/max/Documents/Code/Minimal Gallery Parser/landbook_filtered.json` — 78 URLs (3 removed as awwwards-known)

## Pitfalls

- **Must use Firecrawl cloud** — never curl directly. land-book.com may rate-limit or block.
- **JS-rendered** — without `waitFor`, you get affiliate links only (framer.link, shopify.pxf.io, try.webflow.com)
- **8 second wait minimum** — 5 seconds may not be enough
- **No fallback list** — if scraping returns empty, report the failure
