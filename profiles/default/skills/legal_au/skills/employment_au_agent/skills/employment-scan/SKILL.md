---
name: employment-scan-au
description: >
  Agent-side employment scan — run this against a new engagement, hiring
  decision, or role description to identify Fair Work Act compliance risks.
  Checks worker type (employee/casual/contractor), Award coverage, NES
  minimums, sham contracting risk, record-keeping obligations, and modern
  slavery reporting. Operational scanner, not legal education. Use when user
  says "scan this role", "check this engagement", "is this hiring compliant",
  "classify this worker", "what Award applies".
argument-hint: "[describe the role/engagement — industry, duties, proposed classification, hours, pay, contract terms]"
---

# Employment Scan — Pre-Engagement Compliance (Agent-Side)

## ⚠️ Disclaimer (Must Include in Every Output)

> **This is not legal advice.** I am an AI assistant, not a solicitor or
> barrister. This scan identifies potential compliance issues under the Fair
> Work Act 2009 (Cth), National Employment Standards, Modern Awards, and
> related legislation. It is not a substitute for professional legal advice.
> Misclassification, underpayment, and Award breaches carry significant
> penalties (up to $93,900 per contravention for companies). General
> protections claims carry uncapped compensation.
>
> I cannot be held liable for any loss or damage arising from reliance on
> this scan. The decision to engage a worker — and the classification and
> compliance strategy — is yours. If significant risks are identified,
> brief an Australian employment solicitor before proceeding.

## What This Does

Scans a proposed engagement for Fair Work Act compliance risks. Identifies
the correct worker classification, checks Award coverage, verifies NES
compliance, flags sham contracting risk, surfaces record-keeping obligations,
and checks modern slavery reporting requirements. The human-facing
`hiring-review-au` skill explains the law. This skill flags the risks.

## Scan Protocol

### Step 1: Identify the Industry and Role

- [ ] What industry? (healthcare, retail, construction, hospitality, IT, etc.)
- [ ] What is the role title and key duties?
- [ ] What qualifications or licences are required?
- [ ] Who does the worker report to? Who controls how, when, and where the work
  is done?
- [ ] What state/territory? (affects WHS regulator, workers comp, long service
  leave, payroll tax)

### Step 2: Classify Worker Type

Determine: **Employee (full-time/part-time)**, **Casual**, or **Contractor**.

**Employee indicators:**
- Employer controls how, when, where work is done
- Worker must perform the work personally (no delegation)
- Employer provides tools, equipment, systems
- Worker is paid for time (salary/hourly)
- Worker works exclusively or primarily for one employer
- Worker is integrated into the employer's business
- Worker entitled to leave (annual, sick, etc.)

**Casual indicators:**
- No firm advance commitment to ongoing work (per *Rossato* [2021] HCA 23)
- Irregular, variable hours
- Paid casual loading (25%) in lieu of leave
- Can accept or decline shifts
- After 6 months (12 for small business) of regular hours → may have
  conversion rights (2024 reforms)

**Contractor indicators** (see also `worker-classification-au`):
- Comprehensive written contract giving the worker genuine autonomy
- Worker provides own tools/equipment
- Worker can delegate/subcontract
- Paid for results (fixed fee), not time
- Operates under own ABN, own business name
- Invoices for work, handles own tax and super
- Bears commercial risk (profit or loss)

**Decision matrix:**

| Factor | Employee (FT/PT) | Casual | Contractor |
|---|---|---|---|
| Control by engager | High | Moderate (shift-by-shift) | Low |
| Personal service | Required | Required per shift | Not required |
| Tools/equipment | Engager provides | Engager usually provides | Worker provides |
| Payment | Time-based | Time-based + loading | Task/result-based |
| Leave entitlements | Yes (NES) | No (loading instead) | No |
| ABN / invoices | No | No | Yes |
| Risk | Engager bears | Engager bears | Worker bears |

**Red flag — possible sham contracting (s357):**
- [ ] Worker called a "contractor" but treated like an employee
- [ ] Worker works exclusively for one business
- [ ] Worker uses the business's equipment, systems, uniform
- [ ] Worker has no real autonomy
- [ ] Worker was an employee who was "converted" to contractor
- [ ] No comprehensive written contract
- [ ] Risk rating: 🔴 / 🟠 / 🟡 / 🟢

**Superannuation trap (s12(3) SGAA):**
- [ ] Even if genuinely a contractor, is the contract *wholly or principally*
  for the worker's labour? → If yes, SG (currently 11.5%) is payable

### Step 3: Check Award Coverage

- [ ] Which Modern Award applies? (or is this Award/EA-free?)
  - Use FWO's "Find My Award" if uncertain: https://www.fairwork.gov.au/employment-conditions/awards/find-my-award
- [ ] What is the correct classification level under that Award?
  - Check the classification descriptors in the Award (skills, qualifications,
    autonomy, supervision of others, decision-making)
  - **Common error:** classifying at the base level when duties match a higher
    level → underpayment
- [ ] Does an Enterprise Agreement apply? If yes:
  - Does it cover this role at the proposed classification?
  - Does the proposed pay pass the Better Off Overall Test (BOOT) against
    the Award?
- [ ] Is the proposed pay rate at or above the Award minimum for the
  classification level?
  - Check: base rate + allowances + penalty rates + overtime + loadings
  - Annualised salary arrangements must specify what Award entitlements
    are covered and include annual reconciliation (from 2023 Award reforms)

**Quick check table:**

| Element | Proposed | Award/EA Minimum | Compliant? |
|---|---|---|---|
| Award | [name] | [correct Award] | ✅ / ❌ |
| Classification | [level] | [correct level] | ✅ / ❌ |
| Base rate | [$X/hr] | [$Y/hr] | ✅ / ❌ |
| Casual loading (if applicable) | [%] | 25% | ✅ / ❌ |
| Overtime rates | [stated?] | [Award rates] | ✅ / ❌ |
| Saturday penalty | [stated?] | [Award rates] | ✅ / ❌ |
| Sunday penalty | [stated?] | [Award rates] | ✅ / ❌ |
| Public holiday rates | [stated?] | [Award rates] | ✅ / ❌ |

### Step 4: NES Minimums Check

Confirm all 11 National Employment Standards are understood and will be met:

- [ ] **Max weekly hours** (s62): 38 + reasonable additional hours. Reasonable
  = role, personal circumstances, notice, patterns. Employer must not require
  unreasonable hours
- [ ] **Flexible work requests** (s65): right to request after 12 months for
  eligible employees (parenting, carer, disability, 55+, family violence).
  Employer must respond in 21 days, can refuse only on reasonable business
  grounds
- [ ] **Parental leave** (ss70-85): 12 months unpaid (can extend 12 months).
  Applies to all employees (including casuals with 12+ months regular service)
- [ ] **Annual leave** (ss87-94): 4 weeks/year (5 for shiftworkers). Accrues
  progressively. Cannot be unreasonably refused. Cashing out restricted
- [ ] **Personal/carer's leave** (ss96-107): 10 days/year (accrues for FT/PT).
  2 days unpaid carer's per occasion. Casuals: unpaid carer's leave only
- [ ] **Compassionate leave** (s104-106): 2 days/occasion. Covers miscarriage
  (from 2023)
- [ ] **Community service leave** (ss108-112): jury duty, emergency management.
  Jury duty: employer make-up pay (10 days)
- [ ] **Long service leave** (ss113): state/territory legislation. Typically
  8.667 weeks after 10 years. State-specific requirements
- [ ] **Public holidays** (ss114-116): paid day off. Reasonable request to work
  may be refused. Penalty rates for working public holidays
- [ ] **Notice of termination** (s117): 1-5 weeks based on service. Additional
  week for 45+ with 2+ years' service
- [ ] **Fair Work Information Statement** (ss124-125): must be provided to
  every new employee before or ASAP after starting

**Also check — right to disconnect (ss333M-333S, from 26 August 2024):**
- [ ] For roles with expected after-hours contact: is this reasonable?
- [ ] Are on-call/overtime provisions in the Award being applied?
- [ ] Employment contract/policy should address the right to disconnect

### Step 5: Employment Type Specific Checks

**If casual:**
- [ ] Is the engagement genuinely casual? (no firm advance commitment —
  *Rossato* test)
- [ ] Casual loading (25% minimum) being paid?
- [ ] Casual Employment Information Statement (post-2024 expanded version)
  provided? → mandatory
- [ ] After 6 months of regular hours → conversion right arises (employer
  must offer, or employee can request)
- [ ] Employer must respond to conversion request within 21 days in writing
- [ ] Refusal only on reasonable business grounds (must be based on facts,
  not preference)

**If fixed-term:**
- [ ] Genuine reason for fixed term? (project, funding, seasonal, cover for
  leave)
- [ ] 2-year maximum or 2 renewals (whichever is shorter) — from Dec 2023
  reforms
- [ ] Fixed Term Contract Information Statement provided?
- [ ] Cascade risk: if fixed-term contract is not genuine, it may be treated
  as permanent employment

**If part-time:**
- [ ] Regular pattern of hours specified in writing?
- [ ] Overtime provisions: Award overtime rates apply for hours beyond agreed
  part-time hours (but within 38 hours — check Award-specific rules)
- [ ] Guaranteed hours — cannot unilaterally vary

### Step 6: Record-Keeping Check (s535)

Employers must keep records for 7 years. Key records:

- [ ] Employee name, commencement date, employment type
- [ ] Award/EA coverage and classification level
- [ ] Pay rate — base + loadings + allowances + penalty rates
- [ ] Hours worked — including start/finish times, overtime
- [ ] Leave records — accruals, taken, balances (annual, personal, other)
- [ ] Superannuation contributions — amount, date, fund
- [ ] Termination records (if applicable)
- [ ] Casual Employment Information Statement issued (date, if casual)
- [ ] Fixed Term Contract Information Statement issued (date, if fixed-term)
- [ ] Fair Work Information Statement issued (date)
- [ ] Records must be: legible, in English, readily accessible, kept for 7 years

**Penalty for non-compliance:** Civil remedy provision — FWO can seek penalties.

### Step 7: Modern Slavery Reporting Check

Under the *Modern Slavery Act 2018* (Cth):

- [ ] Is the employer an entity with **consolidated revenue of $100M or more**
  per financial year?
- [ ] If YES → annual Modern Slavery Statement required (within 6 months of
  end of reporting period)
- [ ] Statement must cover: structure, operations, supply chains, risks of
  modern slavery, actions taken to assess and address risks, due diligence
  and remediation processes
- [ ] Published on the Australian Government's Modern Slavery Register
- [ ] Relevant at hiring stage if the employer is in scope: hiring practices,
  supply chain workforce, overseas recruitment agents, labour hire
- [ ] NSW has its own Modern Slavery Act with different thresholds — check if
  the entity has employees in NSW

If employer is below $100M → not required to report, but voluntary reporting
is encouraged.

### Step 8: Background Check Compliance

If background checks are part of the hiring process:

- [ ] Privacy Act 1988: APP entity (turnover >$3M or health information)?
  If yes, APPs apply to collection
- [ ] Privacy notice provided? (what is collected, why, who it is shared with)
- [ ] Consent obtained for police checks, credit checks?
- [ ] Spent convictions: not disclosable under state legislation (unless
  exception applies — child-related work, security roles)
- [ ] Medical checks: only information relevant to inherent requirements of
  the role. Cannot discriminate on disability (s351 FW Act, DDA 1992)
- [ ] Working with Children Check: mandatory for child-related roles?
  State-specific

### Step 9: Red Flags That Need a Solicitor

Flag immediately — do not attempt to resolve through this scan alone:

- Worker engaged as contractor but looks like an employee (sham contracting
  risk — potential penalties of $93,900 per contravention)
- Role is Award-free and the employer intends to pay below Award rates for a
  similar role (risk of incorrect classification)
- Worker is a visa holder — additional obligations (sponsorship, work
  conditions, 457/482 visa requirements)
- The engagement involves labour hire — additional state licensing requirements
  (QLD, VIC, SA have labour hire licensing schemes)
- Modern slavery risks in the supply chain
- Any general protections red flag in the hiring process (refusing to hire
  based on: pregnancy, past workers comp claim, age, union membership, etc.)
- Proposed pay structure is complex (salary sacrificing, commission-only,
  piece rates, cash payments) — high risk of underpayment
- Cross-border issues (overseas worker, multiple jurisdictions)

## Output Format

```markdown
## Employment Scan: [Role / Engagement]

**Industry:** [industry]
**State:** [NSW / VIC / QLD / etc.]
**Engagement type proposed:** [FT / PT / casual / fixed-term / contractor]
**Proposed pay:** [$X / hour or $X / year, plus loadings/allowances]

### Classification
| Factor | Finding | Indicator |
|---|---|---|
| Control by engager | [description] | Employee / Contractor / Mixed |
| Personal service | [description] | |
| Equipment/tools | [description] | |
| Payment method | [description] | |
| Autonomy | [description] | |
| ABN / invoicing | [description] | |
| **Primary classification** | [Employee / Casual / Contractor] | |
| **Confidence** | [High / Medium / Low] | |

### Sham Contracting Risk
🔴 / 🟠 / 🟡 / 🟢
[Reasoning: indicators present? Written contract? Control level?]

### Superannuation (if contractor)
**SG payable under s12(3)?** [Yes / No] — contract is [wholly or principally for labour / not]

### Award Coverage
| Element | Status | Detail |
|---|---|---|
| Applicable Award | [Award name or "None"] | |
| Classification level | [level] | |
| Base rate (proposed) | [$X] | [Above/At/Below minimum] |
| Casual loading | [25% / other] | |
| Overtime/penalty rates | [stated / not stated] | |

### NES Compliance Scan
| Standard | Status | Issue |
|---|---|---|
| Max weekly hours (38) | ✅ | |
| Annual leave (4/5 wks) | ✅ | |
| Personal leave (10 days) | ✅ | |
| Compassionate leave | ✅ | |
| Public holidays | ✅ | |
| Parental leave | ✅ | |
| Long service leave | ✅ | [state-specific] |
| Notice of termination | ✅ | [N/A at hiring stage] |
| Fair Work Information Statement | ❌ | [not yet provided] |
| Right to disconnect | ⚠️ | [after-hours contact expected — address in contract] |

### Casual Conversion (if applicable)
- [ ] Genuine casual engagement? [Yes / No]
- [ ] Casual Employment Information Statement provided? [Yes / No]
- [ ] Conversion rights arise after [6 months / 12 months for small business]?

### Fixed-Term Check (if applicable)
- [ ] Genuine reason? [Yes / No]
- [ ] Within 2-year / 2-renewal limit? [Yes / No]

### Record-Keeping
| Record | Required | Status |
|---|---|---|
| Commencement details | Yes | |
| Award/classification | Yes | |
| Pay rates | Yes | |
| Hours records | Yes | |
| Leave records | Yes | |
| Super records | Yes | |
| Information statements | [if casual/fixed-term] | |

### Modern Slavery
**Reporting required?** [Yes / No] — revenue [$X], threshold $100M
**If yes:** annual Modern Slavery Statement required within 6 months of EOFY

### Background Checks
| Check Type | Lawful? | Conditions |
|---|---|---|
| [check type] | ✅ / ❌ | [consent, relevance, spent convictions] |

### Issues Found

| # | Issue | Risk | Recommended Action |
|---|---|---|---|
| 1 | [description] | 🔴 / 🟠 / 🟡 | [specific fix] |
| 2 | [description] | | |

### Red Flags (Escalate to Solicitor)
- [Any issues requiring professional legal advice]

### Overall Compliance Rating
🔴 HIGH RISK / 🟠 MEDIUM-HIGH / 🟡 MEDIUM / 🟢 LOW

---

**This is not legal advice.** It is a pre-engagement compliance scan.
Classification, pay, and Award decisions should be reviewed by an
Australian employment solicitor before engagement. The Fair Work Ombudsman
can audit employment records and seek penalties for non-compliance.
```

## Reference

- `/Users/max/Code/vibelaw/au/reference/EMPLOYMENT_WORKPLACE.md`
- `/Users/max/Code/vibelaw/au/skills/employment_au/skills/worker-classification/SKILL.md` — contractor vs employee analysis
- `/Users/max/Code/vibelaw/au/skills/employment_au/skills/hiring-review-au/SKILL.md` — full hiring compliance review
- Fair Work Act 2009 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/fwa2009112/
- Superannuation Guarantee (Administration) Act 1992: https://www.austlii.edu.au/au/legis/cth/consol_act/sgaa1992389/
- Modern Slavery Act 2018 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/msa2018217/
- Fair Work Ombudsman: https://www.fairwork.gov.au
- Fair Work Commission: https://www.fwc.gov.au
- Fair Work Ombudsman "Find My Award": https://www.fairwork.gov.au/employment-conditions/awards/find-my-award
- Australian Government Modern Slavery Register: https://modernslaveryregister.gov.au
- Privacy Act 1988 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/pa1988108/
