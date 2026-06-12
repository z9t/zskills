# Gallery / Awwwards URL Filtering

When building test sets for tech detection tools, you have two sources:
1. **Gallery lists** — sites from minimal.gallery, land-book.com (unknown tech stack)
2. **Awwwards tech lists** — sites tagged with confirmed technology (ground truth)

## Keeping them separate

Remove awwwards-known sites from gallery lists so galleries become "blind test" sets:

```python
import json, re, os

def load_awwwards_domains(awwards_dir):
    """Build set of domains known to use specific techs."""
    domains = set()
    for fname in os.listdir(awwards_dir):
        if not fname.endswith('.txt') or fname.startswith('.'):
            continue
        with open(os.path.join(awwards_dir, fname)) as f:
            for u in re.findall(r'https?://[a-z0-9][-a-z0-9]*\.[a-z]+', f.read()):
                domains.add(re.sub(r'https?://(www\.)?', '', u).rstrip('/').lower())
    return domains

awwards_domains = load_awwwards_domains("/Users/max/Documents/Code/Minimal Gallery Parser/awwards-tech-lists")

def filter_gallery(urls):
    return [u for u in urls if re.sub(r'https?://(www\.)?', '', u).rstrip('/').lower() not in awwards_domains]
```

## Labeled dataset format

`awwards_labeled.json` structure:
```json
{
  "sources": ["GSAP-awwwards-list.txt", "anime-js-awwwards-list.txt", ...],
  "total": 4938,
  "sites": [
    {"url": "https://example.com", "tech": "GSAP"},
    {"url": "https://other.site", "tech": "threejs"},
    ...
  ]
}
```

## Use in testing

- Run whiffler on blind gallery set → measure what it finds independently
- Run whiffler on awwwards labeled set → measure false negatives per tech
- "Sprinkle" known-tech sites through gallery tests to verify detection mid-run
