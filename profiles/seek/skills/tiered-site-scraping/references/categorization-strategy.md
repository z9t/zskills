# Mechanistic Site Categorization

**Goal:** Classify websites into business/industry categories using keyword buckets and confidence scoring — no AI/LLM involved.

**Why:** Deterministic, auditable, fast enough for 6M+ domains. Gallery/awwwards sites will naturally cluster in "creative/portfolio" — that's accurate, not a bug.

## Approach

1. Define industry buckets with weighted keyword lists
2. Scrape site text (Tier 2 static HTML — no JS needed)
3. Match text against keyword buckets
4. Score = (matched keywords / total keywords in bucket) × relevance weight

## Example Buckets

| Industry | Example Keywords | Notes |
|----------|-----------------|-------|
| plumber | plumber, plumbing, drain, gas fitter, hot water, blocked drain | Strong exclusions for wholesale |
| lawyer | solicitor, barrister, conveyancing, family law, criminal law | .com.au often has legal category |
| dentist | dentist, dental, checkup, filling, crown, orthodontist | |
| ecommerce | shop, cart, checkout, add to cart, products, shipping | Broader bucket, lower weight |
| portfolio/creative | portfolio, work, projects, design, creative, art director, showcase | Expected cluster for gallery/awwwards |

## Scoring Function

```python
def categorize(text: str, bucket: dict) -> dict:
    text_lower = text.lower()
    hits = sum(1 for kw in bucket["keywords"] if kw in text_lower)
    excludes = sum(1 for ex in bucket.get("exclude", []) if ex in text_lower)
    score = (hits / len(bucket["keywords"])) * bucket["weight"]
    if excludes:
        score *= 0.5  # penalty
    return {"score": round(score, 3), "hits": hits, "excludes": excludes}
```

## Validation Strategy

1. Manually label 100 sites per industry
2. Run keyword matcher against labeled set
3. Tune thresholds until precision/recall acceptable
4. A/B test new keyword additions against the labeled set
5. Store results in `site_eval.db` — JSON column with per-bucket scores

## Implementation Home

`src/ok200/classify.py` in 200ok. Run as post-scrape enrichment step (Tier 2.5).

## Limitations

- Won't catch every site (generic sites with no industry keywords)
- Gallery/portfolio sites cluster in "creative" — that's correct behavior
- Multi-industry sites need multi-label support
- Schema.org `@type` field is a bonus signal when present
