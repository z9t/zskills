# Product & Consumer — Expansion Plan

**Status:** 1 skill built (`launch-review`), 3 more needed
**US source:** `product-legal` (7 skills)
**AU directory:** `au/skills/product_au/` (has launch-review)
**Reference:** `au/reference/CONSUMER_LAW.md` (comprehensive ACL reference)
**Priority:** ★★ — launch-review covers the big picture; these are targeted additions

## Skills to Build

| # | Skill Name | Priority | Notes |
|---|---|---|---|
| 1 | `marketing-review-au` | ★★★ | Marketing claims and advertising — ACCC v TPG test (dominant message, fine print), greenwashing, influencer disclosure, substantiation requirements (s219 ACL), comparison advertising, drip pricing |
| 2 | `quick-check-au` | ★★★ | Fast triage — "is this a problem?" for product managers making quick decisions. GREEN/YELLOW/RED in 60 seconds |
| 3 | `feature-risk-au` | ★★ | Product feature risk assessment — ACL s18, consumer guarantees, mandatory safety standards, product bans, voluntary recalls |

## Build Order

1. `quick-check-au` — highest volume, lowest friction. PM-friendly
2. `marketing-review-au` — ACCC enforcement priority area
3. `feature-risk-au` — deeper dive for new features

## Key AU Product Law Traps

- **s18 ACL** — dominant ad message test from ACCC v TPG. Fine print doesn't save a misleading headline
- **Greenwashing** — ACCC priority. "Sustainable", "eco-friendly", "carbon neutral" need substantiation
- **Influencer disclosure** — ACCC expects clear disclosure of commercial relationships. #ad must be prominent
- **Drip pricing** — adding fees through checkout is an ACCC priority (ACCC v Jetstar, Virgin)
- **"Free" claims** — if you need to buy something to get it, it's not free
- **Subscription traps** — upfront disclosure of ongoing costs, easy cancellation. ACCC action against Adobe
- **Comparison advertising** — must be like-for-like, current, and fair
- **Safety standards** — mandatory standards for specific products. ACL s104-105. Product Safety Australia
- **Voluntary recalls** — ACCC expects prompt notification. Product Safety Australia website

## Relationship with consumer_au

`consumer_au/acl-review` and `consumer_au_agent/acl-scan` serve consumers —
people who've been sold faulty goods. `product_au/launch-review` and the new
skills serve businesses — product managers and marketers who want to avoid
ACCC enforcement. Complementary perspectives on the same legislation.
