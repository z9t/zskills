---
name: quick-check-au
description: >
  Fast Australian Consumer Law triage for product decisions — GREEN / YELLOW / RED
  in 60 seconds. Covers s18 misleading conduct, consumer guarantees, unfair terms,
  pricing, "free" claims, subscription traps, scarcity claims, comparison advertising,
  testimonials, influencer disclosure, and greenwashing. Designed for product managers
  who need fast answers before committing to a full review. Use when someone says
  "quick check", "is this a problem", "ACL sanity check", or "should I be worried
  about this feature".
argument-hint: "[describe the product feature / claim / decision]"
---

# Quick ACL Check (Australia)

## Purpose

Product decisions happen fast. This skill gives you a triage — not a full review — against
the Australian Consumer Law provisions that bite hardest: misleading claims, consumer
guarantees, unfair terms, and high-risk marketing practices. It tells you in 60 seconds
whether you are GREEN (proceed), YELLOW (tweak before launch), or RED (stop — legal
review required).

**Use this before** committing engineering resources, writing copy, or going live.
**Use `launch-review-au` for** a comprehensive pre-launch scan. **Use
`marketing-review-au` for** deep-dive marketing claim analysis. **Use `feature-risk-au`
for** detailed product feature risk assessment.

## Load the Reference

Before reviewing, read:

1. `/Users/max/Code/vibelaw/au/reference/CONSUMER_LAW.md` — ACL provisions, key cases,
   enforcement framework, ACCC priorities
2. `/Users/max/Code/vibelaw/au/reference/BUSINESS_COMMERCIAL.md` — competition law,
   contract principles, key case law

## The Triage Framework

### GREEN — Safe to Proceed

The feature or claim:
- Is accurate, substantiable, and complete
- Discloses all material terms upfront (price, duration, auto-renewal)
- Uses plain language a reasonable consumer would understand
- Does not rely on fine print to correct a bold headline
- Includes GST in all consumer-facing prices
- Only calls something "free" if there is genuinely no purchase required
- Claims like "best", "#1", or "leading" are backed by current, independent data

### YELLOW — Tweak Before Launch

The feature or claim needs adjustment but is not inherently unlawful. Examples:
- A "before/after" comparison that is slightly outdated
- "Was $X, now $Y" where the "was" price wasn't offered for long enough to be genuine
- A "free trial" where auto-conversion to paid is disclosed but not prominent enough
- A headline claim qualified by an asterisk that leads to significant conditions
- A scarcity claim ("limited stock") that is directionally true but the number isn't exact
- Auto-renewal that is disclosed but buried in paragraph 14 of terms

### RED — Stop, Legal Review Required

The feature or claim:
- Is factually wrong or cannot be substantiated
- Uses fine print to contradict the dominant marketing message (TPG principle)
- Says "no refunds" for consumer transactions (void under ACL s64)
- Uses pre-ticked boxes for ongoing charges
- Makes environmental claims without any substantiation (ACCC greenwashing priority)
- Targets vulnerable consumers with high-pressure tactics
- Compares to competitors using cherry-picked or outdated data
- Fails to disclose a commercial relationship where one exists (influencers, testimonials)

## Quick-Check Areas

### 1. Misleading or Deceptive Conduct (s18 ACL) — 10 seconds

**The TPG test:** What is the dominant message a reasonable consumer would take away?
Fine print does not save a misleading headline (*ACCC v TPG Internet* [2013] HCA 54).

| Check | RED flag |
|---|---|
| Headline claim | Does fine print contradict it? |
| Overall impression | Is the net impression accurate? |
| What's unsaid | Are you omitting something that would correct a false impression? |
| Target audience | Would an ordinary member of the target audience be misled? |

**Quick test:** Read the headline claim aloud. Then read the fine print. If the fine
print changes the deal materially, you have a TPG problem.

### 2. Consumer Guarantees — 10 seconds

Consumer guarantees **cannot be excluded, restricted, or modified** for consumers
(ACL s64). A "consumer" is someone who acquires goods or services under $100,000 or
of a kind ordinarily for personal, domestic, or household use.

| Check | RED flag |
|---|---|
| Refund policy | Does it say "no refunds", "all sales final", or "as-is"? |
| Quality claims | Can the product actually do what you say it does? (s54, s55) |
| Service promises | Can you deliver with due care and skill? (s60) |
| Warranty terms | Do they attempt to exclude statutory guarantees? |

**Quick test:** If a consumer buys your product and it doesn't work, can they get a
refund? If your terms say no, you have a consumer guarantees problem.

### 3. Unfair Contract Terms (ss23-28 ACL) — 10 seconds

Since November 2023, UCT penalties apply (up to $50M for companies). Applies to
standard-form consumer contracts and small business contracts (≤100 employees or
<$10M annual turnover).

| Check | RED flag |
|---|---|
| Termination | Can you terminate at will while the customer cannot? |
| Auto-renewal | Does it renew without advance notice? |
| Price changes | Can you unilaterally change the price? |
| Liability | Is your liability excluded entirely with no carveouts? |
| Indemnity | Does the customer indemnify you for your own negligence? |

**Quick test:** Would you sign this contract if you were the customer? If it feels
one-sided, it probably is — and it's probably unfair.

### 4. Pricing — 5 seconds

| Check | RED flag |
|---|---|
| GST | Is GST included in the displayed price? If not, is "+GST" prominent? |
| Drip pricing | Are fees added progressively through checkout? |
| Component pricing | Is the single total price prominent? (ACCC v Jetstar, Virgin) |
| "Was/now" pricing | Was the "was" price genuinely offered for a reasonable period? |

### 5. "Free" Claims — 5 seconds

| Check | RED flag |
|---|---|
| Is it genuinely free? | If you must buy something to get it, it's not free |
| Are conditions clear? | If there are conditions, are they prominent and upfront? |
| What happens after? | If it's a "free trial", does it auto-convert to paid? Is that disclosed? |

### 6. Subscription Traps — 5 seconds

ACCC enforcement priority. Key requirements:
- Upfront disclosure of total cost and ongoing nature
- Clear auto-renewal terms before the consumer commits
- Easy cancellation — no unreasonable barriers
- Pre-ticked boxes for additional charges are a RED flag

### 7. Scarcity Claims — 5 seconds

"Only 3 left", "selling fast", "limited time offer" — must be accurate.
If the claim creates false urgency, it breaches s18.

### 8. Comparison Advertising — 5 seconds

- Like-for-like comparison? (same features, same period, same terms)
- Current data? (not outdated)
- Fair basis? (not cherry-picking favourable attributes while ignoring unfavourable ones)

### 9. Testimonials and Reviews — 5 seconds

- Genuine testimonials from real users?
- Not incentivised without disclosure?
- No fake reviews posted by the business?
- No suppressing negative reviews?

### 10. Influencer Marketing — 5 seconds

ACCC expects clear, prominent, platform-appropriate disclosure of commercial
relationships. #ad or #sponsored must be upfront — not buried in a hashtag cloud.
Platform-appropriate means visible without clicking "more".

### 11. Greenwashing — 5 seconds

Current ACCC enforcement priority. Terms like "sustainable", "eco-friendly",
"biodegradable", "carbon neutral", "green" need substantiation. Vague, unqualified
environmental claims are high-risk (*ACCC v Clorox/Glad*, *ACCC v Kimberly-Clark*).

## Output Format

```markdown
## Quick Check: [Feature / Claim / Decision]

**Date:** [today]
**Time to review:** ~60 seconds

### Overall Rating

🟢 GREEN — proceed
/ 🟡 YELLOW — tweak [specific item] before launch
/ 🔴 RED — stop, legal review required for [specific issue]

### Hit List

| # | Area | Rating | Issue | Quick Fix |
|---|---|---|---|---|
| 1 | s18 / pricing / etc | 🟡 | [one-line finding] | [one-line fix] |

### No-Issue Areas

- [Area] — clear
- [Area] — clear

### If RED or Multiple YELLOWs

> **Next step:** Run `launch-review-au` or `marketing-review-au` for a full review.
> Escalate to legal before launch.

### Bottom Line

[One sentence — proceed, tweak and proceed, or stop]

---

**This is not legal advice.** It is a rapid ACL triage for product decision-making.
Brief your solicitor for matters involving significant risk.
```

## Reference

- `/Users/max/Code/vibelaw/au/reference/CONSUMER_LAW.md`
- `/Users/max/Code/vibelaw/au/reference/BUSINESS_COMMERCIAL.md`
- Competition and Consumer Act 2010 (Cth), Schedule 2 (ACL)
- ACCC enforcement priorities: https://www.accc.gov.au
- *ACCC v TPG Internet* [2013] HCA 54: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2013/54.html
- *ACCC v Reckitt Benckiser* [2016] FCAFC 181: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/FCAFC/2016/181.html
- *ACCC v Clorox* (Glad bags): https://www.accc.gov.au/media-release/glad-to-pay-825000-in-penalties
- *ACCC v Kimberly-Clark*: https://www.accc.gov.au/media-release/kimberly-clark-to-pay-200000
