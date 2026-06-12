---
name: director-duties-scan-au
description: >
  Agent-side director duties risk scan — checks decisions against ss180-183
  Corporations Act, insolvent trading exposure (s588G), related party
  transaction rules (Chapter 2E), and continuous disclosure (ASX LR 3.1).
  Operational scanner for Australian company directors. Use before board
  decisions, or when user says "director risk check", "am I exposed as a
  director", "director duties", "insolvent trading check".
argument-hint: "[describe the proposed decision or company financial position — what's the decision, is the company solvent]"
---

# Director Duties Scan — Risk Assessment (Agent-Side)

## ⚠️ Disclaimer (Must Include in Every Output)

> **This is not legal advice.** I am an AI assistant, not a solicitor or
> barrister. This scan identifies potential risks under the Corporations
> Act 2001 (Cth) but is not a substitute for professional legal advice.
> Breaches of director's duties carry civil penalties (up to $1.05M),
> criminal penalties (up to 15 years imprisonment for dishonesty offences),
> disqualification orders, and personal liability for insolvent trading.
> Brief a corporate solicitor before making director decisions.

## What This Does

Scans a director's proposed decision or the directors' current position for
legal risk. Checks the four core duties (ss180-183), insolvent trading (s588G),
related party transactions (Chapter 2E), conflicts, and continuous disclosure.

## Scan Protocol

### Step 1: s180 — Care and Diligence

The duty: exercise powers and discharge duties with the degree of care and
diligence that a reasonable person would exercise if they were a director in
the same circumstances.

- [ ] **Has the director informed themselves?** Adequate information about the
  subject matter of the decision before making it? Read board papers? Asked
  questions? Challenged assumptions?
- [ ] **Has proper consideration been given?** Not a rubber stamp. Active
  engagement with the decision. Discussion recorded in minutes
- [ ] **Is the decision recorded?** Minutes reflecting the consideration given.
  Minutes are prima facie evidence (ASIC v Hellicar [2012] HCA 17)
- [ ] **Has the director relied on competent advice?** s189 defence: reliance
  on professional advice is a defence if the reliance is in good faith, after
  independent assessment, and the advice is from a competent person
- [ ] **Business judgment rule (s180(2)):** Director's business judgment is
  taken to meet s180 if: good faith + proper purpose, no material personal
  interest, informed about subject matter, rationally believed in best
  interests. Must have made a JUDGMENT (not a failure to consider)

**Red flags:**
- Decision made without board papers or discussion
- Minutes that record only the resolution with no discussion
- Reliance on management assurances without verification
- Repeated failure to attend board meetings
- Delegation without oversight

### Step 2: s181 — Good Faith and Proper Purpose

The duty: exercise powers in good faith, in the best interests of the
company, and for a proper purpose.

- [ ] **Is the decision in the best interests of the company?** (Not the
  directors personally, not a shareholder, not the parent company)
- [ ] **Is there a proper purpose?** Not an improper collateral purpose.
  Issuing shares to dilute a hostile shareholder is NOT a proper purpose
  (but issuing shares to raise capital IS)
- [ ] **Is the company insolvent or near-insolvency?** If yes, the interests
  of creditors become paramount (not shareholders)
- [ ] **Is there a conflict between the company's interests and the
  director's personal interests?** (See s191 — must disclose)

### Step 3: s182 — Improper Use of Position

The duty: must not improperly use position to gain advantage for themselves
or someone else, or cause detriment to the company.

- [ ] **Personal benefit?** Is the director, a relative, or an associate
  gaining from this decision?
- [ ] **Company opportunity?** Is the director taking a business opportunity
  that properly belongs to the company?
- [ ] **Information advantage?** Using company information for personal
  benefit (trading shares, tipping off others)?

### Step 4: s183 — Improper Use of Information

The duty: must not improperly use information obtained as a director to gain
advantage or cause detriment.

- [ ] **Confidential company information?** Financial results before
  announcement, takeover approaches, material contracts, regulatory issues
- [ ] **Sharing with outsiders?** Family, friends, business associates
- [ ] **Trading shares?** Insider trading (separate offence under s1043A)
  based on director information

### Step 5: s588G — Insolvent Trading

The most dangerous director duty. Personal liability for debts incurred
while the company is insolvent.

**The test:**
1. Is the company insolvent? (Can't pay debts as and when they fall due)
2. At the time a debt was incurred, were there reasonable grounds to
   suspect insolvency?
3. Was the director aware of those grounds, or should a reasonable person
   in their position have been aware?

- [ ] **Current solvency indicators:**
  - Can the company pay all debts as they fall due? (Cash flow test — the
    primary test under s95A)
  - Are creditors pressing for payment? Demands? Statutory demands?
  - Overdue tax lodgments or payments? (ATO is the largest creditor in
    most insolvencies)
  - Creditors on stop supply?
  - Difficulties obtaining finance?
  - Reliance on one-off transactions or asset sales to survive?
  - Overdraft at limit? Dishonoured payments?
  - Post-dated cheques?

- [ ] **If near-insolvency or insolvent:**
  - STOP. Do not incur further debt. Get insolvency advice immediately
  - Directors can be personally liable for debts incurred while insolvent
  - Defences: reasonable grounds to expect solvency (s588H(2)), reliance
    on competent advice (s588H(3)), illness/absence (s588H(4)), took all
    reasonable steps to prevent incurring the debt (s588H(5))

- [ ] **Safe harbour (s588GA):** Directors can avoid liability if they
  take a course of action reasonably likely to lead to a better outcome
  for the company and creditors than immediate liquidation. Must:
  - Properly inform themselves of the financial position
  - Take appropriate steps to prevent misconduct
  - Take appropriate steps to ensure appropriate financial records
  - Develop a restructuring plan
  - Obtain advice from an appropriately qualified adviser

### Step 6: Related Party Transactions (Chapter 2E)

- [ ] **Is the counterparty a related party?** Director, director's spouse,
  director's parent/child, entity controlled by director
- [ ] **Is the company giving a financial benefit?** Loan, guarantee, asset
  sale at undervalue, paying expenses
- [ ] **Member approval required?** (Chapter 2E) Unless an exemption applies:
  - Arm's length terms (s210) — must genuinely be arm's length, not just
    asserted
  - Reasonable remuneration (s211) — reasonable for the company's
    circumstances
  - Benefit to related entity as member (s215) — pro-rata benefit
  - Small amounts (s213) — less than $5,000

- [ ] **ASX listed:** Additional restrictions. Must obtain member approval
  before giving financial benefit to related party. Must disclose in annual
  report

### Step 7: Conflicts of Interest

- [ ] **Does the director have a material personal interest?** (s191)
  - Must give notice to other directors
  - Notice must include nature and extent of interest
  - Must be recorded in minutes
  - Standing notice possible for recurring interests

- [ ] **Public company director (s195):**
  - Director with material personal interest must NOT be present while the
    matter is considered at the meeting
  - Must NOT vote on the matter
  - Exceptions: ASIC approval, other directors without conflict approve
    attendance, or interest is in common with members generally

### Step 8: Continuous Disclosure (ASX Listed Companies)

- [ ] **Is the company listed on ASX?** LR 3.1 — immediately disclose
  information that a reasonable person would expect to have a material
  effect on price
- [ ] **Is there price-sensitive information that hasn't been disclosed?**
  Financial results significantly different from market expectations,
  takeover approaches, material contracts, regulatory action, director
  resignation, insolvency risk
- [ ] **Breach consequences:** ASIC infringement notices, civil penalties,
  class actions by shareholders. Directors can be personally liable if
  involved in contravention

## Output Format

```markdown
## Director Duties Scan

**Company:** [name, ACN]
**Decision/Position:** [describe — what decision is being made, or what
is the current financial position]

### Solvency Assessment
🟢 / 🟠 / 🔴 [Cash flow test assessment]
- Current debts: [estimate]
- Ability to pay as they fall due: [assessment]
- Warning signs: [list if any]

### Core Duties Check

| Duty | Assessment | Risk |
|---|---|---|
| s180 Care/Diligence | [Informed consideration / Insufficient inquiry] | 🟢/🟡/🔴 |
| s181 Good Faith | [Proper purpose / Potential improper purpose] | 🟢/🟡/🔴 |
| s182 Position | [No personal gain / Potential benefit to director] | 🟢/🟡/🔴 |
| s183 Information | [No misuse / Information shared with outsider] | 🟢/🟡/🔴 |

### Insolvent Trading (s588G)
🔴 Risk: [Detail — debts being incurred while cash flow negative, etc.]
🟢 Safe harbour available: [Yes/No — conditions met?]

### Conflicts
- [ ] Director [X] — material interest in [Y] — disclosed? [Yes/No]
- [ ] Related party — [description] — member approval required? [Yes/No]

### Recommendations
🔴 Immediate action: [step]
🟠 Before proceeding: [step]
🟡 Best practice: [step]

---

**This is not legal advice.** Director's duties breaches carry serious
consequences. If there is any doubt about solvency, put the board on
notice in writing and seek urgent insolvency advice. Safe harbour
protection requires early and active steps — don't delay.
```

## Reference

- Corporations Act 2001 (Cth) — ss180-184 (director's duties), s189 (reliance defence), s191-195 (conflicts), s588G (insolvent trading), s588GA (safe harbour), Chapter 2E (related party transactions)
- *ASIC v Hellicar* [2012] HCA 17: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2012/17.html
- *ASIC v Rich* [2009] NSWSC 1229 — s180 care and diligence standard
- *Morley v ASIC* [2010] NSWCA 331 — director's duty to disclose
- ASX Listing Rule 3.1 — continuous disclosure
- `/Users/max/Code/vibelaw/au/reference/BUSINESS_COMMERCIAL.md`
