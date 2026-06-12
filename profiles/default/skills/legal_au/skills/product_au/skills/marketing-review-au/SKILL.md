---
name: marketing-review-au
description: >
  Deep-dive review of marketing claims against s18 ACL and ACCC enforcement
  priorities. Covers the TPG dominant impression test, claim substantiation
  (including s219 ACCC substantiation notices), high-risk claims (best/leading/#1,
  health claims and TGA regulation, environmental/greenwashing, price claims,
  competitor comparisons), influencer and UGC disclosure obligations, fine print
  disclaimers, visual claims, and ACCC penalty exposure (up to $50M per
  contravention). Use when someone says "marketing review", "check our ad copy",
  "review this campaign", "are these claims OK", or "ACCC marketing check".
argument-hint: "[paste or describe the marketing material / ad / campaign / claim]"
---

# Marketing Claims Review (Australia)

## Purpose

Marketing claims are the single highest-risk area under the Australian Consumer Law.
Section 18 prohibits misleading or deceptive conduct — no intent required, strict
liability, and the ACCC actively enforces against online and traditional advertising.
A single misleading claim can trigger penalties of up to $50 million per contravention
for companies, corrective advertising orders, and director disqualification.

This skill provides a structured review of marketing claims against ACL s18, ACCC
enforcement priorities, and specific high-risk claim categories. It is more detailed
than `quick-check-au` and focused exclusively on marketing rather than the broader
product launch context covered by `launch-review-au`.

**The standard:** What would an ordinary, reasonable member of the target audience
understand from the overall impression? Not what you intended. Not what the fine
print says. The dominant impression.

## Load the Reference

Before reviewing, read:

1. `/Users/max/Code/vibelaw/au/reference/CONSUMER_LAW.md` — ACL provisions, s18
   analysis, key misleading conduct cases, ACCC enforcement tools
2. `/Users/max/Code/vibelaw/au/reference/BUSINESS_COMMERCIAL.md` — competition law,
   contract principles, broader statutory context
3. The practice profile at `~/.claude/plugins/config/legal_au/product/CLAUDE.md`
   → `## Marketing tolerance` and `## Consumer-facing posture`

If the practice profile doesn't exist, say:

> I need your marketing risk posture first. Run the cold-start interview or tell me:
> - Who is your target audience (consumers, businesses, vulnerable groups, children)?
> - What is your approach to marketing claims (conservative — only provable facts /
>   balanced — reasonable puffery OK / aggressive — push the envelope)?
> - What substantiation do you have for your key claims?
> - What markets do you advertise in (Australia only, or also international)?
>
> I'll calibrate the review from there.

## The Review Framework

### 1. The TPG Test — Dominant Impression

The foundational principle of Australian misleading conduct law comes from
*ACCC v TPG Internet* [2013] HCA 54. The High Court held that the question is
whether the **dominant message** of the advertisement is misleading — not whether
each individual statement is technically true. Fine print cannot correct a
misleading headline.

**The TPG test in practice:**

1. Identify the dominant message — what does the ad say at first glance?
2. Would an ordinary, reasonable member of the target audience be misled by
   that dominant message?
3. Does fine print, a disclaimer, or a qualification correct it? If the correction
   requires the consumer to read small text that contradicts the headline, the
   ad is misleading — regardless of the fine print.

**Application checklist:**

| Element | Question |
|---|---|
| Headline | What is the dominant takeaway? |
| Visuals | What do images, icons, or layout communicate? |
| Fine print | Does it contradict, limit, or materially change the headline message? |
| Asterisks | What do they link to? Is the qualification prominent enough? |
| Overall net impression | After consuming the entire ad, what does the consumer think they're getting? |

**Key cases beyond TPG:**

- *ACCC v Reckitt Benckiser* [2016] FCAFC 181 — Nurofen "specific pain" range.
  Identical formulation, different packaging for migraine, back pain, period pain.
  The overall impression was that each targeted a specific pain when they did not.
  $6 million penalty.

- *ACCC v Coles* [2014] FCA 1405 — "Baked Today, Sold Today" bread was par-baked
  offshore months earlier. The dominant message was freshness and local baking.
  $2.5 million penalty.

- *ACCC v Lux Distributors* [2013] FCAFC 90 — "Free" maintenance checks were really
  sales visits for expensive vacuum cleaners. The dominant impression was a genuine
  free service.

### 2. Substantiation — Can You Prove It?

Section 219 of the ACL gives the ACCC the power to issue a **substantiation notice**
requiring a business to produce evidence supporting any claim. Failure to substantiate
is itself a breach.

**Before making any claim, ask:**

- What evidence supports this claim?
- Is the evidence current? (At the time the claim is made, not when the evidence
  was collected)
- Is the evidence independent? (Internal data is weaker than third-party validation)
- Would the evidence hold up if the ACCC issued a s219 notice?
- Has the claim been tested with the target audience? (What do they actually
  understand?)

**Substantiation risk levels:**

| Risk | Evidence Standard |
|---|---|
| 🟢 Low | Claim is objectively verifiable, evidence is current, independent, and published |
| 🟡 Medium | Claim is based on internal data or methodology that could be challenged |
| 🔴 High | Claim cannot be substantiated, or evidence is outdated, cherry-picked, or anecdotal |

### 3. High-Risk Claims — Specific Categories

#### 3a. Superlatives — "Best", "Leading", "#1", "Australia's Favourite"

These are not safe puffery in Australia. They are factual claims that need
substantiation.

| Claim | What You Need |
|---|---|
| "Best" | Objective criteria, independent testing, current data |
| "Leading" | Market share data, industry rankings |
| "#1" | Verifiable ranking from a recognised source |
| "Australia's favourite" | Consumer survey data, statistically significant |
| "Award-winning" | Actual award, named, current (not from 2012) |

**If you cannot substantiate:** Downgrade to opinion ("We believe this is the best
widget") or remove the superlative. Note that even opinion claims can mislead if
presented as fact.

#### 3b. Health Claims — TGA Regulation

Health claims are separately regulated by the **Therapeutic Goods Administration (TGA)**
under the *Therapeutic Goods Act 1989 (Cth)*. The TGA regulates therapeutic goods —
products that claim to prevent, diagnose, cure, or alleviate disease or injury.

**Therapeutic goods vs. cosmetics/food:**

- **Therapeutic claims:** "Treats eczema", "reduces inflammation", "boosts immunity",
  "kills bacteria", "relieves pain" → TGA regulated, require evidence and possibly
  listing/registration on the ARTG.
- **Non-therapeutic claims:** "Moisturises skin", "cleans gently", "smells nice" →
  not TGA regulated but still subject to s18 ACL.

**High-risk health claims checklist:**

- Does the claim suggest a therapeutic benefit?
- Is the product listed/registered on the ARTG if required?
- Does the claim comply with the Therapeutic Goods Advertising Code?
- Are testimonials about health outcomes backed by evidence?

**ACCC enforcement:** The ACCC coordinates with the TGA on health claims. Multiple
actions against complementary medicines and health devices for unsubstantiated claims.

#### 3c. Environmental Claims — Greenwashing (ACCC Priority)

The ACCC has identified environmental claims as an **enforcement priority** and has
taken action against major brands.

**Key cases:**

- *ACCC v Clorox* (Glad bags) — "ocean plastic" claims misleading. The bags were not
  made from ocean plastic. $825,000 in penalties.
- *ACCC v Kimberly-Clark* — "biodegradable" wipes claims. The wipes did not biodegrade
  in landfill conditions. $200,000 in penalties.

**Greenwashing risk checklist:**

| Claim | What You Need |
|---|---|
| "Sustainable" | Define what you mean. What is the basis? |
| "Eco-friendly" | Against what standard? What makes it eco-friendly? |
| "Biodegradable" | Under what conditions? How long? Landfill or compost? |
| "Carbon neutral" | Certified by whom? What offsets? Are they additional? |
| "Recyclable" | Is it actually recyclable in Australian kerbside systems? |
| "Made from recycled materials" | What percentage? Pre- or post-consumer? |
| "Green", "natural", "clean" | These are vague. Substantiate or remove. |

**The ACCC's 8 principles for environmental claims** (from ACCC guidance):
1. Be honest and truthful
2. Have evidence to back up your claims
3. Don't hide important information
4. Use clear and easy-to-understand language
5. Don't use vague or broad terms without qualification
6. Make sure visual elements don't mislead
7. Be specific about the environmental benefit
8. Consider the whole product lifecycle

#### 3d. Price Claims — "Was/Now", RRP, "Sale"

| Claim Type | Requirements |
|---|---|
| "Was $X, now $Y" | The "was" price must have been the genuine selling price for a reasonable period immediately before the sale. Not an inflated price never actually charged. |
| RRP comparison | The RRP must be the genuine recommended retail price. If the product is always sold below RRP, the comparison misleads. |
| "Sale" or "Clearance" | Must be a genuine reduction. Not a permanent discount. |
| "Lowest price" | Must be verifiably the lowest price in the market. |
| "Save $X" | The saving must be genuine and calculable. |

**ACCC guidance:** The "was" price should be the price at which the product was
offered for a reasonable period immediately before the sale period. A product
offered at the "was" price for one day before a three-month "sale" is not genuine.

#### 3e. Competitor Comparisons

| Requirement | Detail |
|---|---|
| Like-for-like | Compare the same product features, specifications, and terms |
| Current | Data must be current at the time of the claim |
| Fair basis | Don't cherry-pick attributes where you're strong while ignoring where you're weak |
| Identifiable | If comparing to a specific competitor, the basis must be clear |
| Not disparaging | Don't make false or misleading statements about competitors (also s18) |

### 4. Influencer and UGC Disclosure

#### 4a. Influencer Marketing

The ACCC expects clear, prominent, and platform-appropriate disclosure of commercial
relationships between brands and influencers.

**Requirements:**

- **Clear:** The disclosure must be unambiguous. #ad or #sponsored are acceptable.
  #spon, #collab, #thanksBrand are not clear enough.
- **Prominent:** Visible without clicking "more" or expanding text. Should be early
  in the post or caption, not buried in a hashtag cluster.
- **Platform-appropriate:** Different platforms have different norms. On Instagram,
  the disclosure should be in the first two lines of the caption (before the "more"
  cut-off). On TikTok, it should be on-screen text, not just in the caption.

**When disclosure is required:**

- The influencer received payment, free product, or any benefit
- There is an ongoing commercial relationship
- The influencer is an employee, director, or brand ambassador
- The brand has any control over the content

#### 4b. User-Generated Content and Reviews

Online reviews are an ACCC focus. The ACCC has published specific guidance.

**Prohibited conduct:**

- Posting fake reviews (including having employees or agencies post reviews)
- Paying for reviews without disclosure
- Selectively publishing positive reviews while suppressing negative ones
- Offering incentives for positive reviews without disclosure
- Editing reviews to change their meaning

**Best practices:**

- Have a review moderation policy that is transparent
- Publish all genuine reviews — positive, negative, and neutral
- Clearly disclose if reviews are incentivised
- Do not allow staff to review their own products without disclosure
- Do not review competitors' products

### 5. Fine Print and Disclaimers

**The TPG rule:** Fine print cannot fix a misleading headline.

**Additional principles:**

- Disclaimers must be prominent enough that the consumer actually sees them
- Asterisks must clearly link to the qualification — not to multiple different
  qualifications with confusing cross-references
- The more significant the qualification, the more prominent it must be
- A disclaimer that says "this is not legal advice" does not fix misleading legal
  content (but we include it anyway — with good reason)
- "Terms and conditions apply" without specifying the key terms is unlikely to
  cure a misleading impression

### 6. Visual Claims

Images are claims. If a product image shows something the product does not include
or does not look like, that is a misleading claim under s18.

- **Food products:** Serving suggestion must be disclosed if image shows items
  not included
- **Product images:** Must accurately represent the product — colour, size, included
  accessories
- **Before/after images:** Must be genuine, not digitally altered to exaggerate results
- **Lifestyle imagery:** The lifestyle depicted must be reasonably associated with
  the product

### 7. ACCC Penalty Exposure

The penalties for breaching the ACL are substantial.

**Maximum penalties (per contravention):**

| Entity | Amount |
|---|---|
| Body corporate | The greater of $50 million, 3× the value of the benefit obtained, or (if benefit cannot be determined) 30% of annual turnover during the period |
| Individual | $2.5 million |

**Additional remedies:**

- Injunctions to stop the conduct
- Corrective advertising orders (at the company's expense)
- Disqualification orders for directors and officers
- Non-punitive orders (compliance programs, community service orders)
- Redress for non-party consumers
- Adverse publicity orders
- Court enforceable undertakings

**Multiple contraventions:** Each misleading claim, each publication, each platform
can be a separate contravention. A multi-channel campaign with several claims can
expose a company to penalties well in excess of $50M.

## Output Format

```markdown
## Marketing Review: [Campaign / Ad / Claim]

**Date:** [today]
**Reviewer context:** ACL s18, ACCC enforcement priorities
**Risk posture:** [from practice profile]

### Executive Summary

[2-3 sentences — overall risk, top issues, recommended actions]

### Claim-by-Claim Analysis

| # | Claim | Dominant Impression | Substantiation | Risk | Action |
|---|---|---|---|---|---|
| 1 | "[claim text]" | [what consumer takes away] | [evidence available] | 🟢/🟡/🔴 | [keep/adjust/remove] |

### High-Risk Claims Detail

**[Claim] — 🔴 High Risk**

- **The claim:** "[exact text]"
- **Dominant impression:** [what a reasonable consumer would understand]
- **TPG problem:** [does fine print or qualification contradict the dominant message?]
- **Substantiation:** [what evidence exists? Is it sufficient?]
- **ACCC precedent:** [relevant case or enforcement action]
- **Penalty exposure:** [estimated — describe basis]
- **Recommendation:** [remove / rephrase / substantiate before use]

[Repeat for each high-risk claim]

### Medium-Risk Items

| # | Claim | Issue | Fix |
|---|---|---|---|

### Passes (No Issues)

- [Claim] — substantiated and clear
- [Claim] — within acceptable puffery

### Influencer / UGC Check

- [ ] Commercial relationships disclosed
- [ ] Disclosure prominent and platform-appropriate
- [ ] Reviews genuine and unedited
- [ ] No fake or incentivised-undisclosed reviews

### Visual Claims Check

- [ ] Product images match actual product
- [ ] Serving suggestions disclosed
- [ ] Before/after images genuine

### Decision

[ ] Approved — all claims substantiated and clear
[ ] Approved with changes — [list required changes]
[ ] Not approved — [blocking issues requiring legal review]

### Next Steps

[Specific actions, owners, and deadlines]

---

**This is not legal advice.** It is a marketing claims review against Australian
consumer law provisions and ACCC enforcement priorities. Brief your solicitor
before launching any campaign with identified risks.
```

## Reference

- `/Users/max/Code/vibelaw/au/reference/CONSUMER_LAW.md`
- `/Users/max/Code/vibelaw/au/reference/BUSINESS_COMMERCIAL.md`
- Competition and Consumer Act 2010 (Cth), Schedule 2 (ACL), ss 18, 219, 224
- Therapeutic Goods Act 1989 (Cth) — TGA regulation of therapeutic claims
- ACCC enforcement priorities: https://www.accc.gov.au
- ACCC environmental claims guidance: https://www.accc.gov.au/business/advertising-and-promotions/environmental-claims
- ACCC influencer guidance: https://www.accc.gov.au/business/advertising-and-promotions/influencer-advertising
- ACCC online reviews guidance: https://www.accc.gov.au/business/advertising-and-promotions/online-reviews
- *ACCC v TPG Internet* [2013] HCA 54: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2013/54.html
- *ACCC v Reckitt Benckiser* [2016] FCAFC 181: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/FCAFC/2016/181.html
- *ACCC v Coles* [2014] FCA 1405: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/FCA/2014/1405.html
- `~/.claude/plugins/config/legal_au/product/CLAUDE.md` (practice profile)
