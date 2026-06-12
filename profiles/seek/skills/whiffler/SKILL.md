---
name: whiffler
description: Work with the Whiffler web technology fingerprinting tool — add detection signatures, patch the analyzer, run tests, debug false positives. Covers signature database format (Wappalyzer-compatible JSON), channel semantics (html vs scripts vs js vs scriptSrc), adding new technology detection, and testing workflows.
category: research
---

# Whiffler — Web Technology Fingerprinting

## Trigger
Load when working on whiffler itself (adding signatures, patching the analyzer,
debugging detection) or when using whiffler for technology audits.

## Project Layout
```
~/Documents/Code/whiffler/
├── src/
│   ├── core/analyzer.js      ← Detection engine
│   ├── cli/whiffler.js       ← CLI entry point
│   └── data/
│       ├── categories.json   ← Category name→ID map
│       ├── groups.json       ← Technology groups
│       └── technologies/     ← Signature DB (a.json through z.json)
├── test/
│   ├── run.js               ← Main test suite
│   └── new-tech-tests.js    ← New tech detection tests (20 cases)
├── TECH-INDICATORS.md        ← 400+ targets across 23 categories
├── ROADMAP.md                ← Phased plan with delegate prompts
└── add_signatures.py         ← Bulk signature generator
```

## Signature Database Format
Wappalyzer-compatible JSON, keyed by technology name, split across letter files.

```json
{
  "Technology Name": {
    "cats": [12, 18],
    "headers": { "x-powered-by": "pattern" },
    "cookies": { "cookie_name": "pattern" },
    "html": ["regex"],         // Searches FULL HTML body (includes inline scripts)
    "scriptSrc": ["regex"],    // Searches EXTERNAL script URLs only
    "scripts": ["regex"],      // ALSO external script URLs only — NOT inline JS
    "js": { "var": "pattern" }, // Wappalyzer legacy: BROWSER JS globals (object format)
    "meta": { "generator": "pattern" },
    "website": "https://..."
  }
}
```

## Critical Channel Semantics

| Channel | Corpus | Use for |
|---|---|---|
| `headers` | Response headers | Server, x-powered-by, x-vercel-*, cf-ray |
| `cookies` | Set-Cookie header | Auth cookies, tracking cookies |
| `html` | Full HTML body (includes inline scripts) | Inline JS patterns, HTML attributes, text content |
| `scriptSrc` | External script URLs only | CDN URLs, framework bundles |
| `scripts` | External script URLs only | DO NOT use for inline JS |
| `js` (object) | Browser JS globals | Extension mode only — SKIPPED in static analysis |
| `js` (array) | Inline script content + body | New format for static inline JS detection |
| `meta` | Meta tag name→content | Generator, verification tags |

**Rule: inline JS patterns go in `html`, not `scripts`.**

## Adding Signatures

### Single tech
Edit the letter file directly:
```bash
cd ~/Documents/Code/whiffler
# Edit src/data/technologies/n.json
```

### Bulk add
```bash
python3 add_signatures.py  # Reads NEW_TECHS dict, writes to letter files
```

### Pitfalls

1. **JSON duplicate keys silently overwrite.** Use arrays for multiple patterns:
   `"x-vercel-error": ["DEPLOYMENT_NOT_FOUND", "DEPLOYMENT_DISABLED"]`

2. **Existing entries may have empty detection arrays.** `add_signatures.py` skips
   existing techs — MUST manually merge `html` and `scriptSrc` into the existing entry.
   An entry can exist with `cats`/`website` but empty `html`/`scriptSrc` arrays.

3. **Wappalyzer `js` field is object-format** for browser JS globals. Analyzer skips
   these in static CLI mode. For static inline JS, use `html` field with array format.

4. **`scripts` searches external URLs only** — patterns like `gtag('config'` will
   NEVER match. Use `html` for inline JS patterns.

5. **Existing entries may have `scripts` with inline patterns** (legacy issue).
   These don't work in CLI mode — move them to `html`.

## Testing
```bash
cd ~/Documents/Code/whiffler

node -c src/core/analyzer.js && node -c src/cli/whiffler.js  # Syntax
node test/run.js              # Main: contract checks + extension
node test/new-tech-tests.js   # New tech: 20 cases incl false positives
npm run validate              # Full suite
```

## Ground-Truth Eval Testing

To verify whiffler detection accuracy, use known-tech sites from awwwards category lists.

### Master Labeled Dataset

All awwwards tech lists combined into one cross-referenced dataset:

`/Users/max/Documents/Code/Minimal Gallery Parser/awwards_labeled_master.json`

Contains:
- **4,666 total labeled domains** across 7 tech categories (GSAP, anime-js, elementor, motion, rellax.js, threejs, tween-js)
- **222 multi-tech sites** — domains appearing on 2+ tech lists (e.g., GSAP + threejs, motion + tween-js)
- Per-domain: `domain`, `techs` (array of known techs), `tech_count`
- Sorted by tech_count descending (multi-tech first)

Also per-category files: `/Users/max/Documents/Code/Minimal Gallery Parser/awwards-tech-lists/` (`*-clean.json`)

### Multi-Tech Cross-Reference Technique

Sites on multiple awwwards category lists are the highest-value test cases — they test whether whiffler correctly detects ALL known technologies on a single page, not just one.

Cross-ref script pattern:
```python
from collections import defaultdict
domain_to_techs = defaultdict(set)
# For each tech, load URLs, strip to domain, add to set
# Then: multi = {d: ts for d, ts in domain_to_techs.items() if len(ts) >= 2}
```

### Testing Protocol

1. Select tech to validate (e.g. `three-js`)
2. Pull 20 known-tech URLs from its category list
3. Pull 20 multi-tech URLs where that tech appears alongside others
4. Run whiffler on each: `node src/cli/whiffler.js --json <url>`
5. Check whether expected tech appears in `technologies[].name`
6. Calculate precision, recall, and false-positive rate per tech

For blind testing against non-awwwards gallery sites (minimal.gallery, land-book.com), pre-filter by excluding any URL whose domain appears in the awwwards dataset. Remaining URLs are blind test candidates.

### Batch Running

When running whiffler across 100+ URLs, batch by category, save results incrementally, and `time.sleep(2)` between requests to avoid rate limiting. See `scripts/` for batch runner examples.

## Redirect Following
`fetchUrl()` follows up to 5 redirects (301/302/303/307/308). Result includes
`redirectChain` (array of `{url, status, location}`) and `originalUrl`.

## References
- `references/TECH-INDICATORS.md` — Full detection target catalog (400+ indicators)
- `references/cross-site-attribution.md` — Service ID extraction for webmaster fingerprinting
