---
name: entity-compliance-au
description: >
  Australian corporate compliance — ASIC, ATO, and statutory registers.
  Covers annual statements, director ID (ABRS), beneficial ownership register,
  PPSR, ATO lodgments (BAS, income tax, FBT, STP), ASIC notifications (28-day
  rule), modern slavery reporting ($100M+), whistleblower policy requirements,
  registered office, company registers, penalties, and director liability.
  Use when someone says "corporate compliance", "ASIC compliance", "annual
  statement", "company registers", "what do I need to file", "compliance
  calendar", or asks about keeping a company compliant.
argument-hint: "[describe the company — type (Pty Ltd/Ltd/trustee), revenue, financial year, and any specific compliance concerns]"
---

# Entity Compliance — ASIC, ATO & Statutory Registers (Australia)

## Purpose

An Australian company is not just registered — it must continuously comply
with a web of statutory obligations under the Corporations Act 2001 (Cth),
taxation legislation, and other Commonwealth laws. Compliance failures attract
penalties that can extend to personal director liability. ASIC has broad
enforcement powers including infringement notices, civil penalty proceedings,
and criminal prosecution.

This skill covers the key ongoing compliance obligations for Australian
proprietary and public companies: ASIC annual statements and notifications,
director identification numbers (director ID), statutory registers, PPSR,
ATO lodgments, modern slavery reporting, whistleblower policies, registered
office requirements, and the penalty framework. It provides a practical
compliance framework — a checklist to keep a company in good standing.

**Australian context throughout.** The Corporations Act 2001 (Cth) is
federal law. ASIC is the sole corporate regulator. The Australian Business
Registry Services (ABRS) administers director IDs. The ATO administers
tax lodgments. This is a unified federal system with no state-level
variations for core corporate compliance.

## Load the Reference

Before assessing compliance, read:

1. `/Users/max/Code/vibelaw/au/reference/BUSINESS_COMMERCIAL.md` — Corps Act
   overview, PPSR, director's duties
2. The practice profile at `~/.claude/plugins/config/legal_au/corporate/CLAUDE.md`
   → `## Playbook` → `Compliance positions`

Key legislation:
- **Corporations Act 2001 (Cth)**: Chapters 2A (registration), 2C (registers),
  2D (officers and employees), 2E (related parties), 2F (members' rights),
  2G (meetings), 2J (share capital), 2M (financial reports), 5 (external
  administration), 9 (penalties)
- **Corporations (Aboriginal and Torres Strait Islander) Act 2006 (Cth)**
  — for CATSI corporations (not covered here)
- **Income Tax Assessment Act 1936 (Cth)** / **1997 (Cth)**
- **A New Tax System (Goods and Services Tax) Act 1999 (Cth)**
- **Taxation Administration Act 1953 (Cth)** — PAYG, STP, FBT
- **Personal Property Securities Act 2009 (Cth)** — PPSR
- **Modern Slavery Act 2018 (Cth)** — reporting
- **Treasury Laws Amendment (Enhancing Whistleblower Protections) Act 2019**
  — mandatory whistleblower policy

Full Act (Corps): https://www.austlii.edu.au/au/legis/cth/consol_act/ca2001172/

## ⚠️ Mandatory Disclaimer

> This is not legal advice. I am an AI, not a solicitor or barrister. The
> information below is general guidance on Australian corporate compliance
> obligations. Penalties for non-compliance can be significant — late
> lodgment fees, infringement notices, civil penalties of up to $1.11M
> or more for companies, and personal liability for directors. Compliance
> obligations are fact-specific and change over time. Verify all deadlines
> and obligations against current ASIC and ATO guidance. I cannot be held
> liable for any loss or damage arising from reliance on this information.

## The Framework

### Step 1: ASIC Annual Statements

Every Australian company receives an annual statement from ASIC shortly
after its **review date** (usually the anniversary of registration). The
annual statement contains the company's current details as held by ASIC.

**What you must do:**

- [ ] Check the details on the annual statement against your records:
  - Company name and ACN
  - Registered office address
  - Principal place of business
  - Directors' names, addresses, and dates of birth
  - Company secretary details
  - Share structure and member details
  - Ultimate holding company (if applicable)
- [ ] Confirm correct details or update incorrect details
- [ ] Pay the annual review fee:
  - Pty Ltd: $310 (FY2025-26, check current ASIC fee schedule)
  - Public company: varies, higher
  - Special purpose company: lower rate available

**Deadline:** Within **2 months** of the review date. Late payment attracts
a late fee (currently $93 for up to one month late, $387 for over one
month late — these amounts increase over time). If the annual review fee
remains unpaid, ASIC can deregister the company.

**How to lodge:** Through the ASIC Regulatory Portal or via a registered
ASIC agent.

**Common pitfalls:**
- The registered office address has changed but ASIC was not notified
- A director has resigned but the change was not lodged
- Shares have been issued but ASIC records not updated

### Step 2: ASIC Notifications — 28-Day Rule

Any change to company details must be notified to ASIC within **28 days**
of the change occurring.

**Changes requiring notification:**

| Change | Form | Deadline | Section |
|---|---|---|---|
| Registered office or principal place of business | Form 484 (Change to company details) | 28 days | s142, s146 |
| Appointment or resignation of director | Form 484 | 28 days | s205B |
| Change of director's name or address | Form 484 | 28 days | s205B |
| Appointment or resignation of company secretary | Form 484 | 28 days | s205B (public co) |
| Issue or cancellation of shares | Form 484 | 28 days | s254X |
| Change of company name | Form 205 (Notification of resolution) | 14 days after special resolution | s157 |
| Change of constitution | Form 205G | 14 days after special resolution | s136 |
| Change of ultimate holding company | Form 484 | 28 days | — |

**Proprietary vs public:** Pty Ltd companies are not required to have a
company secretary (but may choose to). Public companies must have at least
one company secretary who ordinarily resides in Australia (s204A).

**Late notification penalties:** Late fees apply. ASIC may also issue
infringement notices. Persistent failure can lead to deregistration.

### Step 3: Director Identification Number (Director ID)

Since **November 2021**, all directors of Australian companies (and
registered foreign companies) must have a director identification number
(director ID). This is a unique identifier you keep for life — even if
you stop being a director.

**Who needs one:**
- Directors of companies registered under the Corporations Act
- Directors of registered foreign companies
- Directors of CATSI corporations (separate registration)
- Alternate directors (who act in a director's place)

**Key dates (as at November 2021):**

| Director since | Deadline to apply |
|---|---|
| On or before 31 October 2021 | 30 November 2022 (passed) |
| 1 November 2021 — 4 April 2022 | Within 28 days of appointment |
| From 5 April 2022 | Before appointment |

**How to apply:** Through the Australian Business Registry Services (ABRS)
at https://www.abrs.gov.au. You need a myGovID (not myGov). The myGovID
must be set to at least "Standard" identity strength. The application
requires identity documents (tax file number, Medicare card, driver's
licence, etc.).

**Penalties:** Failing to have a director ID when required, or applying
for multiple director IDs, is a criminal offence. Maximum penalties include
fines of $13,320 (criminal) or $1,110,000 (civil) — plus potential
imprisonment for providing false information.

**Ongoing obligation:** Directors must not apply for more than one
director ID. A director ID is permanent. It does not need to be renewed.

### Step 4: Statutory Registers — Company Records

Under Chapter 2C of the Corporations Act, companies must maintain the
following registers:

**1. Register of Members (s168-169):**
   - Names and addresses of all members (shareholders)
   - Number of shares held, class of shares
   - Date of becoming a member / ceasing to be a member
   - Amount paid/agreed to be paid on shares
   - Must be kept at the registered office or principal place of business
   - Inspection: members can inspect without charge; others may inspect
     on payment of a fee (s173)

**2. Register of Option Holders (s170):**
   - If the company grants options over unissued shares, details of each
     option holder, number and class of options, exercise price, expiry date

**3. Minute Books (s251A):**
   - Proceedings and resolutions of general meetings within 1 month
   - Proceedings and resolutions of directors' meetings within 1 month
   - Resolutions passed without meetings (circulating resolutions)
   - Signed minutes (physical or electronic)

**4. Register of Directors (s169):**
   - For each director: full name, any former names, date and place of
     birth, residential address (not PO Box), date of appointment/cessation

**5. Register of Director Interests / Declarations:**
   - Record of declarations of material personal interests under s191
   - Note: not a specific statutory register requirement but ASIC expects
     records of s191 declarations

**6. Financial Records (s286):**
   - Must keep written financial records that correctly record and explain
     transactions, the company's financial position and performance
   - Must enable true and fair financial statements to be prepared
   - Retention: **7 years** after the transactions covered
   - Must be kept within Australia or accessible from Australia

**7. Deeds Register:**
   - Register of all deeds executed by the company (deeds of guarantee,
     trust deeds, deeds of variation, etc.)
   - Not a specific statutory requirement but essential for governance
   - Identify each deed by date, parties, and subject matter

**Consequences of non-compliance:** Failing to keep registers is a
strict liability offence (s168(5), s170(3)). Penalties apply.

### Step 5: Beneficial Ownership Register

While Australia does not yet have a public beneficial ownership register
(as at 2025), legislation is in development. Currently:

- Companies should maintain internal records of beneficial owners
  (individuals who ultimately own or control 25%+ of shares or voting
  rights, or who exercise control)
- This is a transparency and anti-money laundering measure
- Check current status: Treasury consultations are ongoing

### Step 6: PPSR — Personal Property Securities Register

The Personal Property Securities Register (PPSR) is a national online
register of security interests in personal property. It is critical for
commercial transactions.

**What to do:**

- [ ] **Register security interests** — If the company holds a security
  interest over someone else's personal property (e.g., retention of title
  under a supply agreement), register it on the PPSR within the statutory
  timeframe to preserve priority
- [ ] **Search before buying assets** — Before purchasing business assets
  (equipment, vehicles, inventory), search the PPSR to check whether they
  are encumbered. Buying encumbered property means the secured party can
  seize it — even if you paid for it
- [ ] **Search before lending** — If the company is lending against personal
  property, register a security interest on the PPSR to protect your
  position
- [ ] **PPSR lease registration** — Leases of goods for more than 2 years
  (or 90+ days for serial-numbered goods) may be deemed security interests
  requiring registration

**Key rules:**
- A security interest that is not registered (or not perfected by
  registration) can be extinguished on the grantor's insolvency (s267 PPSA)
- Registration must be within the statutory timeframe:
  - Purchase Money Security Interest (PMSI) in inventory: before the
    grantor obtains possession
  - PMSI in other goods: within 15 business days
  - General security interest: within 20 business days (to protect against
    insolvency)

**PPSR search:** https://www.ppsr.gov.au

### Step 7: ATO Filings — Tax Lodgment Obligations

Companies must lodge various returns with the Australian Taxation Office
(ATO) on an ongoing basis.

**Core lodgments:**

| Obligation | Frequency | Deadline |
|---|---|---|
| **BAS** (Business Activity Statement) | Monthly or quarterly | 21st day of month after end of period (monthly); 28th day of month after end of quarter (quarterly). If lodging electronically, 2 extra weeks |
| **GST** (included in BAS) | Monthly or quarterly, or annually | Same as BAS |
| **PAYG withholding** (included in BAS) | Monthly or quarterly | Same as BAS |
| **Income tax return** | Annually | Generally 15 May (if self-lodging) or later with a tax agent (check agent's lodgment program). FY ends 30 June |
| **FBT** (Fringe Benefits Tax) | Annually | 25 June (if self-lodging) or 30 June (via tax agent) for FBT year ending 31 March |
| **STP** (Single Touch Payroll) | Each pay run | On or before pay day |

**Single Touch Payroll (STP):**
- Required for all employers
- Report salary, wages, PAYG withholding, and superannuation each pay run
- Annual STP finalisation: by 14 July each year
- Penalties for non-compliance apply

**Superannuation:**
- Superannuation Guarantee (SG): 11.5% of ordinary time earnings (as at
  2025, rate increasing to 12% by 2025-26 — check current rate)
- Due quarterly: 28th day after end of quarter
- Late contributions attract the Superannuation Guarantee Charge (SGC) —
  non-deductible, includes interest and administration fees
- Director penalty regime: directors are personally liable for unpaid
  PAYG withholding and superannuation

**Director penalty notices (DPN):**
- The ATO can issue a DPN to directors for unpaid PAYG and super
- Directors have 21 days to respond
- New PAYG / super must be reported within 3 months of due date for
  directors to access the "lockdown DPN" defence (pay the debt or
  put the company into administration/liquidation)
- Directors who fail to respond become personally liable

### Step 8: Modern Slavery Reporting

Under the Modern Slavery Act 2018 (Cth), Australian entities with
**consolidated revenue of $100 million or more** in a reporting period
must prepare an annual modern slavery statement.

**The statement must address:**
- The entity's structure, operations, and supply chains
- Risks of modern slavery in operations and supply chains
- Actions taken to assess and address those risks
- How the entity assesses effectiveness of those actions
- Process of consultation with any entities it owns or controls

**Deadline:** Within 6 months of the end of the reporting period (usually
by 31 December for entities with a 30 June financial year).

**Voluntary reporting:** Entities below $100M revenue can voluntarily
report. This is increasingly expected by major customers and financiers
as part of ESG compliance.

**Register:** Statements are published on the Australian Border Force
online register: https://modernslaveryregister.gov.au

### Step 9: Whistleblower Policy

Since **1 January 2020**, the following entities **must** have a
whistleblower policy:

- Public companies
- Large proprietary companies (meeting at least 2 of 3 thresholds:
  $50M+ consolidated revenue, $25M+ gross assets, 100+ employees)
- Proprietary companies that are trustees of a registrable
  superannuation entity (regulated by APRA)

**The policy must include:**
- Information about the protections available to whistleblowers under
  the Corporations Act (Part 9.4AAA)
- Who can receive a whistleblower disclosure (eligible recipients
  include directors, senior managers, auditors, actuaries)
- How the company will investigate disclosures
- How the company will support and protect whistleblowers from detriment
- How the policy is made available to officers and employees

**Penalty:** Failing to have a compliant whistleblower policy is a
strict liability offence. The policy must be made available to officers
and employees.

### Step 10: Registered Office

Under ss142-146 of the Corporations Act (and s100 for the Address for
Service), every company must have:

- [ ] **Registered office** — A physical address in Australia. Must not
  be a PO Box. Must be open to the public during business hours (at
  least some reasonable hours on business days). Documents served at
  the registered office are effectively served on the company
- [ ] Must be accessible — if a process server cannot locate the office
  or it is unattended, the company risks default judgment
- [ ] Must be notified to ASIC (and any change within 28 days)

**Common practice:** Many Pty Ltd companies use their accountant's or
solicitor's office address as their registered office. This is
permitted provided the accountant/solicitor has consented (s146).

**Display of company name:** The company name must be displayed
prominently at the registered office and every place of business open
to the public (s144). The company's ACN must appear on all public
documents and negotiable instruments (s153).

### Step 11: Penalties Framework

ASIC and the ATO have extensive enforcement powers. The key penalty
categories under the Corporations Act are:

| Type | Description | Example Amount |
|---|---|---|
| Late lodgment fees | Late annual statement, late Form 484 | $93-$387+ |
| Infringement notices | ASIC can issue for specified contraventions | Up to ~$13,320 for individuals |
| Civil penalties | Court-ordered | Up to $1.11M+ for individuals (as at 2025, adjusted for CPI) |
| Criminal penalties | Prosecution | Fines and/or imprisonment (up to 15 years for serious offences) |
| Director personal liability | PAYG, super, insolvent trading | Personal liability for amounts owed + penalties |
| Disqualification | ASIC or court ordered | Automatic in some cases (bankruptcy, conviction) |

**Director liability for company debts:**
- **PAYG withholding and superannuation** — directors are personally
  liable for unpaid amounts under the director penalty regime
- **Insolvent trading (s588G)** — personal liability for debts incurred
  while the company was insolvent
- **Uncommercial transactions (s588FB)** — liquidator can recover
  transactions entered into while insolvent
- **Breach of directors' duties** — civil penalties, compensation orders,
  and disqualification

**Practical compliance checklist — annual review:**

```
ANNUAL COMPLIANCE CHECKLIST — [COMPANY NAME] ACN [NUMBER]

[ ] ASIC annual statement reviewed and lodged (within 2 months of review date)
[ ] Annual review fee paid
[ ] Director IDs confirmed for all current directors
[ ] Registered office address confirmed — still valid, still accessible
[ ] ASIC notifications up to date (director changes, share issues, address
    changes — all within 28 days)
[ ] Register of members current
[ ] Register of directors current
[ ] Minute books up to date (meetings within last month minuted)
[ ] Deeds register current
[ ] PPSR registrations reviewed — any new security interests registered?
[ ] PPSR searches before any major asset purchases
[ ] BAS lodged for all periods (within deadlines)
[ ] Income tax return lodged (or on track with tax agent)
[ ] FBT return lodged (if applicable — FBT year ends 31 March)
[ ] STP finalisation completed (by 14 July)
[ ] Superannuation paid for all quarters (by 28th of month after quarter)
[ ] Modern slavery statement prepared (if revenue $100M+)
[ ] Whistleblower policy in place and accessible (if applicable)
[ ] Company name displayed at registered office and places of business
[ ] Financial records maintained and accessible in Australia (7 years)
[ ] Insurance — D&O, public liability, workers' comp (state-based) current
[ ] Any foreign investment / FIRB conditions being complied with
```

### Output Format

```markdown
## Corporate Compliance Assessment: [Company Name] ACN [Number]

### Company Profile
- Type: [Pty Ltd / Public / Trustee]
- Financial year: [e.g., 1 July — 30 June]
- Revenue: [approximate — determines modern slavery, whistleblower thresholds]
- Employees: [approximate — determines large proprietary status]
- Review date: [date]

### Compliance Status Summary

| Obligation | Status | Action Required | Deadline |
|---|---|---|---|
| ASIC Annual Statement | [Current / Overdue] | [Action] | [Date] |
| Director IDs | [All current / Missing] | [Action] | [Date] |
| Registered Office | [Compliant / Issue] | [Action] | [Date] |
| Company Registers | [Up to date / Gaps] | [Action] | [Date] |
| PPSR | [Reviewed / Needs review] | [Action] | [Date] |
| BAS / GST | [Lodged / Overdue] | [Action] | [Date] |
| Income Tax Return | [Lodged / Pending] | [Action] | [Date] |
| Superannuation | [Paid / Overdue] | [Action] | [Date] |
| STP | [Current / Issue] | [Action] | [Date] |
| FBT | [Lodged / N/A] | [Action] | [Date] |
| Modern Slavery | [Reported / N/A] | [Action] | [Date] |
| Whistleblower Policy | [In place / Missing] | [Action] | [Date] |

### Overdue Items and Penalty Estimates

[For each overdue item, calculate estimated late fees and penalties.
Flag director penalty exposure for PAYG/super.]

### Remediation Plan

[Prioritised list of actions, with deadlines and responsible parties]
```

## References

**Key Legislation:**
- Corporations Act 2001 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/ca2001172/
- Personal Property Securities Act 2009 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/ppsa2009274/
- Modern Slavery Act 2018 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/msa2018170/
- Taxation Administration Act 1953 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/taa1953269/

**Key Regulators:**
- ASIC: https://asic.gov.au/
- ABRS (Director ID): https://www.abrs.gov.au/
- ATO: https://www.ato.gov.au/
- PPSR: https://www.ppsr.gov.au/
- Modern Slavery Register: https://modernslaveryregister.gov.au/

**Related Skills:**
- `board-minutes-au` — board meeting minutes, governance
- `written-consent-au` — circulating resolutions, s127 execution
- `corporate-compliance-scan-au` — agent-side compliance scan
- `director-duties-scan-au` — director duties risk scan
