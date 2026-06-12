# Awwwards Cross-Reference: Finding Multi-Tech Sites

## Purpose

When a site appears on multiple awwwards technology lists (e.g., both the GSAP list AND the anime-js list), it's a known multi-tech site — perfect ground truth for evaluating whiffler/rizzfizz detection accuracy.

## Dataset

**7 tech lists** in `/Users/max/Documents/Code/Minimal Gallery Parser/awwards-tech-lists/`:
- GSAP (4,104 domains), anime-js (78), elementor (226), motion (161), rellax-js (17), threejs (127), tween-js (195)
- Total unique domains: 4,666
- Multi-tech sites: 222 (appear on 2+ lists)

## Cross-Reference Technique

```python
from collections import defaultdict
import re

# Build tech -> domains mapping
tech_to_domains = {}
for tech, urls in parsed_lists.items():
    tech_to_domains[tech] = {
        re.sub(r'https?://(www\.)?', '', u).rstrip('/').lower()
        for u in urls
    }

# Invert: domain -> techs
domain_to_techs = defaultdict(set)
for tech, domains in tech_to_domains.items():
    for d in domains:
        domain_to_techs[d].add(tech)

# Multi-tech sites (2+ techs)
multi_tech = {d: ts for d, ts in domain_to_techs.items() if len(ts) >= 2}
```

## Multi-Tech Examples

Sites bridging GSAP + motion:
- `alfacharlie.co` — GSAP + motion
- `50k.sophon` — GSAP + motion
- `agence-belle-epoque.fr` — GSAP + motion

Sites bridging GSAP + threejs:
- `4wide.jp` — GSAP + threejs
- `allthingswtf` — GSAP + threejs

Sites bridging GSAP + anime-js:
- `aebeleinteriors.com` — GSAP + anime-js
- `aboutluca` — GSAP + anime-js

Full list in `/Users/max/Documents/Code/Minimal Gallery Parser/awwards_labeled_master.json`.

## Caveats

- Social/media/CDN domains (facebook.com, youtube.com, cloud.google.com) appear on many categories as footer links. Filter these out before counting multi-tech.
- Some sites use URLs that differ by subdomain (e.g., `www.site.com` vs `site.com`). Normalize before cross-referencing.
- The absence of a site from a tech list does not mean it doesn't use that tech — only that it wasn't categorized under it on awwwards.
