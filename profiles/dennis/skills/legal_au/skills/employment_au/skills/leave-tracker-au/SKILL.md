---
name: leave-tracker-au
description: >
  Australian NES leave entitlements tracker — covers all 11 National Employment
  Standards: annual leave, personal/carer's leave, compassionate leave, parental
  leave, family and domestic violence leave (10 days paid — 2023), long service
  leave (state-based), community service leave, public holidays, right to
  disconnect (2024). Calculates accruals, flags excessive balances, handles
  leave requests. Use when someone asks about leave entitlements, leave balances,
  or "am I entitled to X leave".
argument-hint: "[state, employee type (full-time/part-time/casual), length of service, leave type you're asking about]"
---

# Leave Entitlements — NES Tracker

## Purpose

The 11 National Employment Standards (NES) in the Fair Work Act set minimum
leave entitlements for all employees in the federal system. Modern Awards and
enterprise agreements can provide MORE but never LESS.

This skill covers all NES leave types, calculates entitlements, and flags
compliance issues.

## Load the Reference

`/Users/max/Code/vibelaw/au/reference/EMPLOYMENT_WORKPLACE.md`

## ⚠️ Mandatory Disclaimer

> This is not legal advice. Leave entitlements fact-specific. Modern Awards
> and enterprise agreements may provide additional entitlements. Brief an
> employment solicitor for disputes about leave accrual, payment, or refusal.

## The 11 NES Leave Entitlements

### 1. Annual Leave (ss87-90)

| Entitlement | Detail |
|---|---|
| Full-time/part-time | 4 weeks per year (accrues progressively) |
| Shiftworkers (certain awards) | 5 weeks per year |
| Accrual | Accumulates from day one. Accrues on all paid leave, workers comp, and community service leave (not unpaid leave) |
| Cashing out | Limited — Modern Awards/EA must permit. Must leave balance of at least 4 weeks. Each cash-out requires separate written agreement |
| Excessive leave direction | Employer can direct employee to take leave if balance exceeds 8 weeks (or 10 for shiftworkers) — must be reasonable |
| Payment on termination | Accrued untaken annual leave paid out. Leave loading paid if applicable under Award/EA/contract |
| Taking leave | Employer must not unreasonably refuse. Operational requirements can ground reasonable refusal |

### 2. Personal/Carer's Leave (ss96-100)

| Entitlement | Detail |
|---|---|
| Full-time | 10 days per year (accrues progressively) |
| Part-time | Pro-rata (e.g., 3 days/week = 6 days/year) |
| Accrual | Accumulates year to year. No cap under NES (Awards/EA may cap) |
| Notice | As soon as practicable (may be after start time) |
| Evidence | Employer can request evidence (medical certificate, statutory declaration). Can't require evidence for every single day |
| Unpaid carer's leave | 2 days per occasion on top of paid leave |
| Casual employees | Not entitled to paid personal leave. 2 days unpaid carer's leave per occasion |

### 3. Compassionate Leave (ss104-105)

| Entitlement | Detail |
|---|---|
| Amount | 2 days per occasion |
| Eligibility | Member of immediate family or household dies, contracts life-threatening illness/injury, stillbirth, miscarriage |
| Immediate family | Spouse, de facto, child, parent, grandparent, grandchild, sibling. Includes step-relations |
| Payment | Paid at base rate. Casuals — unpaid |

### 4. Parental Leave (ss70-85)

| Entitlement | Detail |
|---|---|
| Unpaid leave | 12 months (can request extension of 12 more — max 2 years total) |
| Qualifying period | 12 months continuous service |
| Flexible unpaid leave | Can take up to 100 days flexibly in the 24 months after birth (with employer agreement) |
| Government PPL | 100 days (20 weeks) at minimum wage via Centrelink. Separate from employer leave |
| Partner leave | 2 weeks Dad and Partner Pay (or 100 days shared) |
| Returning to work | Right to return to pre-parental leave position. If position no longer exists, nearest available position |
| Redundancy during parental leave | Special protections — consultation, redeployment priority |

### 5. Family and Domestic Violence Leave (s106A-106B)

| Entitlement | Detail |
|---|---|
| Amount | 10 days per year (NEW — available in full from start, not accrued) |
| Payment | Paid at full base rate |
| Eligible employees | All employees including part-time and casuals |
| Purpose | Dealing with impact of FDV (medical, legal, safety, relocation, counselling) |
| Notice | As soon as practicable (flexible — safety considerations) |
| Evidence | Employer can request evidence (statutory declaration, police report, DV service letter, court order). Must be reasonable |
| Confidentiality | Employer must keep information confidential. Breach can be adverse action |

### 6. Long Service Leave (State-Based)

| State | Qualifying Period | Pro-Rata After | Entitlement |
|---|---|---|---|
| NSW | 10 years | 5 years (if terminated by employer, ill health, or death) | 8.667 weeks |
| VIC | 7 years | 7 years | 6.067 weeks (after 7 years, accrues progressively) |
| QLD | 10 years | 7 years (if terminated, ill health, or death) | 8.667 weeks |
| WA | 10 years | 7 years (if terminated other than serious misconduct) | 8.667 weeks |
| SA | 10 years | 7 years (if terminated by employer) | 13 weeks |
| TAS | 10 years | 7 years (if terminated by employer, ill health) | 8.667 weeks |
| ACT | 7 years | 7 years | 6.067 weeks |
| NT | 10 years | 7 years (if terminated, ill health, or death) | 8.667 weeks |

**Critical:** Always check the employee's state. Long service leave is state
legislation, not Fair Work Act. Continuous service with the same employer
is required. Service with related entities may count depending on state.

### 7. Community Service Leave (ss108-112)

| Type | Entitlement |
|---|---|
| Jury duty | Employer must pay make-up pay (difference between jury payment and base rate) for first 10 days |
| Voluntary emergency management | Unpaid leave for reasonable period. Employer must not refuse unreasonably |
| Notice | Reasonable notice required. Evidence may be requested |

### 8. Public Holidays (ss114-116)

- Paid day off (base rate) if the day is an ordinary working day
- Employer can make a **reasonable request** to work. Employee can **reasonably refuse**
- Reasonableness factors: nature of workplace, employee's personal circumstances,
  whether employee could reasonably expect to work, whether employee entitled
  to penalty rates/extra pay for working
- Substitution: Award/EA may allow substituting another day for a public holiday

### 9. Right to Disconnect (ss333M-333S) — NEW 2024

- Employees have the right to refuse to monitor, read, or respond to contact
  from employer or third parties outside working hours, unless unreasonable
- Factors for reasonableness: reason for contact, how it's made, level of
  disruption, compensation, employee's role and personal circumstances
- Applies to employers with 15+ employees from August 2024 (smaller from Aug 2025)
- FWC can make orders to stop employer requiring contact, or stop employee
  unreasonably refusing

## Practical Calculator

```
Given: State, employment type (full-time/part-time/casual), service length (years, months)

Annual leave accrued: [4 weeks × service years] = [X] days
Personal leave accrued: [10 days × service years] = [Y] days
FDV leave available: 10 days/year (full amount, not accrued)
LSL: [state] — [entitled/not yet] — [pro-rata available?]
```

## Output Format

```markdown
## Leave Entitlement Summary

**Employee:** [type — full-time/part-time/casual], [state], [service length]
**Modern Award/EA:** [if applicable — may provide additional]

### Current Entitlements

| Leave Type | Entitlement | Accrued | Taken | Balance |
|---|---|---|---|---|
| Annual leave | 4 weeks/yr | [X] | [Y] | [Z] |
| Personal/carer's | 10 days/yr | [X] | [Y] | [Z] |
| FDV leave | 10 days/yr | [X] | [Y] | [Z] |
| Long service leave | [State rule] | [entitled/pro-rata/not yet] | — | — |

### Leave Request Checklist
- [ ] Employee eligible?
- [ ] Sufficient balance?
- [ ] Notice given? (personal leave — as soon as practicable; annual leave — reasonable notice)
- [ ] Evidence requested? (personal leave — medical certificate if >1 day; FDV — statutory declaration)
- [ ] Employer response required within reasonable time

### State-Specific Notes
- Long service leave: [state entitlement detail]
- State WHS leave: [if applicable]
```

## Reference

- `/Users/max/Code/vibelaw/au/reference/EMPLOYMENT_WORKPLACE.md`
- Fair Work Act 2009 (Cth) Part 2-2 — NES
- State Long Service Leave Acts (linked via AustLII)
- Paid Parental Leave Act 2010 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/ppla2010355/
