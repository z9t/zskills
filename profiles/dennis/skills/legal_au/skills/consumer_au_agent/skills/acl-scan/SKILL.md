---
name: acl-scan-au
description: >
  Agent-side ACL scan — run this against a consumer dispute, contract, or
  business interaction to identify ACL breaches and surface remedies. Checks
  consumer guarantees, misleading conduct, unfair terms, and complaint pathways.
  Operational scanner, not legal education. Use when user says "scan this for
  ACL issues", "do I have consumer rights here", "check this contract for
  unfair terms", "has this business broken the law".
argument-hint: "[describe the situation/product/contract/conduct to scan]"
---

# ACL Scan — Consumer Rights (Agent-Side)

## ⚠️ Disclaimer (Must Include in Every Output)

> **This is not legal advice.** I am an AI assistant, not a solicitor or
> barrister. This scan identifies potential breaches of the Australian Consumer
> Law (Schedule 2, Competition and Consumer Act 2010) but is not a substitute
> for professional legal advice. Consumer law remedies are fact-specific and
> may involve tribunal proceedings.
>
> I cannot be held liable for any loss or damage arising from reliance on this
> scan. The decision to pursue a remedy — and the legal strategy — is yours,
> and the liability is yours. If the matter involves significant money, complex
> liability, or court proceedings, speak to a real Australian solicitor.

## What This Does

Scans a consumer situation for ACL issues. Identifies potential breaches of
consumer guarantees, misleading conduct, and unfair contract terms. Surfaces
remedies and practical next steps. The human-facing `acl-review-au` skill
explains the law. This skill flags the risks.

## Scan Protocol

### Step 1: Establish Jurisdiction and Consumer Status

- [ ] Is the buyer a "consumer" under s3 ACL? (goods/services under $100K, or of a kind ordinarily for personal/household use)
- [ ] Is the seller a "business" (in trade or commerce)? ACL protections apply to business-to-consumer transactions
- [ ] Private sale? → ACL consumer guarantees likely don't apply. Flag this limitation
- [ ] Online purchase from overseas? → ACL may apply if seller targets Australian consumers, but enforcement is difficult. Flag this
- [ ] Which state/territory? → determines which Fair Trading agency and tribunal

### Step 2: Identify the Transaction Type

Classify the transaction — it determines which guarantees apply:

| Type | Applicable Provisions |
|---|---|
| Retail goods purchase | ss54-59 (goods guarantees) |
| Service (repair, installation, professional) | ss60-62 (services guarantees) |
| Both (e.g., supply + install) | All of the above |
| Digital product / software | s54 (acceptable quality applies) |
| Gift card / voucher | 3-year minimum expiry (national, post-1 Nov 2019) |
| Car / vehicle | ACL + state motor vehicle protections |
| Building / renovation | ACL + state Home Building Act warranties |

### Step 3: Consumer Guarantees Check

Run every applicable guarantee. For each, classify: BREACH / NO BREACH / UNCLEAR.

**Goods guarantees:**

- [ ] **s54 — Acceptable quality.** Is it faulty, broken, unsafe, didn't last a reasonable time? Consider: age, price, nature of goods, representations made. A $30 kettle lasting 13 months is different from a $3,000 fridge dying at 13 months
- [ ] **s55 — Fit for disclosed purpose.** Did the buyer tell the seller what they needed it for? Did the seller say it would work for that purpose? If so, and it doesn't — BREACH
- [ ] **s56 — Match description.** Does the product match the ad, listing, verbal description, or sample?
- [ ] **s57 — Match sample/demo.** If the buyer saw a demo or sample, does the product match?
- [ ] **s58 — Repairs and spare parts.** Is the manufacturer making spare parts and repair facilities reasonably available? (Applies to manufacturers, not retailers)
- [ ] **s59 — Express warranty.** Did the seller/manufacturer make a specific promise (written warranty, "guaranteed for X years") they're not honouring?

**Services guarantees:**

- [ ] **s60 — Due care and skill.** Was it done competently? Would a reasonable professional have done better?
- [ ] **s61 — Fit for purpose.** Did the buyer specify a purpose, and did the service fail to achieve it? Essential if the provider knew what the buyer wanted
- [ ] **s62 — Reasonable time.** Did it take way too long? Consider: the nature of the work, whether delays were communicated, whether time was of the essence

### Step 4: Classify Each Breach — Major vs Minor

For each breach identified, classify:

**Major failure indicators:**
- The buyer would not have purchased at all had they known
- The goods are substantially unfit for their normal purpose
- The goods are unsafe
- The goods are substantially different from the description/sample
- The defect cannot be remedied within a reasonable time
- Deprivation of use goes beyond reasonable inconvenience

**Minor failure:**
- Fixable within a reasonable time
- The goods are still usable in the interim
- The problem doesn't fundamentally undermine the purchase decision

**Impact on remedy:**

| Breach | Remedy Choice |
|---|---|
| Major (goods) | Buyer chooses: refund, replacement, or compensation |
| Minor (goods) | Seller chooses: repair, replace, or refund |
| Services | Provider must remedy within reasonable time. If not, buyer can get someone else and recover cost |

### Step 5: s18 — Misleading or Deceptive Conduct Check

Separate from guarantees. Scan for:

- [ ] **False claims** — any statement about the product/service that isn't true
- [ ] **Misleading impressions** — technically true words that create a wrong overall impression (e.g., "$29.99" in huge font, "+$40 setup fee" in tiny font)
- [ ] **Silence** — did the business fail to disclose something important? If the missing info would have changed the buyer's decision, possible s18 breach
- [ ] **"Free" claims** — if you have to buy something else to get the "free" item, it's not free. Misleading
- [ ] **Comparison claims** — "better than X", "cheaper than Y". Are they like-for-like and current?
- [ ] **Scarcity claims** — "only 3 left", "sale ends tonight". Are they accurate?
- [ ] **Reviews/testimonials** — are they genuine? From real customers? Incentivised reviews disclosed?

Key: **s18 analysis is about the overall impression on the target audience** — not literal parsing.

### Step 6: Unfair Contract Terms Check (if there's a written contract/ToS)

- [ ] Is this a **standard-form contract**? (take it or leave it, no negotiation)
- [ ] Is the buyer a **consumer** (under $100K, personal use)? OR a **small business** (≤100 employees, <$10M turnover, contract under $300K or $1M for multi-year)?
- [ ] If yes to both, scan for terms that:
  - Cause significant imbalance in rights
  - Are not reasonably necessary to protect legitimate interests
  - Would cause detriment if enforced

**Red flags:** one-sided termination, auto-renewal without notice, unilateral price variation,
unlimited liability caps for the business, broad indemnities, "entire agreement" clauses that
override pre-contract representations.

### Step 7: Defences and Exceptions the Business Might Raise

- [ ] **"The buyer changed their mind"** — valid. No ACL right to refund for change of mind
- [ ] **"The buyer misused the product"** — valid. ACL doesn't cover damage from abnormal use
- [ ] **"The buyer knew about the fault"** — valid. Inspected and accepted known defects
- [ ] **"It's a private sale"** — valid. ACL doesn't apply to individual-to-individual sales
- [ ] **"It's been too long"** — partly valid. No fixed time limit in ACL, but the defect must
  have been present at time of supply. Wear and tear is not a defect
- [ ] **"It's an auction"** — partly valid. ACL may not apply to auction sales (depends on the
  auction type and state legislation)

### Step 8: Remedies Summary

For each identified breach, specify:
1. What the buyer is entitled to (refund/replacement/repair/compensation)
2. Who must provide it (retailer, manufacturer, or service provider)
3. The practical next step (script, contact method, escalation)

### Step 9: Escalation Pathway

Map the complaint pathway for the buyer's state:

| Step | Action | Cost |
|---|---|---|
| 1 | Contact business in writing — cite ACL, state remedy sought | Free |
| 2 | State Fair Trading complaint | Free |
| 3 | NCAT/VCAT/QCAT application | ~$50-250 |
| 4 | Court (for large claims) | Legal fees apply |

Note: ACCC does NOT handle individual complaints. Refer to state Fair Trading.

### Step 10: Red Flags That Need a Real Solicitor

Flag these immediately — don't try to resolve through self-help:

- Injury or death from defective product → product liability, possible negligence claim
- Large financial loss (> tribunal jurisdiction limit)
- Multiple consumers affected (class action potential)
- The business is insolvent or has disappeared
- Cross-border issues (overseas seller, no Australian presence)
- The business is threatening legal action back

## Output Format

```markdown
## ACL Scan: [Situation]

**Consumer status:** [Consumer / Not a consumer — because ...]
**Transaction type:** [Goods / Services / Both]
**State:** [NSW / VIC / etc.]

### Breaches Found

| # | Provision | What | Severity | Remedy |
|---|---|---|---|---|
| 1 | s54 | [description] | Major | Refund — buyer's choice |
| 2 | s18 | [description] | — | Damages/compensation potential |

### Detailed Findings

**1. [Provision] Breach**
   **Facts:** [what happened — factual, no commentary]
   **Analysis:** [why this meets the legal test — cite elements]
   **Business position:** [what they're saying, and whether it's defensible]
   **Remedy:** [what buyer is entitled to, who must provide it]

### Defences to Watch For
- [ ] [Business may argue X — this is / is not a valid defence because ...]

### No Breach Found
- [sections checked, no issue found — e.g., s55 — product matched disclosed purpose]

### Next Steps
1. [Immediate action — what to say, who to contact, script]
2. [If refused — Fair Trading complaint details for this state]
3. [Escalation — tribunal, relevant forms/websites]

### Red Flags
[Any issues that need a solicitor — injury, large claim, insolvency, threats]

---

**This is not legal advice.** It is an ACL risk scan. The decision to pursue
any remedy is yours. Brief a solicitor before filing proceedings.
```

## Reference

- `/Users/max/Code/vibelaw/au/reference/CONSUMER_LAW.md` — full ACL reference
- `/Users/max/Code/vibelaw/au/reference/AUSTRALIAN_LEGAL_REFERENCE.md`
- Competition and Consumer Act 2010 (Cth), Schedule 2: https://www.austlii.edu.au/au/legis/cth/consol_act/caca2010265/
- ACCC: https://www.accc.gov.au
