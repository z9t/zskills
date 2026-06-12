# Redkey Client Portfolio — Audit Findings (2026-05-21)

Reference: session auditing 18 Redkey client sites + redkey.digital.

## Portfolio stats

| Metric | Count |
|--------|-------|
| Total sites | 19 (18 clients + agency) |
| Vercel hosting | 17/18 |
| Next.js confirmed | 10/18 |
| Shopify (non-Vercel) | 1 (campaquip) |
| Vercel auth walls (401) | 4 |
| Broken deployments (404) | 2 |
| SSL valid | 19/19 |
| `x-robots-tag: noindex` | 7 |

## Client URL map

```
redkey-digital       → https://www.redkey.digital (→ redkey.au)
adkey                → https://adkey.redkey.au
allbars              → https://allbars-2-red-key-vercel.vercel.app
bayside-solicitors   → https://bayside-solicitors-gklyussfq-red-key-vercel.vercel.app
binsmart             → https://binsmart.vercel.app
budget-locksmiths    → https://budget-locksmiths.vercel.app
campaquip            → https://campaquip.com.au
evergreen            → https://evergreen-commerce.vercel.app
finetex              → https://fine-tex-redesign.vercel.app
guttermen            → https://guttermen-jo0py3x1u-red-key-vercel.vercel.app
hairshop             → https://hairshop-five.vercel.app
hypnosis-solutions   → https://hypnosis-solutions-perth-red-key-vercel.vercel.app
perth-shred          → https://perth-shred-elementor.vercel.app
poweramp             → https://poweramp-red-key-vercel.vercel.app
protekt-auto-design  → https://protekt-auto-design.vercel.app
protektsurface       → https://protektsurface.vercel.app
superior-concrete    → https://superiorconcretewalls-red-key-vercel.vercel.app
undercover-concepts  → https://undercover-concepts.vercel.app
```

## Tool grades

| Tool | Grade | Key finding |
|------|-------|-------------|
| domain-intel | B | HTTP headers caught Next.js markers that whiffler missed. Most useful tool. |
| scrapling | B- | Works on accessible sites. Fails on JS-rendered and auth-walled. |
| whiffler | C- | Next.js detected on 1/17 sites (5.9%). Fingerprint DB needs 2024-2026 rules. |
| rizzfizz | D | Zero analytical value. JSON passthrough, not analysis. |

## Key discoveries

- **HTTP headers are the most valuable data source**: `x-nextjs-prerender: 1` and `vary: rsc, next-router-state-tree` definitively identify Next.js App Router on Vercel. Neither whiffler nor rizzfizz use these.
- **Whiffler false positive**: Wix detected on campaquip (Shopify) because regex `\.wix\.com` matched a domain name in a Set-Cookie header.
- **4 sites inaccessible**: bayside-solicitors, guttermen, hypnosis-solutions-perth, poweramp all behind Vercel SSO auth — invisible to public and search engines.
- **2 dead deployments**: budget-locksmiths (DEPLOYMENT_NOT_FOUND), hairshop (NOT_FOUND).
- **Screenshots timed out on 3 sites**: finetex, perth-shred, protekt-auto-design — `networkidle` never fires. Retried with `load` + 60s successfully.
