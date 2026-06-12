---
name: launch-review-au
description: >
  Australian product/feature launch review — checks against the Australian
  Consumer Law (ACL), Privacy Act, Spam Act, eSafety, and online safety
  obligations. For Australian internet businesses launching products, features,
  or campaigns. Use when someone says "launch review", "can we ship this",
  "feature risk check", or "pre-launch legal check".
argument-hint: "[describe the feature / product / campaign]"
---

# Product Launch Review (Australia)

## Purpose

Australian consumer and internet law is broad and actively enforced. This
skill runs a pre-launch risk scan against the laws that bite Australian
internet businesses hardest: misleading conduct (s18 ACL), consumer
guarantees, unfair contract terms, privacy/APP compliance, spam, and
online safety.

**The goal:** catch the things the ACCC, OAIC, ACMA, or eSafety Commissioner
would flag — before launch, not after an enforcement notice.

## Load the Reference

Before reviewing, read:

1. `/Users/max/Code/vibelaw/reference/AUSTRALIAN_LEGAL_REFERENCE.md` →
   Competition and Consumer Act 2010, ACL, Privacy Act, Spam Act, eSafety
2. The practice profile at `~/.claude/plugins/config/legal_au/product/CLAUDE.md`
   → `## Risk appetite`, `## Consumer-facing posture`, `## Marketing tolerance`

If the practice profile doesn't exist, say:

> I need your product risk posture first. Run the cold-start interview or
> tell me:
> - Who are your users (consumers, businesses, both, under-18s)
> - What's your approach to marketing claims (conservative / balanced / aggressive)
> - Do you serve international users (GDPR, CCPA exposure)
> - Who's the escalation contact for product risk decisions
>
> I'll calibrate the review from there.

## The Review Framework

### 1. Misleading or Deceptive Conduct (s18 ACL) — The Big One

Section 18 of the Australian Consumer Law is the most dangerous provision for
Australian product launches. It prohibits conduct that is misleading or
deceptive, or likely to mislead or deceive. Key features:

- **No intent required** — you don't need to intend to mislead. If the effect
  is misleading, you're in breach
- **No fault element** — strict liability. You can breach s18 without being
  careless or dishonest
- **Looks at the audience** — what would an ordinary, reasonable member of the
  target audience understand
- **Silence can be misleading** — if you fail to disclose something that
  would correct a false impression, that can breach s18
- **Puffery has limits** — "best", "leading", "Australia's favourite" are
  claims that need substantiation. General puffery ("great product") is
  safer but still contestable
- **ACCC actively enforces** — they run regular sweeps of online claims and
  issue infringement notices

**Launch checklist for s18:**

| Check | Question |
|---|---|
| Marketing claims | Are all claims accurate and substantiable? Can you prove them? |
| Pricing | Is the total price displayed (incl GST)? Are hidden fees disclosed? |
| Comparisons | If comparing to competitors, is it like-for-like, current, fair? |
| Testimonials | Are they genuine? From real users? Not incentivised without disclosure? |
| "Free" / "trial" | Are terms clear? What happens after the trial? Auto-conversion disclosed? |
| Fine print | Does it contradict the headline claim? (s18 applies to overall impression) |
| Silence | Is there anything you're not saying that makes the overall message misleading? |

### 2. Consumer Guarantees (ACL Part 3-2)

Consumer guarantees cannot be excluded, restricted, or modified for consumers
(defined as goods/services under $100K, or ordinarily for personal/household
use). Key for product launches:

- **Acceptable quality** (s54) — goods must be fit for purpose, free from
  defects, safe, durable. This applies to software and digital products too
- **Fit for disclosed purpose** (s55) — if you say your product does X, it
  must do X
- **Due care and skill** (s60) — services must be provided with due care
  and skill. Applies to SaaS, consulting, professional services
- **No contracting out for consumers** — ToS that say "no refunds" or
  "as-is" are void for consumers
- **B2B can contract out** — if the buyer is a business and the goods are
  not of a kind ordinarily acquired for personal use, guarantees can be
  limited (s64A)

**Flag if:** ToS disclaims warranties, limits refunds, says "as-is" or "no
guarantees" — these are void for consumers and may mislead business buyers
who think they apply.

### 3. Unfair Contract Terms (s23-28 ACL)

Since November 2023, UCT protections apply to small business contracts and
consumer contracts. Penalties now apply (up to $50M for companies).

**Small business:** ≤100 employees OR <$10M annual turnover

Check the ToS and customer contracts for:

- Terms that cause significant imbalance in rights and obligations
- Terms not reasonably necessary to protect legitimate interests
- Terms that would cause financial or other detriment
- One-sided termination rights, auto-renewal without notice, unilateral
  price changes, broad indemnities, limited liability with no carveouts

**Flag if:** standard-form ToS contains one-sided provisions and you serve
small businesses or consumers.

### 4. Privacy / Data Handling

Even if you ran the full `privacy-review-au` skill, check these launch-specific
items:

- **Collection notice at point of collection** — is it present at signup?
- **Consent mechanisms** — are they opt-in (not pre-ticked)?
- **Cross-border disclosure** — does the product send data offshore? (Cloud
  hosting, analytics, AI APIs, CDNs)
- **Default settings** — are privacy settings privacy-friendly by default?
- **Children's data** — if users may be under 18, what's the data handling
  posture? No specific age in the Privacy Act but OAIC expects care

### 5. Spam Act 2003 — Marketing and Communications

- **Transactional vs commercial** — password resets and order confirmations
  aren't spam. Marketing emails, newsletters, and "tips" are
- **Consent** — express (opted in) or inferred (existing business relationship)
- **Sender identification** — business name and ABN/ACN must be identifiable
- **Unsubscribe** — must be functional, free, and enduring
- **Third-party lists** — buying a mailing list doesn't give you consent to
  email those people

**Flag if:** the launch includes email marketing without a consent audit,
newsletter signup without double opt-in, or "email all users" as a launch
strategy without checking consent status.

### 6. eSafety / Online Safety Act 2021

If the product involves user-generated content, social features, or
communication:

- **Cyberbullying** — scheme for under-18s. Platforms must have a complaints
  mechanism. eSafety Commissioner has takedown powers
- **Adult cyber abuse** — the eSafety Commissioner can order removal of
  seriously harmful adult cyber abuse
- **Image-based abuse** — non-consensual sharing of intimate images. eSafety
  has civil penalty and takedown powers
- **Industry codes** — online platforms may be subject to industry codes for
  content moderation. Check whether your product falls into a regulated
  category
- **Basic Online Safety Expectations (BOSE)** — applies to a wide range of
  online services. Requires reasonable steps to minimise harmful content

**Flag if:** the product has user-to-user communication, content sharing,
comments, forums, or messaging without a safety/complaints mechanism.

### 7. Defamation Risk (Platform-Specific)

If the product hosts user-generated content, reviews, forums, or comments:

- **There is no s230 equivalent in Australia** — platforms can be liable for
  user-generated content
- **Digital platform defence (s31A)** — introduced in 2024 reforms, narrower
  than s230. Applies if the platform has a complaints mechanism, acts on
  notices, and wasn't involved in creating the content
- **Review platforms, forums, social apps** — all have real defamation exposure
- **Moderation is legal necessity** — not just a product choice
- **ToS should include:** takedown procedure, notice-and-action mechanism,
  indemnity from users for content they post

**Flag if:** user-generated content is a core feature and there's no moderation
mechanism, complaints process, or content-related indemnity in ToS.

### 8. GST and Pricing

- **Prices must be GST-inclusive** for consumers (unless clearly stated
  otherwise)
- **"Plus GST"** must be prominent — not buried in fine print
- **Component pricing** — the single total price must be displayed (ACCC v
  Jetstar, Virgin Australia)
- **Drip pricing** — adding fees through the checkout process is an ACCC
  enforcement priority

## Output Format

```markdown
## Launch Review: [Feature / Product Name]

**Date:** [today]
**Reviewer context:** [ACL, Privacy Act, Spam Act, eSafety]
**Risk posture:** [from practice profile]

### Executive Summary

[2-3 sentences — overall readiness, top risks, go / go-with-changes / stop]

### Risk Register

| # | Issue | Severity | Area | Fix Required |
|---|---|---|---|---|
| 1 | [finding] | 🔴 | [s18 ACL / APP / etc.] | [specific action] |
| 2 | [finding] | 🟠 | [area] | [specific action] |

### Detailed Findings

**1. [Issue]** — 🔴 Critical
   **What:** [specific finding with reference to product feature]
   **Regulation:** [s18 ACL / ACL s54 / APP 6 / Spam Act s16]
   **Risk:** [what could go wrong — ACCC fine, OAIC investigation, user complaint]
   **Fix:** [concrete change — reword claim, add disclosure, change default setting]
   **Before launch:** Yes / Can defer / Nice to have

[repeat for each finding]

### Passes (No Issues)

- [Area] — compliant
- [Area] — compliant

### Decision

[ ] Go — all critical items resolved
[ ] Go with conditions — [list conditions]
[ ] Stop — [blocking issue]

### Next Step

[Specific action and owner]

---

**This is not legal advice.** It is a risk scan against Australian consumer
and internet law. Brief your solicitor before launch.
```

## Reference

- `/Users/max/Code/vibelaw/reference/AUSTRALIAN_LEGAL_REFERENCE.md`
- Competition and Consumer Act 2010 (Cth), Schedule 2 (ACL)
- Privacy Act 1988 (Cth)
- Spam Act 2003 (Cth)
- Online Safety Act 2021 (Cth)
- ACCC enforcement priorities: https://www.accc.gov.au
- OAIC guidance: https://www.oaic.gov.au
- `~/.claude/plugins/config/legal_au/product/CLAUDE.md` (practice profile)
