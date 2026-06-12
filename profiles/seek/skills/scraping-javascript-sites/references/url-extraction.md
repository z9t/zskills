# URL Extraction Patterns (from JS Gallery Pages)

## The Problem

Galleries like awwwards.com, minimal.gallery, land-book.com present site URLs inside JS-rendered cards. Standard extraction via `a[href]` gets everything — the real gallery sites mixed in with nav links, social media, CDN assets, and template marketplace ads.

## Filtering Pipeline

```
All anchor hrefs
    │
    ▼
normalize_site_url() ── strips www, validates, handles relative URLs
    │
    ▼
_is_skipped_host()   ── removes internal domains, social media, CDNs
    │
    ▼
dedup()              ── by normalized domain
    │
    ▼
Saved to tech/{category}.json
```

## Key Functions

### normalize_site_url(raw: str) -> str | None
- Strips `www.` prefix
- Handles protocol-relative (//) and relative URLs
- Removes ports, authentication (@), trailing dots
- Rejects: mailto:, tel:, #links, empty, whitespace-containing
- Wraps urlparse() in try/except for IPv6 URLs

### _is_skipped_host(url: str) -> bool
Checks host against a blocklist: facebook., twitter., x.com, instagram., linkedin., pinterest., youtube., tiktok., google.com, streamlinehq.com, awwwards.com

### extract_site_origins(hrefs) -> set[str]
Applies normalize_site_url + _is_skipped_host to every href.

## Common Filtering Mistakes

### Not enough filtering
Leaves in social media links, tracking URLs, CDN assets. The result looks like "nav/footer junk" when it's actually a valid gallery page with extra noise.

### Too aggressive filtering
Removes legitimate gallery sites that use subdomains (www.site.com), have unusual TLDs (.design, .agency), or use URL parameters for tracking. The `normalize_site_url` function handles www stripping but won't catch sites with weird URL structures.

### Premature quality dismissal
"But these results look like junk" is a dangerous assumption. Always:
1. Count the filtered URLs
2. Check a sample of them manually
3. Compare against known ground truth (e.g. existing awwwards lists)
4. If the numbers match (e.g. 495 for adobe-xd when the old list had 654), the scraping is working fine — those are real gallery sites

The scraper output from this session: 25,975 URLs across 108 categories, 13,963 unique domains — this was real data from awwwards. The user corrected me twice for dismissing it as "nav/footer junk."

## Multi-Tech Detection

Sites appearing on 2+ awwwards tech lists = known multi-tech. These are perfect test cases for whiffler/rizzfizz:

```python
# From the master dataset builder:
domain_to_techs[domain] = [tech1, tech2, ...]
multi = {d: ts for d, ts in domain_to_techs.items() if len(ts) >= 2}
```

Sites on 10+ tech lists are flagged as promoted/ads (template marketplaces like readymag.com, animaapp.com).
