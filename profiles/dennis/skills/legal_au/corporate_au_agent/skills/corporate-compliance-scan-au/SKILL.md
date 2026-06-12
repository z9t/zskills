---
name: corporate-compliance-scan-au
description: >
  Agent-side ASIC compliance scan — run this against a company to identify
  overdue lodgments, missing registers, director ID gaps, PPSR issues, and
  other compliance breaches. Checks ASIC annual statement status, director
  IDs, registered office, company registers, PPSR registrations, modern
  slavery obligations, whistleblower policy, and ATO lodgment status. Flags
  overdue items, calculates late fees, and recommends remediation. Operational
  scanner, not legal education. Use when user says "scan my company's
  compliance", "check ASIC compliance", "compliance audit", "are we up to
  date with ASIC", "corporate compliance check".
argument-hint: "[describe the company — name, ACN, financial year, revenue, employee count, and any known compliance concerns]"
---

# Corporate Compliance Scan — ASIC & Regulatory (Agent-Side)

## ⚠️ Disclaimer (Must Include in Every Output)

> **This is not legal advice.** I am an AI assistant, not a solicitor or
> barrister. This scan identifies potential compliance gaps under Australian
> corporate law but is not a substitute for professional advice. Penalties
> for non-compliance can be significant — late fees, infringement notices,
> civil penalties, and personal liability for directors.
>
> I cannot be held liable for any loss or damage arising from reliance on
> this scan. The decision to take action — and the legal strategy — is
> yours, and the liability is yours. If the company has significant
> compliance gaps, past-due tax lodgments, or potential director penalty
> exposure, brief an Australian corporate solicitor or tax agent
> immediately.

## What This Does

Scans a company for ASIC and regulatory compliance gaps. Identifies
overdue lodgments, missing registers, director ID issues, PPSR gaps,
and ATO compliance status. Surfaces penalty exposure and provides a
prioritised remediation plan. The human-facing `entity-compliance-au`
skill explains the law. This skill flags what needs action.

## Scan Protocol

### Step 1: Establish Company Profile

- [ ] Company name and ACN (Australian Company Number)
- [ ] Company type: Pty Ltd / Public (Ltd) / Proprietary — large or small?
- [ ] Does the company act as trustee of a registrable superannuation entity?
- [ ] Approximate annual revenue: under $50M / $50M-$100M / $100M+
- [ ] Number of employees: under 100 / 100+
- [ ] Financial year end (default is 30 June)
- [ ] Review date (usually anniversary of registration — check ASIC record or ask)
- [ ] Is there a tax agent engaged? If so, who?

### Step 2: ASIC Annual Statement Check

- [ ] Has the company received its annual statement from ASIC for the current year?
- [ ] If received: has it been lodged? When? What was the review date?
- [ ] Has the annual review fee been paid? ($310 for Pty Ltd as at FY2025-26)
- [ ] Is the annual statement overdue? If so, by how many days?
  - Up to 1 month late: $93 late fee
  - Over 1 month late: $387 late fee (as at 2025, verify current)
- [ ] Flag: If more than 18 months overdue, ASIC may move to deregister

**Checklist:**

| Item | Question | Status |
|---|---|---|
| Annual statement | Received? Lodged? Within 2 months of review date? | [OK / OVERDUE / UNKNOWN] |
| Review fee | Paid? | [PAID / OVERDUE / UNKNOWN] |
| Late fees accrued | Calculated? | [$ amount / NONE] |
| Deregistration risk | >18 months unpaid? | [YES / NO] |

### Step 3: Director ID Verification

- [ ] List all current directors — confirm each one has a director ID
- [ ] For each director: when were they appointed? Was the appointment before
  or after the director ID deadline?
  - Before 1 Nov 2021: deadline was 30 Nov 2022
  - 1 Nov 2021 — 4 Apr 2022: within 28 days of appointment
  - From 5 Apr 2022: before appointment
- [ ] Has any director applied for more than one director ID? (This is
  prohibited — check with the director)
- [ ] Are there any alternate directors? They also need director IDs
- [ ] Flag: Directors without valid director IDs are exposed to penalties
  (up to $13,320 criminal, $1.11M civil)

**Checklist:**

| Director Name | Appointment Date | Director ID? | Deadline Met? | Status |
|---|---|---|---|---|
| [Name] | [Date] | [Yes/No/Unknown] | [Yes/No/Unknown] | [OK / RISK] |

### Step 4: Registered Office and Address for Service

- [ ] What is the registered office address as recorded with ASIC?
- [ ] Is it a physical street address (not a PO Box)? — Required under s142
- [ ] Is the office open during business hours? Documents can be served there
- [ ] Has the registered office changed since last ASIC notification?
  Any change must be notified within 28 days
- [ ] Display of company name: is the company name displayed prominently at
  the registered office and every place of business open to the public? (s144)
- [ ] Address for service: also required. Must be a physical address
- [ ] If using an accountant's office: has consent been obtained? (s146)

**Checklist:**

| Item | Status | Issue |
|---|---|---|
| Registered office — physical address | [OK / PO BOX — FIX] | |
| Accessible during business hours | [OK / UNKNOWN / ISSUE] | |
| Change notified within 28 days | [OK / OVERDUE] | |
| Company name displayed | [OK / ISSUE] | |
| Address for service current | [OK / ISSUE] | |

### Step 5: Statutory Registers Check

- [ ] **Register of members** (s168): Current? All shareholders listed? Share
  numbers, classes, dates recorded?
- [ ] **Register of directors** (s169): Current? Names, DOB, residential
  address, appointment dates?
- [ ] **Minute books** (s251A): All meetings within the last year minuted?
  All circulating resolutions recorded? Minutes signed?
- [ ] **Financial records** (s286): Properly maintained? Explain transactions?
  Kept for 7 years? Accessible in Australia?
- [ ] **Deeds register**: All deeds recorded (though not a strict statutory
  requirement, essential for governance)?
- [ ] **Register of option holders** (s170): If the company has options —
  register maintained?

**Checklist:**

| Register | Required? | Maintained? | Up to Date? | Status |
|---|---|---|---|---|
| Members (shareholders) | Yes — s168 | [Yes/No] | [Yes/No] | [OK / GAP] |
| Directors | Yes — s169 | [Yes/No] | [Yes/No] | [OK / GAP] |
| Minute books | Yes — s251A | [Yes/No] | [Yes/No] | [OK / GAP] |
| Financial records | Yes — s286 | [Yes/No] | [Yes/No] | [OK / GAP] |
| Deeds | Best practice | [Yes/No] | [Yes/No] | [OK / GAP] |
| Option holders | If applicable — s170 | [Yes/No] | [Yes/No] | [OK / GAP / N/A] |

### Step 6: ASIC Notification History (28-Day Rule)

- [ ] Have there been any changes to company details in the last 12 months?
  - Director appointments / resignations
  - Director name or address changes
  - Company secretary changes (public companies — mandatory; Pty Ltd — optional)
  - Share issues / cancellations
  - Registered office or principal place of business changes
  - Company name changes
  - Constitution changes
  - Ultimate holding company changes
- [ ] For each change: was Form 484 (or equivalent) lodged within 28 days?
- [ ] Flag any overdue notifications and calculate late fees

**Checklist:**

| Change | Date | Notified? | Within 28 Days? | Status |
|---|---|---|---|---|
| [e.g., Director resignation] | [Date] | [Yes/No] | [Yes/No] | [OK / OVERDUE] |

### Step 7: PPSR Check

- [ ] Does the company hold security interests over others' personal property?
  (retention of title, equipment leases, charges over assets)
- [ ] If yes: have all security interests been registered on the PPSR?
  - PMSIs in inventory: before grantor obtains possession
  - PMSIs in other goods: within 15 business days
  - General security interests: within 20 business days
- [ ] Before purchasing business assets in the last 2 years: were PPSR searches
  conducted? If not, flag risk of acquired property being encumbered
- [ ] Does the company have any PPSR registrations against itself? (This is
  normal — it means lenders have registered security interests)
- [ ] Has the company granted security interests to lenders? If so, has the
  lender registered? (Lender's obligation, but the company should be aware)

**Checklist:**

| PPSR Item | Status | Risk |
|---|---|---|
| Company's own security interests registered | [OK / GAPS] | Priority loss / extinguishment |
| PPSR searches before asset purchases | [DONE / NOT DONE] | Encumbered assets risk |
| Security interests granted to lenders | [Registered / Unknown] | Lender protection — verify |
| PPSR lease registrations (if applicable) | [OK / REVIEW] | Deemed security interest |

### Step 8: ATO Lodgment Scan

- [ ] **BAS / GST:** All quarterly BAS lodged? Last quarter? Any overdue?
- [ ] **Income tax return:** Lodged for the most recent financial year?
  Is a tax agent engaged (extends the deadline)?
- [ ] **FBT:** Is the company providing fringe benefits? If yes, FBT return
  lodged for the FBT year ending 31 March?
- [ ] **PAYG withholding:** Reported in BAS?
- [ ] **STP:** Registering pay runs each pay period? Annual finalisation
  completed by 14 July?
- [ ] **Superannuation:** All quarterly contributions paid? Any late payments?
  Late super triggers the SGC (Superannuation Guarantee Charge) — non-deductible,
  includes admin fees and interest

**Director penalty exposure:**
- [ ] Are there any unpaid or unreported PAYG withholding amounts?
- [ ] Are there any unpaid or unreported superannuation guarantee amounts?
- [ ] If reported within 3 months of due date: director can avoid personal
  liability by paying the debt or putting the company into administration
  within 21 days of a DPN
- [ ] If reported more than 3 months after due date: director is personally
  liable with no ability to avoid (lockdown DPN)
- [ ] Flag: any DPNs received from the ATO?

**Checklist:**

| Obligation | Frequency | Status | Overdue? | Penalty Risk |
|---|---|---|---|---|
| BAS (GST + PAYG-W) | [Monthly/Quarterly] | [Current / Overdue] | [Periods] | [$ estimate] |
| Income Tax Return | Annual | [Lodged / Pending / Overdue] | [FY] | [Failure to lodge penalty] |
| FBT Return | Annual (31 Mar) | [Lodged / N/A / Overdue] | [Year] | [Penalty estimate] |
| STP | Each pay run | [Current / Issue] | | |
| Superannuation | Quarterly | [Paid / Overdue] | [Quarters] | [SGC exposure] |
| DPN received? | — | [Yes / No] | | [Personal liability] |

### Step 9: Modern Slavery Obligation

- [ ] Consolidated revenue: is it $100M or more?
  - Yes → modern slavery statement is mandatory
  - No → voluntary, but may be expected by major customers/lenders
- [ ] If $100M+: has the modern slavery statement been prepared and lodged
  for the most recent reporting period?
- [ ] Was it lodged within 6 months of the end of the reporting period?
- [ ] Does the statement address all mandatory criteria (structure, risks,
  actions, effectiveness assessment, consultation)?

**Checklist:**

| Element | Status |
|---|---|
| Revenue $100M+? | [Yes / No — N/A] |
| Statement prepared? | [Yes / No / N/A] |
| Statement lodged? | [Yes / No / N/A] |
| Lodged within deadline? | [Yes / No] |
| Covers all mandatory criteria? | [Yes / No / Review] |

### Step 10: Whistleblower Policy

- [ ] Is the company a public company, large proprietary company (meeting at
  least 2 of: $50M revenue, $25M assets, 100 employees), or trustee of a
  registrable superannuation entity?
  - Yes → whistleblower policy is mandatory (since 1 Jan 2020)
  - No → still best practice, but not a statutory offence if absent
- [ ] If required: does the whistleblower policy exist and is it compliant?
- [ ] Does it cover:
  - Protections available under Part 9.4AAA of the Corporations Act?
  - Who can receive disclosures?
  - How investigations are conducted?
  - How whistleblowers are protected from detriment?
  - How the policy is made available to officers and employees?
- [ ] Is the policy accessible to all officers and employees?
- [ ] Has it been reviewed/updated recently?

**Checklist:**

| Element | Status |
|---|---|
| Company type triggers requirement? | [Yes / No — N/A] |
| Policy exists? | [Yes / No] |
| Policy compliant? | [Yes / No / Review] |
| Available to officers and employees? | [Yes / No] |

### Step 11: Additional Flags

- [ ] **Insurance:** D&O insurance in place? Public liability? Workers'
  compensation (state-based)?
- [ ] **ACN on public documents:** Does the company's ACN appear on all public
  documents (invoices, letterhead, website, emails)? Required under s153
- [ ] **Foreign investment:** Any FIRB conditions being breached?
- [ ] **Related party transactions:** Any undisclosed related party transactions?
- [ ] **Continuous disclosure:** ASX-listed? Any potential disclosure failures?
  (covered in more detail in `director-duties-scan-au`)

### Step 12: Calculate Penalty Exposure and Prioritise

**Late fee calculation:**

| Item | Period Overdue | Fee |
|---|---|---|
| ASIC annual statement (up to 1 month late) | | $93 |
| ASIC annual statement (over 1 month late) | | $387 |
| Late Form 484 lodgment | | [per ASIC fee schedule] |
| BAS / income tax late lodgment | | [ATO failure to lodge penalty — $275-$1,375 per period depending on entity size] |
| Super guarantee charge | | [SGC = shortfall + 10% interest + $20 admin fee per employee per quarter] |
| Director penalty (PAYG/super) | | [100% of unpaid amounts — personal liability] |

**Priority framework:**

| Priority | Issue | Action |
|---|---|---|
| **CRITICAL** | Director personal liability (DPN, insolvent trading risk) | Immediate solicitor advice |
| **CRITICAL** | Superannuation unpaid >3 months | Can't avoid DPN — pay now |
| **HIGH** | ASIC deregistration risk (>18 months unpaid) | Lodge and pay immediately |
| **HIGH** | Director ID missing | Apply now — penalties apply |
| **HIGH** | Tax returns significantly overdue | Engage tax agent, lodge now |
| **MEDIUM** | Registers not maintained | Get them up to date |
| **MEDIUM** | Whistleblower policy missing (mandatory) | Draft and implement |
| **LOW** | Modern slavery statement overdue | Prepare and lodge |

### Output Format

```markdown
## Corporate Compliance Scan: [Company Name] ACN [Number]

[Disclaimer — always include]

### Company Snapshot
- Type: [Pty Ltd / Public / Trustee] — [large / small]
- Revenue: ~$[amount] — [above/below] $100M threshold
- Employees: [number] — [above/below] 100 threshold
- Financial year: [date range]
- Tax agent: [Yes — name / No]

### Overall Compliance Score

[Based on the items below, give a rough score or status — e.g., "3 Critical,
5 High, 2 Medium issues found"]

### Critical Issues (Fix Immediately)

| # | Issue | Exposure | Action |
|---|---|---|---|
| 1 | [e.g., Super unpaid Q3 FY24] | Director personal liability — $X | Pay immediately or seek advice |
| 2 | | | |

### High Priority
| # | Issue | Exposure | Action |
|---|---|---|---|
| 1 | | | |
| 2 | | | |

### Medium Priority
| # | Issue | Exposure | Action |
|---|---|---|---|
| 1 | | | |
| 2 | | | |

### Penalty Estimate Summary

| Category | Estimated Penalties/Late Fees |
|---|---|
| ASIC late fees | $[amount] |
| ATO failure to lodge | $[amount] |
| Super guarantee charge | $[amount] |
| Director personal liability (DPN) | $[amount] |
| **TOTAL estimated exposure** | **$[amount]** |

### Remediation Timeline

[Day-by-day or week-by-week plan:
- Today: critical items
- Week 1: high priority
- Week 2-4: medium priority
- Month 2+: low priority and process improvements]
```

## References

**Key Regulators (for live checks):**
- ASIC Organisations Search: https://connectonline.asic.gov.au/ (search by ACN)
- ABRS Director ID: https://www.abrs.gov.au/
- PPSR Search: https://www.ppsr.gov.au/
- ATO Business Portal: https://www.ato.gov.au/businesses-and-organisations/
- Modern Slavery Register: https://modernslaveryregister.gov.au/

**Key Legislation:**
- Corporations Act 2001 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/ca2001172/
- Personal Property Securities Act 2009 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/ppsa2009274/
- Modern Slavery Act 2018 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/msa2018170/

**Related Skills:**
- `entity-compliance-au` — human-facing compliance guidance, full legal context
- `director-duties-scan-au` — director duties risk scan
- `board-minutes-au` — board meeting minutes, governance
- `written-consent-au` — circulating resolutions, execution
