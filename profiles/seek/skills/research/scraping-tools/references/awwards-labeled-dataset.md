# Awwwards Labeled Tech Dataset

Directory: `/Users/max/Documents/Code/Minimal Gallery Parser/awwards-tech-lists/`

## Source files (7 tech lists)

Extracted from awwwards.com filtered by technology category. Each file contains URLs of sites known to use that technology.

| File | Tech | Sites | Source |
|------|------|-------|--------|
| `GSAP-awwwards-list.txt` | GSAP | 4,134 | awwwards GSAP filter |
| `anime-js-awwwards-list.txt` | anime-js | 78 | awwwards anime.js filter |
| `elementor-awwwards-list.txt` | elementor | 226 | awwwards Elementor filter |
| `motion-awwwards-list.txt` | motion | 161 | awwwards Motion filter |
| `rellax.js-awwwards-list.txt` | rellax.js | 17 | awwwards Rellax.js filter |
| `threejs-awwwards-list.txt` | threejs | 127 | awwwards Three.js filter |
| `tween-js-awwwards-list.txt` | tween-js | 195 | awwwards Tween.js filter |

Total: **4,938 labeled sites**

## Combined labeled dataset

`/Users/max/Documents/Code/Minimal Gallery Parser/awwards_labeled.json`

Format:
```json
{
  "sources": ["GSAP-awwwards-list.txt", "anime-js-awwwards-list.txt", ...],
  "total": 4938,
  "sites": [
    {"url": "https://example.com", "tech": "GSAP"},
    ...
  ]
}
```

Each site tagged with the technology it uses. Clean JSON — one entry per site per tech (sites using multiple techs appear multiple times).

## Per-tech clean files

Each list also has a clean JSON version in the same directory:
- `GSAP_clean.json`, `anime-js_clean.json`, etc.

## Use case: whiffler accuracy evaluation

Run whiffler against known-tech sites and check whether it detects the expected technology. This gives a ground-truth accuracy measurement.

```python
import json, subprocess

with open("awwards_labeled.json") as f:
    data = json.load(f)

# Test a sample of GSAP sites
gsap_sites = [s for s in data["sites"] if s["tech"] == "GSAP"][:20]
for site in gsap_sites:
    url = site["url"]
    r = subprocess.run(["node", "whiffler/src/cli/whiffler.js", "--json", url],
                      capture_output=True, text=True, timeout=30)
    result = json.loads(r.stdout)
    detected = [t["name"] for t in result.get("technologies", [])]
    has_gsap = any("GSAP" in t for t in detected)
    print(f"{'✓' if has_gsap else '✗'} {url} -> {detected[:5]}")
```

## Using datasets in gallery tests

When evaluating gallery sites (minimal.gallery, land-book.com), filter out awwwards-known URLs to test only unknown sites:

```python
# Load awwwards domains
awwards_domains = {domain(u) for u in awwards_urls}

# Filter gallery URLs
gallery_test_urls = [u for u in gallery_urls if domain(u) not in awwards_domains]
```

This keeps the test set clean — no known-tech sites contaminating the evaluation of unknown sites.

## Sprinkling known-tech sites into test runs

To validate whether whiffler/rizzfizz is detecting correctly during a gallery test run, mix in a few known-tech awwwards sites:

```python
test_set = gallery_urls[:20] + random.sample(awwards_gsap_sites, 5)
```

If whiffler doesn't detect GSAP on the known GSAP sites, something's wrong with the detection (not the data).
