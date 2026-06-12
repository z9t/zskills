---
name: litigation-risk-scan-au
description: >
  Agent-side pre-filing litigation risk scan — checks limitation periods,
  costs exposure (loser pays), jurisdiction, prospects, and Calderbank strategy.
  Operational scanner for Australian civil litigation. Use before commencing
  or defending proceedings, or when user says "litigation risk check", "should
  I sue", "costs exposure", "pre-filing assessment".
argument-hint: "[describe the dispute — who, what happened, when, how much is at stake, which state]"
---

# Litigation Risk Scan — Pre-Filing Assessment (Agent-Side)

## ⚠️ Disclaimer (Must Include in Every Output)

> **This is not legal advice.** I am an AI assistant, not a solicitor or
> barrister. This scan identifies potential risks in Australian civil
> litigation but is not a substitute for professional advice. Australian
> litigation carries significant costs risk — the loser generally pays the
> winner's costs. Brief a litigation solicitor before filing or defending.

## What This Does

Scans a potential claim for litigation risk. Checks limitation periods, costs
exposure (the single biggest AU-specific risk), jurisdiction, prospects, and
settlement strategy. The human-facing `matter-intake-au` skill explains the
framework. This skill flags the risks.

## Scan Protocol

### Step 1: Identify Cause of Action

- [ ] What is the legal basis for the claim?
  - Breach of contract? → 6 years limitation, standard costs
  - Negligence (personal injury)? → 3 years, discoverability
  - Defamation? → 1 year, concerns notice required, no damages for non-economic loss unless serious harm
  - ACL s18 misleading conduct? → 6 years, FCA or state Supreme
  - Property dispute? → 12-15 years depending on state
  - Equity (unconscionable conduct, breach of fiduciary duty)? → by analogy to statute

- [ ] Is there more than one cause of action? (Plead in the alternative)

### Step 2: Limitation Period Check

| Cause of Action | State | Period | Accrual Date | Expiry | Status |
|---|---|---|---|---|---|
| [e.g., Contract] | [VIC] | 6 years | [date] | [date] | 🟢/🟡/🔴 |

- [ ] **Urgency flag:** If ANY limitation period expires within 6 months → 🔴
- [ ] **Extension possible?** Disability? Fraud/concealment? Personal injury court discretion?
- [ ] **Saving action:** File protective proceedings if limitation approaching

### Step 3: Costs Jurisdiction

- [ ] **Which court/tribunal?**
  - Federal Court / Supreme Court / District Court → **Costs follow the event.** Loser pays winner's costs (~60-70% of actuals)
  - Magistrates Court → Costs limited by scale. Small claims (<$10K) generally no costs
  - NCAT / VCAT → **No costs generally** (s60 NCAT, s109 VCAT). Exception: vexatious conduct
  - FWC → No costs generally (s611 — unreasonable act or omission)

### Step 4: Costs Exposure Estimate

**If in a costs jurisdiction (FCA, Supreme, District):**

| Item | Estimate |
|---|---|
| Party-party costs (at scale) | $[X] (rough: $30-80K for 2-3 day trial in District Court) |
| Disbursements | $[Y] (filing fees, expert reports, transcript) |
| Counsel fees | $[Z] ($5-15K/day for trial barrister) |
| **Total adverse costs if unsuccessful** | $[sum — could be $80-200K+ for a Supreme Court trial] |

- [ ] **Is the amount in dispute less than the potential adverse costs exposure?**
  If yes → 🔴 This is a major risk. Client could lose more in costs than they win.

### Step 5: Calderbank Strategy

- [ ] **Should a Calderbank offer be made now?**
  - Yes if: claim is strong, quantum is clear, early settlement saves costs
  - No if: still gathering evidence, quantum uncertain, tactical advantage in waiting

- [ ] **What would a reasonable Calderbank look like?**
  - Offer of compromise on quantum
  - Open for 14-28 days
  - Clear terms (inclusive/exclusive of costs and interest)
  - Genuine compromise (not a token offer)

### Step 6: Jurisdiction Recommendation

| Forum | Pros | Cons | Recommendation |
|---|---|---|---|
| [VCAT] | No costs, fast, no lawyers needed | Limited to $[X], no discovery | [suitable/not] |
| [Magistrates] | Lower costs scale, quicker | Limited to $100K, limited discovery | [suitable] |
| [District/County] | Unlimited, proper discovery | Costs follow event, slower, expensive | [suitable] |
| [Supreme] | Specialist judges, precedent value | Highest costs, slowest, most formal | [only if large/complex] |
| [FCA] | National, specialist (IP, corps, consumer) | Costs follow event, formal | [if federal claim] |

### Step 7: Prospects Assessment

| Factor | Assessment |
|---|---|
| Cause of action | [Strong / Reasonable / Weak — reasoning] |
| Evidence available | [Documents, witnesses, expert reports — what do we have?] |
| Evidentiary gaps | [What's missing? Can it be obtained?] |
| Defendant's position | [Known defence? Likely to defend vigorously? Settlement posture?] |
| Defendant's capacity to pay | [Solvent? Insured? Asset-rich? Judgment-proof?] |

**Overall prospects:** 🟢 Strong (>60%) / 🟡 Reasonable (40-60%) / 🔴 Weak (<40%)

- [ ] **If prospects are weak:** Is there still value in sending a letter of demand? (Sometimes a well-drafted demand extracts a settlement even on a weak case if the defendant wants to avoid litigation costs)

### Step 8: Red Flags

🔴 Limitation period expires within 3 months
🔴 Costs exposure exceeds amount in dispute
🔴 Defendant is insolvent or likely to become insolvent (can't recover even if you win)
🔴 No documentary evidence — case rests entirely on oral testimony
🔴 Key witness unavailable or hostile
🔴 Plaintiff is impecunious (defendant may seek security for costs)
🔴 Class action potential (joinder, funding, multiplicity issues)
🔴 Cross-border defendant (enforcement difficulties)

### Step 9: Recommendation

- [ ] **Commence proceedings:** [Yes / Not yet / No]
  - If yes: which court, with what urgency, Calderbank alongside filing
  - If not yet: what do we need first (evidence, expert report, further investigation)
  - If no: alternative dispute resolution (mediation, negotiation, regulatory complaint)

## Output Format

```markdown
## Litigation Risk Scan

**Claim:** [cause of action — e.g., breach of contract]
**Amount in dispute:** $[X]
**State:** [NSW/VIC/etc.] — [limitation period: X years, expiry date]

### Limitation Status
🟢 / 🟡 / 🔴 [status with expiry date]

### Costs Exposure
**Jurisdiction:** [court] — costs follow event / no costs
**Estimated adverse costs:** $[X] — [> or < than amount in dispute]
**Costs risk:** 🔴 High / 🟠 Medium / 🟢 Low

### Prospects
**Overall:** [X]%
**Strengths:** [list]
**Weaknesses:** [list]

### Jurisdiction Recommendation
[Forum] — [reasoning]

### Calderbank Strategy
- [ ] Calderbank recommended now? [Yes/No — reasoning]
- Suggested terms: $[amount], open [X] days, [conditions]

### Recommended Action
1. [Immediate step]
2. [Before filing]
3. [After filing]

### Red Flags
- 🔴 [flag]

---

**This is not legal advice.** Costs estimates are indicative only. Limitation
periods must be verified by a solicitor. Missed deadlines are fatal.
```

## Reference

- `/Users/max/Code/vibelaw/au/reference/LITIGATION_DISPUTES.md`
- Limitation Acts by state
- Court rules and costs scales
- *Hazeldene's Chicken Farm v VWA* [2005] VSCA 298
- *Aon Risk Services v ANU* [2009] HCA 27
