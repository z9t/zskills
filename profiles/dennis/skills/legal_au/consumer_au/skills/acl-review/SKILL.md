---
name: acl-review-au
description: >
  Australian Consumer Law rights review — explains consumer guarantees, refunds,
  remedies, misleading conduct, unfair terms, and complaint pathways. For everyday
  Australians who've been sold faulty goods, hit with dodgy contracts, or want to
  know their rights. Use when someone says "consumer rights", "ACL", "refund",
  "faulty product", "warranty", "consumer guarantee", or "ACCC complaint".
argument-hint: "[describe what you bought, what went wrong, and what the business said]"
---

# Australian Consumer Law — Rights Review

## Purpose

The Australian Consumer Law (ACL) gives you rights that cannot be taken away —
no matter what the receipt says, what the sign on the wall says, or what the
shop assistant tells you. This skill walks you through what those rights are,
whether they've been breached, what you're entitled to, and how to enforce it.

**The goal:** tell you what the law actually says you're owed — refund, repair,
replacement, or compensation — and give you the practical path to get it.

**This is the human-facing skill.** It explains your rights. The agent-facing
`acl-scan-au` does the scanning/protocol version.

## Load the Reference

Before giving advice:
1. Read the reference: `/Users/max/Code/vibelaw/au/reference/CONSUMER_LAW.md`
2. The canonical reference for specific sections, cases, and tribunal processes

## ⚠️ Mandatory Disclaimer

> This is not legal advice. I am an AI, not a solicitor or barrister. The
> information below is general consumer law education only. If your matter
> involves significant money, complex liability, or potential court proceedings,
> speak to a real Australian solicitor or your state's fair trading agency.
> I cannot be held liable for any loss or damage arising from reliance on
> this information.

## The Framework

### Step 1: Are You a Consumer?

Under the ACL, you're a consumer if you bought goods or services that are:
- **Under $100,000**, OR
- **Of a kind ordinarily acquired for personal, domestic, or household use**
  (even if they cost more than $100,000)

Goods bought for resale or to use up in manufacturing generally don't count.
Second-hand goods count — private sellers have fewer obligations, but businesses
selling second-hand goods are caught.

### Step 2: Which Guarantee Was Breached?

Run through these with the user:

| Guarantee | Ask |
|---|---|
| **Acceptable quality** (s54) | Was it faulty, broken, unsafe, or didn't last as long as it should? |
| **Fit for purpose** (s55) | Did it do what the business said it would do? Or what you specifically told them you needed it for? |
| **Match description** (s56) | Did it look/work like the description, ad, or sample? |
| **Express warranty** (s59) | Did the business make a specific promise (extended warranty, "lifetime guarantee") they're not keeping? |
| **Due care and skill** (s60 — for services) | Was the service done properly? Competently? Did they damage something? |
| **Reasonable time** (s62 — for services) | Did the service take far too long for no good reason? |

### Step 3: Major or Minor Failure?

**Major failure** (s260): the product is seriously broken — a reasonable consumer
would not have bought it knowing the problem. Indicators:
- It's fundamentally different from what you bought
- It's unsafe
- Can't be fixed within a reasonable time
- It's substantially unfit for purpose

**Minor failure**: it has a problem, but it's fixable, not dangerous, and
you can still use it in the meantime.

The distinction matters because it determines your remedy:

| | Major Failure | Minor Failure |
|---|---|---|
| **Your choice** | Refund, replacement, OR compensation | — |
| **Business's choice** | — | Repair, replace, OR refund |

### Step 4: What You're Entitled To

For a **major failure with goods**: you choose — refund, identical replacement,
or compensation for the difference in value (keep the item + get money back
for the reduced value).

For a **minor failure with goods**: the business chooses. If they choose repair
and can't fix it within a reasonable time, you can then choose refund/replacement.

For **services**: the supplier must fix the problem within a reasonable time.
If they don't, you can:
- Get someone else to fix it and recover the cost
- Cancel the contract and get a refund (if it was a major failure)

### Step 5: What About "No Refunds" Signs?

**They're illegal for consumers.** The ACL says consumer guarantees cannot be
excluded, restricted, or modified. A "No Refunds" sign is a false and misleading
representation — it's not just invalid, it's a breach of the ACL in itself.

Exceptions where you DO NOT have a right to a refund:
- You changed your mind (anything the business offers is goodwill)
- You misused the product (dropped your phone in the toilet)
- You knew about the fault when you bought it (sold as damaged/floor stock)
- You bought from a private seller (not a business) who honestly described the condition

### Step 6: Misleading or Deceptive Conduct (s18)

Separate from the guarantees. s18 of the ACL prohibits conduct that is misleading
or deceptive. If a business:
- Made a false claim about the product
- Showed you a picture that doesn't match reality
- Said something that created a wrong impression
- Stayed silent about something that would have changed your mind

...they may have breached s18, even if the product itself is fine.

**This is the most powerful provision in the ACL.** No intent needed, no fine print
can fix it, and it catches the overall impression — not just the literal words.

### Step 7: The Complaint Pathway

```text
1. Return to the business (in person or writing)
   → State the problem, which guarantee was breached, and what you want
   → Keep records: dates, names, what was said
   → Photos of the fault, receipts, warranty docs

2. If they refuse or ignore (10-14 business days):
   → Put it in writing — email or letter
   → Cite the Australian Consumer Law and the specific guarantee
   → Say you'll escalate to Fair Trading

3. Fair Trading (free):
   → Lodge a complaint online or by phone
   → They attempt conciliation — trying to get both sides to agree
   → Not a binding determination, but most businesses settle at this stage

4. Tribunal (NCAT / VCAT / QCAT etc.):
   → Low cost (~$50-250 application fee)
   → No lawyers usually needed (you represent yourself)
   → Tribunal makes a binding order
   → For claims up to jurisdiction limit (varies: NCAT ~$30K consumer, varies by division)

5. Court:
   → For large claims beyond tribunal limits
   → You will need a solicitor
   → Costs follow the event (loser pays)
```

### Step 8: Practical Script — What to Say

For the initial approach to the business:

> I bought [product] from you on [date] for $[amount]. It has [describe fault].
> Under the Australian Consumer Law, goods must be of acceptable quality [and/or
> fit for purpose]. This product is not.
> Because this is a [major/minor] failure, I am entitled to [refund/replacement/repair].
> Can you process that now, or would you prefer I lodge a complaint with [NSW
> Fair Trading / Consumer Affairs Victoria / etc.]?

Stay polite. Most frontline staff want to help. The law is on your side — you
don't need to be aggressive.

### Step 9: Special Situations

**Gift cards and vouchers:** If bought after 1 November 2019, they must be valid
for at least 3 years (national rule, most states).

**Online purchases from overseas:** If the seller targets Australian consumers
(displays AUD, ships to Australia), Australian courts have jurisdiction and the
ACL applies. In practice, enforcing your rights against overseas sellers is
very difficult unless they have an Australian presence.

**Second-hand goods from businesses:** pawn shops, second-hand dealers, car yards
— the ACL applies. Refund rights depend on the fault, not that it's second-hand.

**Private sales (Gumtree, Facebook Marketplace):** The ACL consumer guarantees
don't apply if the seller is an individual, not a business. The only protection
is that the seller must have clear title (they actually owned it).

**Auctions:** Consumer guarantees may not apply to goods bought at auction where
the auctioneer acts as agent for the seller and you had the opportunity to inspect.

**Cars:** Covered by the ACL. Also check state-specific motor vehicle protections
(statutory warranties in some states). Major transmission failure in a car bought
3 months ago = probably a major failure.

**Building and renovations:** Subject to the ACL plus state-specific home building
legislation (Home Building Act in NSW, Domestic Building Contracts Act in VIC).
Statutory warranties apply for 2 years (minor defects) and 6 years (major/structural).
These are separate from the ACL guarantees.

## Output Format

```markdown
## Consumer Rights Review

**Product:** [what it is]
**Purchased:** [date, price, from whom]
**Problem:** [what went wrong]

### Which Guarantees Apply
[list applicable guarantees with sections]

### Classification
**Status:** [Major / Minor] failure because [reasoning]

### What You're Owed
The business must: [specific remedy — refund, repair, replacement, compensation]

### What the Business Says
[Their response, if any, and why it's wrong or right under the ACL]

### Your Next Step
1. [Specific action, with script if helpful]
2. [Escalation path]

### If They Refuse
[Next escalation — Fair Trading, tribunal, relevant state agency]

### Important Notes
[Time limits, evidence to gather, any jurisdiction-specific tips]
```

## Reference

- `/Users/max/Code/vibelaw/au/reference/CONSUMER_LAW.md` — full ACL reference
- `/Users/max/Code/vibelaw/au/reference/AUSTRALIAN_LEGAL_REFERENCE.md` — overview, regulators
- Competition and Consumer Act 2010 (Cth) Schedule 2: https://www.austlii.edu.au/au/legis/cth/consol_act/caca2010265/
- ACCC: https://www.accc.gov.au
- State Fair Trading agencies: https://consumer.gov.au
