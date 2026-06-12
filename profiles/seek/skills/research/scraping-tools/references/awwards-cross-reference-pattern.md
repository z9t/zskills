# Awwwards Labeled Dataset — Cross-Reference Pattern

Creates ground-truth test data by cross-referencing sites across tech category lists.

## Data Structure

Each tech list is a `{tech}_new.json` file in `awwards-tech-lists/scraped/` or a raw `.txt` file in `awwards-tech-lists/`:

```json
{"tech": "react", "total": 100, "urls": ["https://site1.com", "https://site2.com", ...]}
```

## Cross-Reference Algorithm

```python
from collections import defaultdict

# Build tech -> domains mapping
tech_to_urls = {}
for tech_file in tech_lists:
    domains = extract_domains_from_file(tech_file)
    tech_to_urls[tech] = domains

# Build domain -> techs reverse mapping
domain_to_techs = defaultdict(set)
for tech, domains in tech_to_urls.items():
    for d in domains:
        domain_to_techs[d].add(tech)

# Multi-tech sites (best test cases)
multi = {d: ts for d, ts in domain_to_techs.items() if len(ts) >= 2}
```

## Filtering Rules

- Exclude common sites like `awwwards.com`, `facebook.com`, `twitter.com`, `instagram.com`, `linkedin.com`, `pinterest.com`, `tiktok.com`, `cloud.google.com`
- Normalize domains: strip `https://`, `www.`, trailing slashes, lowercase
- Keep source lists separate per gallery — never merge into one file
- For gallery URLs (minimal.gallery, land-book.com): filter awwwards-known sites out to create blind test sets

## Output

```json
{
  "total": 4666,
  "multi_tech": 222,
  "sites": [
    {"domain": "site.com", "techs": ["GSAP", "threejs"], "tech_count": 2},
    ...
  ]
}
```

Saved at `/Users/max/Documents/Code/Minimal Gallery Parser/awwards_labeled_master.json`.
