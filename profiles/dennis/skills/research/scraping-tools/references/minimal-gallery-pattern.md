# Minimal Gallery Parser Pattern

URL: https://minimal.gallery/
Structure: WordPress gallery, ~24 items per page, paginated (/page/2/, /page/3/, ...)

## XPath target
```
/html/body/div[4]/section[3]/div[*]/div/a[1]
```
Each `div` under `section[3]` is a gallery item. Extract:
- `<a>` href → strip `/?ref=minimal.gallery` suffix → clean URL
- `<h2>` text → title
- `<img>` src → thumbnail

Firecrawl's JSON extraction returns the actual live site URLs (e.g. `https://obys.agency`) rather than the gallery internal URLs — no need to resolve redirects.

## One-request approach
Single Firecrawl scrape with JSON format per gallery page:
- Cost: 5 credits per page
- Output: ~23 structured items (title + URL)
- With ~20 pages: ~100 credits total

## Skip filters
Items to exclude from extraction:
- `/page/` — pagination links
- `/tag/` — tag archives
- `/wp-` — WordPress internals
- `/legal`, `/about`, `/sponsor`, `/submit`, `/templates`, `/tools` — static pages
- `#` — anchor links

## Key files
- Parser: `/Users/max/Documents/Code/Minimal Gallery Parser/parse_minimal_gallery.py`
- Output: `/Users/max/Documents/Code/Minimal Gallery Parser/minimal_gallery_sites.json`
- API key: `.env` in same folder (first line, raw key)