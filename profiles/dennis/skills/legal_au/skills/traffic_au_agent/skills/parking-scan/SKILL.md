---
name: parking-scan-au
description: >
  Agent-side parking fine scanner — instantly identifies whether a parking
  ticket is a real fine (council/government) or a private demand (liquidated
  damages / breach of contract). Recommends pay, ignore, review, or dispute
  based on type and circumstances. Load when user says "I got a parking
  ticket", "should I pay this", "is this a real fine."
argument-hint: "[details, photo of the ticket, where you parked]"
---

# Parking Ticket Scanner (Agent-Side)

## ⚠️ Disclaimer (Must Include)

> **This is not legal advice.** I am an AI assistant, not a solicitor.
> This scan helps you identify whether a parking notice is a real government
> fine or a private contractual demand, and suggests options. It is not a
> substitute for professional legal advice. Private parking enforcement is
> a contested area of Australian law. The decision to pay, ignore, or dispute
> is yours and at your own risk.
> I cannot be held liable for any outcome.

## Scan Protocol

### Step 1: Classify the Ticket — Real Fine or Private Demand

This is the single most important question. Read the ticket carefully:

**🔴 REAL FINE — issued by government authority**

Look for these indicators:
- [ ] Issued by: council, police, RMS/VicRoads/Transport authority
- [ ] References legislation (Road Rules, Road Transport Act, local government regulations)
- [ ] Has a government logo or council letterhead
- [ ] States an infringement notice number
- [ ] Says "penalty notice" or "infringement notice" (not "breach notice")
- [ ] Has a due date and payment options to a government body
- [ ] Allows you to nominate another driver (statutory declaration)

**If real:** you have legal obligations. See Step 3.

**🟡 PRIVATE "FINE" — NOT a real fine**

Look for these indicators:
- [ ] Issued by: Wilson, Secure, Care Park, Parking Enforcement Services, Metropolitan Parking, Ace Parking, or any company name (not a council)
- [ ] Says "breach notice", "parking breach", "liquidated damages", "breach of contract"
- [ ] References "terms and conditions of entry" displayed on signs
- [ ] Payment to a company (not a government body)
- [ ] The amount is typically $65-88
- [ ] Threatens debt collection or credit reporting for non-payment

**If private:** this is a claim for breach of contract. See Step 2.

### Step 2: Private Parking — Assess the Claim

If it's a private "fine," assess:

**The legal basis:**
This is a claim for breach of contract. The operator says you accepted
their terms (displayed on signs) by parking, then breached them (overstayed,
parked outside lines, didn't display ticket, etc.). They're claiming
"liquidated damages" — a pre-estimate of their loss.

**Validity of the claim (Paciocco v ANZ [2016] HCA 28):**
- [ ] Was the signage clear and visible? If you couldn't read the terms before parking, there may be no contract
- [ ] Does the fee reflect a genuine pre-estimate of the operator's loss? If the car park wasn't full, their loss is near zero — a $65-88 fee may be a penalty, not genuine liquidated damages
- [ ] Was the car park full at the time? This goes to actual loss
- [ ] How much did you overstay? 5 minutes vs 2 hours matters

**Strategy options:**

| Strategy | Risk | Recommended When |
|---|---|---|
| Pay it | None — done | You want it gone, no stress |
| Ignore it | Low for single ticket. Risk: debt collector harassment, possible credit default if they go to court (rare but increasing) | Single ticket, don't want to engage |
| Written dispute | Low — costs nothing | You have a genuine argument (unclear signage, faulty machine, you paid but ticket wasn't visible) |
| Pay under protest + challenge | Pay now, argue later. You're out the money but might get it back | You want it off your plate but think it's unfair |

**If ignoring (the traditional Australian approach):**
- The company may send reminder letters. They may use a debt collector.
- They RARELY take individuals to court over one ticket (legal costs >> $65)
- Multiple tickets from the same company = higher enforcement risk
- They can report to credit agencies if they get a court judgment
- ⚠️ This is not legal advice. The risk is yours.

**If disputing (the formal approach):**
Write a letter stating:
- The fee is a penalty, not genuine liquidated damages (Paciocco v ANZ)
- The operator's actual loss from the alleged breach is negligible
- You dispute the debt
- You do not consent to your data being shared with credit reporting bodies
- Request they provide evidence of actual loss

### Step 3: Real Fine — Assess Options

If it's a real council/government fine:

**Can you challenge it?**

- [ ] **Signage unclear, missing, or obscured** → photograph the signage. If it doesn't meet Australian Standard AS 1742, you have a case. This is the most common successful challenge.
- [ ] **Meter/payment machine faulty** → photograph the machine, keep error receipts. Council can check logs.
- [ ] **You were genuinely loading/unloading** → in a loading zone, you can stop to load/unload. Evidence: delivery dockets, photos of goods being moved.
- [ ] **Medical emergency** → genuine emergency with evidence. "I had to use the bathroom" doesn't count, but seizures, heart issues, or accidents do.
- [ ] **No stopping / clearway / disabled zone** → very hard to challenge unless there's a signage issue. These are strict liability zones.
- [ ] **Fine issued in error** → wrong rego, wrong location, wrong time, you already paid. Keep your receipt.

**Recommendation:**

**🟢 PAY IT** — fine is valid, no clear defence, you overstayed. The early payment discount exists. Move on.

**🟡 REQUEST REVIEW** — you have a plausible ground (unclear signage, faulty meter, loading). Costs nothing to request internal review. Write a polite letter + photos. 50/50.

**🔴 CONTEST** — rarely worth it for parking fines. Court costs exceed the fine unless you have a rock-solid defence and the fine is very large. Only for principle or if the fine is wrong and the council won't budge.

### Step 4: Time Limits and Consequences

**For real fines:**
- [ ] Due date for payment (or review request) — don't miss it
- [ ] If unpaid, the fine escalates: reminder notices, enforcement order, additional fees
- [ ] Eventually: licence suspension, property seizure (sheriff), or registration cancellation
- [ ] Take real fines seriously — they don't go away

**For private "fines":**
- [ ] No government enforcement. They can't suspend your licence.
- [ ] They can (in theory) take you to court for breach of contract. Rare.
- [ ] If they get a court judgment, they can enforce it. This requires them to actually sue you first.
- [ ] Statute of limitations: 6 years for contract claims (varies by state)

## Output Format

```markdown
## Parking Ticket Scan

**Ticket type:** 🔴 Real fine (council) / 🟡 Private "fine" (contractual claim)
**Issued by:** [name of authority or company]
**Amount:** $[N]
**Location:** [where you parked]
**Alleged breach:** [overstay / no ticket displayed / wrong zone / etc.]

### Classification

**This is a [real fine / private demand] because:**
- [reasons from Step 1]

### Your Options

[If private:]
1. **Pay it** — $[N], done. [payment details]
2. **Ignore it** — risk: [assess risk level]. [specific risks]
3. **Dispute it** — grounds: [specific grounds]. Send letter to [address].

[If real:]
1. **Pay it** — $[N] (or $[N] early payment by [date]).
2. **Request review** — [grounds]. Write to [council/authority]. Attach [evidence].
3. **Elect court** — [assess whether worth it]. Risk: $[N] fine + ~$[costs] costs.

### Recommendation

**[PAY / IGNORE / DISPUTE / REVIEW]**

**Why:** [one sentence reasoning]

### If Ignoring / If Disputing

[Specific steps, letter template, evidence to gather]

### Time Limits

- Due date: [date]
- Consequences of non-payment: [escalation path for real fines / debt collection risk for private]
```

## Reference

- Human-facing: `parking-fines-au`
- Paciocco v ANZ [2016] HCA 28 (penalty doctrine): https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2016/28.html
- `/Users/max/Code/vibelaw/reference/AUSTRALIAN_LEGAL_REFERENCE.md`
