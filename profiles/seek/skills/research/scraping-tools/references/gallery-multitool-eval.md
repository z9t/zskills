# Multi-Tool Gallery Site Eval Pipeline

## Purpose

Evaluate unknown gallery websites (from minimal.gallery, land-book.com, awwwards) across multiple tools to build a comprehensive tech profile per site.

## Tools

| Tool | What it detects | Command |
|------|----------------|---------|
| whiffler | Frontend tech stack | `node whiffler/src/cli/whiffler.js --json <url>` |
| designlang | Design language, colors, fonts | `npx designlang <url> --out <dir>` |
| domain-intel | DNS, SSL, WHOIS, subdomains | `python3 domain_intel.py dns <domain>` |
| rizzfizz tech-scan | Wraps whiffler output | `cd ~/Code/rizzfizz && node bin/cli.js tech-scan --url <url>` |

## Pipeline order

1. Get gallery URLs (via Firecrawl cloud only — never curl)
2. Filter out awwwards-known-tech sites (for clean test set)
3. Run whiffler on each URL (tech fingerprinting)
4. Run domain-intel on each domain (infrastructure)
5. Run designlang on a subset (design language — slower, more credits)
6. Run rizzfizz on whiffler output (consolidated format)
7. Save all results per-site

## Whiffler accuracy check

Mix known-tech awwwards sites into the test set to verify detection:

```python
test_set = unknown_gallery_urls[:20] + random.sample(known_gsap_sites, 5)
```

If whiffler misses GSAP on the known GSAP sites, detection is broken.

## Saving results

```json
{
  "url": "https://example.com",
  "source": "minimal.gallery",
  "whiffler": {
    "status": 200,
    "technologies": [{"name": "Next.js", "confidence": 100, ...}]
  },
  "domain_intel": {
    "dns": {"A": ["1.2.3.4"], "MX": ["mail.example.com"]}
  },
  "designlang": "path/to/design-extract-output/"
}
```

## Test URL sources

- `/Users/max/Documents/Code/Minimal Gallery Parser/gallery_filtered.json` — 226 URLs from minimal.gallery (non-awwwards)
- `/Users/max/Documents/Code/Minimal Gallery Parser/landbook_filtered.json` — 78 URLs from land-book.com (non-awwwards)
- `/Users/max/Documents/Code/Minimal Gallery Parser/awwards_labeled.json` — 4,938 labeled sites for ground truth
