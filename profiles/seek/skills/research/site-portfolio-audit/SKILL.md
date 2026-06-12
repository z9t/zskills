---
name: site-portfolio-audit
description: Multi-site scanning pipeline — run whiffler, rizzfizz, domain-intel, scrapling, and Playwright screenshots across a portfolio of client websites, compile per-site reports, and write internal tool evaluations. Use when auditing 3+ client/project sites with a standard tool suite. Replaces the standalone website-tech-audit skill (now absorbed here).
home: true
skillmd_version: 1
---

# Site Portfolio Audit

Standard pipeline for auditing a portfolio of client websites — typically an agency's entire book. Runs four tools against each site, captures screenshots, and compiles per-site and cross-portfolio reports.

## Triggers

- "Audit all our client sites"
- "Run whiffler/rizzfizz/domain-intel/scrapling against the portfolio"
- "Scan every site in `<project-folder>`"
- Any `/delegate` request that spans 6+ sites with multiple tools

## Pipeline

For each site, run these tools in order:

```
1. whiffler → whiffler-scan.json     (tech fingerprinting)
2. rizzfizz → rizzfizz-tech-context.json  (design/stack analysis — depends on whiffler output)
3. designlang → design-extract-output/ (design language — colors, fonts, spacing, a11y)
4. domain-intel → domain-intel.json   (DNS, WHOIS, SSL, HTTP headers)
5. scrapling → scrapling-content.md   (content extraction + raw HTML)
6. Screenshot → screenshot.png        (Playwright headless Chromium)
```

## Tool commands

```sh
# Whiffler — passive tech detection
node /Users/max/Documents/Code/whiffler/src/cli/whiffler.js --json --timeout 20000 <url>

# RizzFizz — consumes whiffler-scan.json or runs direct
cd /Users/max/Documents/Code/rizzfizz && node bin/cli.js tech-scan --input <whiffler-output> --out <output>
cd /Users/max/Documents/Code/rizzfizz && node bin/cli.js tech-scan --url <url> --out <output>

# Domain Intel — DNS/WHOIS/SSL/headers via Hermes installed skill
python3 /Users/max/.hermes/skills/research/domain-intel/scripts/domain_intel.py dns <domain> 2>/dev/null
python3 /Users/max/.hermes/skills/research/domain-intel/scripts/domain_intel.py ssl <domain> 2>/dev/null
python3 /Users/max/.hermes/skills/research/domain-intel/scripts/domain_intel.py bulk <domain> --checks whois,dns,ssl 2>/dev/null

# Designlang — full design language extraction (colors, fonts, spacing, components, a11y)
npx designlang <url> --out <output-dir> --wait 5000 --screenshots --dark

# Designlang — multi-page crawl for site-wide extraction
npx designlang <url> --out <output-dir> --depth 3 --screenshots

# Scrapling — page content via curl
curl -sL --max-time 20 -H 'User-Agent: Mozilla/5.0 ...' <url>
```

## Labeled test datasets for accuracy validation

To validate tool detection accuracy, use ground-truth datasets where the tech stack is known:

- `/Users/max/Documents/Code/Minimal Gallery Parser/awwards-tech-lists/` — per-tech text files
- `/Users/max/Documents/Code/Minimal Gallery Parser/awwards_labeled.json` — combined labeled dataset (4,938 sites across 7 tech categories)

Each entry has a `tech` field (e.g. "GSAP", "threejs", "elementor"). Run whiffler on these and compare detected techs against the known labels to measure false positives/negatives.

**Sprinkle known-tech sites through gallery URL tests** to verify detection is working. If whiffler doesn't detect GSAP on a known-GSAP site, something's wrong with the signature database.

## Gallery URL lists

Pre-scraped gallery URL lists for design inspiration site testing:

- `/Users/max/Documents/Code/Minimal Gallery Parser/gallery_filtered.json` — 226 non-awwwards URLs from minimal.gallery
- `/Users/max/Documents/Code/Minimal Gallery Parser/landbook_filtered.json` — 78 non-awwwards URLs from land-book.com

## Screenshot capture

Use Playwright headless Chromium. Default `wait_until='networkidle'` with 30s timeout. **If a site times out, retry with `wait_until='load'` and 60s timeout** — heavy JS/animation sites never reach networkidle.

```python
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    try:
        page.goto(url, wait_until="networkidle", timeout=30000)
    except TimeoutError:
        page.goto(url, wait_until="load", timeout=60000)  # retry with looser condition
    page.wait_for_timeout(3000)
    page.screenshot(path=out_path, full_page=True)
```

## Delegation for parallel report compilation

Once raw data is collected for all sites, use `delegate_task` to parallelize report writing across 3 subagents (max 3 concurrent), each covering 6-7 sites. Supply exact file paths and URLs in the context. Subagents read the raw data and write reports — they should NOT re-run tools.

```
Subagent 1: Sites 1-6  → write per-site evals
Subagent 2: Sites 7-12 → write per-site evals
Subagent 3: Sites 13-18 → write per-site evals + retake failed screenshots
```

## Output structure

```
~/Documents/redkey-audit/
├── redkey-client-audit-report.md    ← Master compiled report
├── pipeline-summary.json            ← Machine-readable results
├── eval/
│   ├── per-site/                    ← One eval per site
│   │   └── <client>-eval.md
│   ├── whiffler-eval.md             ← Per-tool internal evaluations
│   ├── rizzfizz-eval.md
│   ├── scrapling-eval.md
│   └── domain-intel-eval.md
└── clients/
    └── <client>/
        ├── whiffler-scan.json
        ├── rizzfizz-tech-context.json
        ├── domain-intel.json
        ├── scrapling-content.md
        ├── scrapling-raw.html
        └── screenshot.png
```

## Per-site evaluation format

Each per-site eval covers:
1. What the tools collectively revealed
2. What each tool missed or got wrong on this specific site
3. Site health (deployed? accessible? auth-walled? broken?)
4. Letter grade (A-F) for combined tool performance on this site
5. Concrete improvement recommendations

## Subagent timeout recovery

When a delegation subagent times out (600s limit), don't re-run the whole batch.
Check what files it already wrote, then re-delegate only the missing ones:

```sh
# After a timeout, check what exists vs what's missing
ls /Users/max/Documents/redkey-audit/eval/per-site/

# Re-delegate ONLY the missing sites (not the whole batch)
delegate_task(tasks=[{
  "goal": "Write 3 remaining per-site evals (sites X, Y, Z) plus retake N failed screenshots",
  ...
}])
```

This is common — subagents doing heavy file reading can hit the 600s wall.
Partial output is almost always salvageable. The key is checking `ls` before
re-delegating so you don't redo work that already completed.

## TECH-INDICATORS companion

When the audit reveals whiffler detection gaps (which it will — whiffler's
signature DB is from 2021), refer to the 400-indicator modern detection table at
`/Users/max/Documents/Code/whiffler/TECH-INDICATORS.md`. This is the expansion
target list for whiffler and doubles as a checklist of what the current pipeline
can't see. Key additions in v2: analytics ID extraction (§16), tracking pixels
(§17), fingerprinting detection (§18), GDPR compliance (§19), cookies &
supercookies (§20), privacy-preserving alternatives (§21), anti-tracking headers
(§22), and cross-site attribution via shared service IDs (§23).

## Pitfalls

- **Gallery URL lists — filtered by known-tech overlap**. The gallery lists at `gallery_filtered.json` and `landbook_filtered.json` have awwwards-known sites removed so they serve as blind test sets. The removed sites are in `awwards_labeled.json` as ground truth. To filter: extract domains from the awwwards lists, compare against gallery URLs, keep only non-matching.
- **Vercel auth walls**: Sites behind Vercel SSO return 401 with `__vercel_sso_nonce` cookie. Whiffler sees only HSTS+Vercel. Scrapling gets "Authentication Required" page. Domain-intel headers still reveal Next.js. Flag these sites.
- **Whiffler is blind to Next.js**: It detects HSTS and Vercel reliably, but misses Next.js on header-only evidence. The `x-nextjs-prerender: 1` and `vary: rsc, next-router-state-tree` headers are definitive but whiffler has no rules for them. Domain-intel's raw HTTP headers become the most valuable data source — always check them.
- **RizzFizz tech-scan is a passthrough**: It reformats whiffler JSON but adds zero analytical value. If summaries are empty across all sites, the intelligence engine was never built. Don't rely on it for insights.
- **404 deployments**: Vercel returns `DEPLOYMENT_NOT_FOUND` or `NOT_FOUND` for deleted deployments. Tools detect the 404 but don't surface the Vercel error code. Check HTTP response body for the error message.
- **`noindex` tags**: Many Vercel preview deployments have `x-robots-tag: noindex`. No tool flags this. It's a critical finding for live business sites — they're invisible to search engines.
- **Playwright browser install**: If Playwright fails with "Executable doesn't exist", run `HOME=/Users/max playwright install chromium`. The Hermes profile home doesn't have browsers by default.
