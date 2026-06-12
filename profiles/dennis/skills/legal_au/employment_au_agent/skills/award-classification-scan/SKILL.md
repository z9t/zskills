---
name: award-classification-scan-au
description: >
  Agent-side award classification scan — run this against a role description
  to check correct classification under a Modern Award. Identifies applicable
  Award, matches duties to classification descriptors, flags over/under-
  classification, checks junior/apprentice/trainee rates, checks supported
  wage applicability, and flags if no Award covers (NES-only). Use when user
  says "scan this role for Award classification", "check if this job is
  classified correctly", "what Award level should this role be", "audit
  classification across positions".
argument-hint: "[paste the role description / job ad / position description, and identify the employer's industry if known]"
---

# Award Classification Scan (Agent-Side)

## ⚠️ Disclaimer (Must Include in Every Output)

> **This is not legal advice.** I am an AI assistant, not a solicitor or
> barrister. This scan identifies potential classification issues under
> Australian Modern Awards but is not a substitute for professional legal
> advice. Award classification is fact-specific — incorrect classification
> can mean years of underpayment liability (6-year FWO audit window,
> penalties of up to $93,900 per contravention for companies). The Fair
> Work Ombudsman actively prosecutes classification-related underpayments.
>
> I cannot be held liable for any loss or damage arising from reliance on
> this scan. The decision to reclassify workers — and the legal strategy —
> is yours, and the liability is yours. If the scan identifies significant
> classification risk, brief an Australian employment solicitor.

## What This Does

Scans a role description against the Modern Award system to check
classification accuracy. Identifies which Award applies, which
classification level the duties match, and flags over-classification
(paying below correct rate) or under-classification (paying above
the required level — less risk but may signal incorrect duty
allocation). Checks junior, apprentice, trainee, and supported
wage applicability. The human-facing `wage-hour-qa-au` skill
explains the law. This skill flags the risks.

## Scan Protocol

### Step 1: Identify the Applicable Modern Award

Determine which of the 121 Modern Awards covers this role. Classification
is the second step — Award identification must come first.

**Method — industry first, then occupation:**

- [ ] What is the employer's primary business activity? (not the worker's
  role — the employer's industry)
  - "Retail shop" → General Retail Industry Award 2020
  - "Restaurant, café, pub" → Hospitality Industry (General) Award 2020
  - "Takeaway, quick-service food" → Fast Food Industry Award 2020
  - "Office-based business" → check occupation — may be Clerks — Private
    Sector Award 2020
  - "Construction site" → Building and Construction General On-Site Award 2020
  - "Warehouse, factory, production" → Manufacturing and Associated
    Industries Award 2020
  - "Aged care facility" → Aged Care Award 2020
  - "Cleaning company" → Cleaning Services Award 2020
  - "Medical/dental practice" → Health Professionals and Support Services
    Award 2020
  - "Transport/logistics" → Road Transport and Distribution Award 2020
    or relevant transport Award
- [ ] Does the role have an occupational Award that applies regardless
  of the employer's industry?
  - Clerical/administrative → Clerks — Private Sector Award 2020
  - Professional employees → Professional Employees Award 2020
  - Nurses → Nurses Award 2020
  - Teachers (non-government) → Educational Services (Teachers) Award 2020
- [ ] Check the Award's **coverage clause** (usually clause 4). Look at:
  - Employer coverage — which industries are covered
  - Employee coverage — which classes of employees are covered
  - Exclusions — management, high-income, specific occupations
- [ ] **Award-free?** A role may not be covered by any Award if:
  - The employee's duties are genuinely managerial and they earn above
    the high-income threshold (currently $167,500 as at July 2024) AND
    no Award would otherwise apply
  - The employer's industry is not covered by any Award AND the role
    is not covered by an occupational Award
  - → Flag: **uncommon**. Most Australian employees are Award-covered
  - If Award-free: NES only — national minimum wage, 38-hour week,
    annual leave, personal leave, etc.

**Output:**
- Award identified: [Award name]
- Confidence: [High / Medium / Low]
- Basis: [industry + brief reasoning]

### Step 2: Extract Classification Descriptors

Once the Award is identified, locate the classification structure.
Most Awards have classifications in a Schedule (usually Schedule A
or B) or within the body of the Award (clause 14-18 typically).

**Classification structure scan:**

For each level in the classification structure, extract:

- **Level title** (e.g., "Retail Employee Level 1", "Food and Beverage
  Attendant Grade 2")
- **Key descriptors**:
  - Qualifications required (none, Certificate III, trade, degree)
  - Experience level (induction/training period, experienced, advanced)
  - Supervision received (close, general, limited)
  - Supervision given (none, may oversee 1-2, coordinates team)
  - Autonomy and judgment (follows instructions, exercises discretion,
    independent decision-making)
  - Typical tasks associated with that level

**Example extraction (General Retail Industry Award):**

```
Level 1:
- New employee; first 3 months
- No retail experience required
- Works under direct supervision
- Basic selling, stock filling, cleaning, bagging
- No cash handling alone; no supervisory duties

Level 2:
- Experienced retail worker; beyond induction
- Can work without constant supervision
- Cash handling, basic merchandising, stock control
- May open/close under supervision
- No supervisory duties

Level 3:
- Advanced retail skills; trade qualification or equivalent
- Supervisor of Level 1-2 employees (≥3 employees)
- Rostering, ordering, stock management
- Merchant skills (buying, pricing, markdowns)

Level 4:
- Senior supervisor / assistant manager
- Manages a department or section
- Budget responsibility
- Hiring/firing input

Level 5:
- Store manager / equivalent
- Full store responsibility
- Profit and loss accountability
- Sets strategy for the store
```

### Step 3: Match Role Duties to Classification Level

Parse the role description. For each element of the role description,
match it to the closest classification descriptor.

**Build a duty-to-classification matrix:**

| Duty from Role Description | Matches Classification | Level | Confidence |
|---|---|---|---|
| "Assist customers with product selection" | Basic selling — Level 1 descriptor | Level 1 | High |
| "Handle cash, process refunds, balance till" | Cash handling — Level 2 descriptor | Level 2 | High |
| "Open and close the store, key holder" | Opening/closing under supervision — Level 2 / independently — Level 3 | Level 2-3 | Medium |
| "Supervise a team of 4 casual staff" | Supervise 3+ — Level 3 descriptor | Level 3 | High |
| "Order stock, manage inventory levels" | Stock management — Level 3 descriptor | Level 3 | High |
| "Responsible for store P&L" | Profit and loss accountability — Level 5 descriptor | Level 5 | High |

**Rules for matching:**

1. **Don't match the job title — match the duties.** "Store Manager"
   might actually be a Level 3 supervisor if the employer is small
   and the duties don't match Level 5 descriptors
2. **The majority of duties determines the level**, not the highest
   or lowest. If 80% of the work is Level 2 duties and 20% is
   occasional Level 3 duties, the correct classification is likely
   Level 2
3. **"And/or" descriptors**: If the Award says "may perform A and/or B",
   occasional performance of a higher-level task does not automatically
   reclassify the worker upward
4. **Supervision is a classification accelerator**: Duties that involve
   supervising others almost always push the classification up at least
   one level from the base for that type of work
5. **Qualifications matter**: If the Award requires trade qualifications
   for a level (e.g., Certificate III in Commercial Cookery for Cook
   Grade 3 under Hospitality Award) and the worker doesn't hold them,
   they cannot be classified at that level — even if they're doing
   equivalent work

### Step 4: Flag Classification Issues

Compare the role's actual (or stated) classification against the
matched classification.

**Over-classification** (worker classified higher than duties warrant):
- Worker is being paid above the minimum for their actual role
- Risk: **low** from an underpayment perspective (worker is receiving
  more than required). But may indicate misallocation of duties,
  budget problems, or upcoming restructure
- If systemic across a workforce: could indicate poor classification
  governance, but not an FWO issue
- ⚠️ Exception: if the employer is using a higher classification to
  absorb penalty/overtime entitlement (i.e., "we pay you at Level 3
  so you don't get overtime"), this is likely a contravention
- Flag: 🟢 Low risk

**Under-classification** (worker classified lower than duties warrant):
- Worker is being underpaid — they're doing Level 3 work at Level 1
  pay
- Risk: **high**. This is a wage underpayment. FWO audit exposure
  extends 6 years back from date of contravention
- Calculate estimated underpayment: (correct Level rate − actual
  Level rate) × hours per week × weeks worked
- Flag: 🔴 High risk — immediate correction required

**Borderline** (duties span two classification levels):
- If the worker's duties are approximately 50/50 between two levels,
  the worker is likely entitled to the higher classification
- Flag: 🟠 Medium risk — get advice

### Step 5: Junior, Apprentice, and Trainee Rate Check

If the role description mentions age, apprenticeship, or traineeship,
run additional checks.

**Junior rates:**
- [ ] Is the worker under 21?
- [ ] If yes → is the employer paying the junior percentage of the
  adult classification rate?
- [ ] Has the worker recently had a birthday that should have triggered
  an increase? (e.g., turned 18 — went from 70% to 80%; turned 20 —
  went from 90% to 100%)
- [ ] Are penalty/overtime rates calculated on the adult rate or the
  junior rate? (Award-specific — some calculate penalties on the
  junior rate, others on the adult rate)

**Checklist for junior rates:**

| Age | Award % | Adult Classification Rate | Junior Rate | Actual Paid | Compliant? |
|---|---|---|---|---|---|
| 17 | 60% | $25.00/hr | $15.00/hr | $15.00/hr | ✅ |
| 18 | 70% | $25.00/hr | $17.50/hr | $16.00/hr | ❌ — shortfall $1.50/hr |

**Apprentice rates:**
- [ ] What year of apprenticeship is the worker in? (Year 1, 2, 3, or 4)
- [ ] Did the worker complete Year 12? (affects apprentice rate in
  some Awards)
- [ ] Is the worker doing a competency-based apprenticeship? (different
  progression rules)
- [ ] Is the worker being paid for TAFE/off-the-job training time?
  (most Awards require this)

**Trainee rates:**
- [ ] Is the worker on a formal traineeship registered with the state
  training authority?
- [ ] What is their highest year of school completed?
- [ ] What year of the traineeship are they in?
- [ ] Apply National Training Wage Schedule (Miscellaneous Award 2020,
  Schedule E)

### Step 6: Supported Wage Check (if applicable)

- [ ] Does the role description mention the worker has a disability
  affecting productive capacity?
- [ ] Is the worker being paid less than the full Award rate?
- [ ] If yes → is there a formal supported wage assessment by an
  accredited assessor?
- [ ] Is there a written supported wage agreement?
- [ ] Has the assessment been renewed in the last 12 months?
- [ ] If the worker is assessed at 100% productive capacity → must be
  paid the full Award rate
- [ ] If no formal assessment exists but the worker is paid below the
  Award rate → 🔴 High risk — this is a wage underpayment, not a
  supported wage arrangement

### Step 7: Award-Free Classification

If no Award covers the role (rare):

- [ ] Confirm: employer's industry is not covered by any Award AND
  no occupational Award applies AND employee earns above the
  high-income threshold (currently $167,500) or does genuinely
  senior managerial work
- [ ] If Award-free: confirm that NES entitlements are still provided
  (38-hour week, 4 weeks annual leave, 10 days personal leave,
  public holidays, notice of termination, redundancy pay if applicable)
- [ ] Flag: Award-free classification should be confirmed by an
  employment solicitor — misclassifying an Award-covered employee
  as Award-free is a significant underpayment risk
- [ ] If the employer pays the national minimum wage to an Award-free
  employee doing work that would be classified under an Award →
  flag this. The FWO will look at the substance of the work

### Step 8: Enterprise Agreement Interaction

- [ ] Is there an enterprise agreement in place? (Check FWC website
  — agreements are publicly searchable)
- [ ] If yes → does the agreement's classification structure match
  or diverge from the Award classification?
- [ ] Does the agreement pass the Better Off Overall Test (BOOT)
  against the Award classification?
- [ ] If the agreement has its own classification levels → map the
  role to the agreement classification, not the Award

### Step 9: Red Flags

Flag these immediately — they indicate significant risk:

- **Under-classification for an extended period** (years): potential
  six-figure backpay liability
- **Systemic pattern**: multiple employees in the same role classified
  at the wrong level → FWO treats as serious contravention; higher
  penalties
- **Deliberate misclassification**: employer knows the correct
  classification but uses a lower one to reduce wage costs → potential
  for civil penalty proceedings, director accessorial liability (s550)
- **No classification on payslip**: employer is not recording the Award
  classification → ss535-536 breach; FWO audit red flag
- **Misclassification intersects with visa status**: underpaying
  temporary visa holders raises additional enforcement risks (FWO
  priority area; potential immigration consequences for employer)
- **Worker has made a complaint about classification**: adverse action
  risk if the employer takes any detrimental action in response
- **No written records of classification decision**: if the FWO
  audits, the employer should be able to demonstrate the basis for
  the classification decision

## Output Format

```markdown
## Award Classification Scan: [Role Title]

**Employer industry:** [industry]
**Role title:** [as stated in role description]
**Role type:** [Full-time / part-time / casual]
**Date of scan:** [date]

### 1. Applicable Award

**Award:** [Award name and year]
**Confidence:** [High / Medium / Low]
**Reasoning:** [industry + occupation analysis]
**Award coverage clause:** [clause reference]

### 2. Classification Structure (Relevant Levels)

| Level | Title | Key Descriptors | Indicative Rate (weekly) |
|---|---|---|---|
| Level 1 | [title] | [summary] | [$X] |
| Level 2 | [title] | [summary] | [$X] |
| Level 3 | [title] | [summary] | [$X] |

### 3. Duty-to-Classification Matching

| Duty from Role Description | Best Match Level | Match Strength | Notes |
|---|---|---|---|
| [duty 1] | Level X | Strong / Moderate / Weak | [reasoning] |
| [duty 2] | Level X | Strong / Moderate / Weak | [reasoning] |
| [duty 3] | Level X | Strong / Moderate / Weak | [reasoning] |

### 4. Classification Finding

**Matched classification:** [Level X — title]
**Confidence:** [High / Medium / Low]
**Majority of duties:** [summary of which level the duties most
  closely align with]
**Any duties exceeding this level?** [Yes — list / No]
**Any duties below this level?** [Yes — list / No]
**If the role is currently classified at:** [level] → [comment on match]

### 5. Classification Risk Assessment

| Issue | Risk Level | Detail |
|---|---|---|
| Under-classification | 🔴 High / 🟠 Medium / 🟢 Low | [if applicable: estimated annual underpayment: $X] |
| Over-classification | 🟢 Low | [if applicable] |
| Borderline | 🟠 Medium | [if duties straddle two levels — recommend higher] |
| Junior rate applicable? | See below | [if the worker appears to be under 21] |
| Supported wage issue? | See below | [if applicable] |
| Award-free? | See below | [if no Award appears to cover] |

### 6. Junior / Apprentice / Trainee Check

[If applicable — rate table, birthday-triggered increase check, TAFE
time payment check]

### 7. Supported Wage Check

[If applicable — assessment status, agreement status, payment
percentage vs assessed capacity]

### 8. Enterprise Agreement

**EA in place?** [Yes / No / Unknown]
**EA name:** [if known]
**BOOT compliance concern?** [if applicable]

### 9. Pay Slip Compliance

| Requirement | Met? | Detail |
|---|---|---|
| Award classification shown? | ✅ / ❌ | |
| Ordinary hours and rate shown? | ✅ / ❌ | |
| Penalty/OT hours and rates separate? | ✅ / ❌ | |

### 10. Estimated Backpay (if under-classified)

**Period:** [estimated period of under-classification]
**Weekly shortfall:** $X.XX
**Estimated total shortfall:** $X.XX (over [weeks/months/years])
**6-year FWO exposure:** $X.XX (if under-classification continued for
  the full audit window)

### 11. Red Flags

- [ ] [Any red flags from Step 9 — e.g., systemic pattern, no payslip
  classification, visa status intersection, complaint received]

### 12. Recommended Action

1. [Immediate: reclassify to correct level / adjust pay rate / pay backpay]
2. [Rectify payslips — ensure Award classification appears on every payslip]
3. [If systemic: audit all positions against Award classification
   descriptors]
4. [If significant underpayment: brief employment solicitor before
   any admission to FWO]
5. [Record the basis for classification decision — written rationale
   to produce on FWO audit]
6. [Set calendar reminder for Annual Wage Review rate changes
   (typically operative 1 July)]

---

**This is not legal advice.** This is an Award classification risk
scan. Classification errors under Modern Awards carry significant
financial and legal risk, including backpay orders and civil penalties.
The Fair Work Ombudsman can audit 6 years back. If this scan identifies
under-classification, brief an Australian employment solicitor before
taking corrective action — the manner of correction (including
communication to affected workers) can have legal implications.

## Reference

- `/Users/max/Code/vibelaw/au/reference/EMPLOYMENT_WORKPLACE.md`
- Fair Work Act 2009 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/fwa2009112/
  - ss134-151: Modern Awards
  - ss535-536: record-keeping and payslips
  - s544: 6-year limitation period for contraventions
  - s550: accessorial liability
- Fair Work Commission Modern Awards list: https://www.fwc.gov.au/awards-and-agreements/modern-awards
- Fair Work Ombudsman Pay and Conditions Tool (PACT): https://calculate.fairwork.gov.au
- Fair Work Ombudsman: https://www.fairwork.gov.au
- FWO Award classification guidance: https://www.fairwork.gov.au/pay-and-wages/minimum-wages
- National Training Wage Schedule (Miscellaneous Award 2020, Schedule E)
- Supported Wage System: https://www.jobaccess.gov.au/supported-wage-system
- Fair Work Commission enterprise agreement search: https://www.fwc.gov.au/awards-and-agreements/agreement-search
