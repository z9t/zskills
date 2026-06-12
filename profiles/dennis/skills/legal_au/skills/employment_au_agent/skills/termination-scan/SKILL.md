---
name: termination-scan-au
description: >
  Agent-side pre-termination risk scan — classify the termination type, check
  qualifying periods, identify general protections exposure, calculate
  entitlements owing, and flag procedural fairness gaps. Operational scanner
  for Australian employment terminations. Use before any dismissal, or when
  user says "termination risk check", "can I fire them", "dismissal scan",
  "redundancy check".
argument-hint: "[describe the proposed termination — who, why, how long they've worked there, business size]"
---

# Termination Scan — Pre-Dismissal Risk (Agent-Side)

## ⚠️ Disclaimer (Must Include in Every Output)

> **This is not legal advice.** I am an AI assistant, not a solicitor or
> barrister. This scan identifies potential risks under Australian workplace
> law (Fair Work Act 2009) but is not a substitute for professional advice.
> Terminations carry exposure to unfair dismissal claims (up to 6 months
> compensation), general protections claims (uncapped compensation), and
> adverse action penalties (up to $93,900 per contravention for companies).
> Brief an Australian employment solicitor before dismissing any employee.

## What This Does

Scans a proposed termination for legal risk. Classifies the termination type,
checks qualifying periods, flags general protections exposure, calculates
entitlements owing, and checks procedural fairness. The human-facing
`termination-review-au` skill explains the law. This skill flags the risks.

## Scan Protocol

### Step 1: Classify the Termination

| Type | Description |
|---|---|
| **Resignation** | Employee resigns voluntarily. Check: genuine resignation or constructive dismissal? |
| **Performance dismissal** | Dismissal for poor performance. Must have valid reason + procedural fairness (warnings, opportunity to improve) |
| **Misconduct dismissal** | Dismissal for conduct. Serious misconduct = instant dismissal; ordinary misconduct = warnings required |
| **Redundancy** | Position no longer required. Must be genuine (not a dismissal in disguise). Consultation obligations |
| **Abandonment of employment** | Employee stops attending. Must attempt contact before treating as resignation |
| **End of fixed term** | Fixed-term contract expires. Check: has contract been renewed previously? Reasonable expectation of renewal? |
| **Constructive dismissal** | Employee resigns because employer's conduct forced them out. Treated as dismissal at employer's initiative |

- [ ] Is this termination at the employer's initiative? (If yes → dismissal, unfair dismissal jurisdiction possible)
- [ ] Is this a genuine resignation? (If forced/coerced → may be constructive dismissal)
- [ ] Is the fixed term genuinely for a specified period/task? (If contract repeatedly renewed → may be permanent)

### Step 2: Qualifying Period Check

| Employer Size (FTE) | Period | Employee Protected If |
|---|---|---|
| **Small business** (<15 employees) | 12 months | Employed ≥12 months |
| **Other** (≥15 employees) | 6 months | Employed ≥6 months |

- [ ] Employee employed for [X] months — [above/below] minimum employment period
- [ ] Small business? Count casuals employed on regular and systematic basis
- [ ] Check: were there any periods of unpaid leave that affect the service calculation?

**Below qualifying period:** No unfair dismissal claim (unless general protections apply
— no minimum period for adverse action claims)

**Above qualifying period:** Unfair dismissal jurisdiction available. Continue scan.

### Step 3: General Protections / Adverse Action Check (REVERSE ONUS — s361)

General protections claims have NO minimum employment period and UNLIMITED compensation.
They are the highest-risk termination type.

- [ ] Has the employee exercised a **workplace right**? (s341)
  - Making a complaint or inquiry (verbal counts)
  - Taking leave (any type)
  - Participating in proceedings (FWC, court, WHS investigation)
  - Refusing to do something they reasonably believed was unsafe
  - Being a union member/representative
  - Taking industrial action (if protected)

- [ ] Is there a **discriminatory reason**? (s351)
  - Race, colour, sex, sexual orientation, age, disability, marital status,
    family/carer's responsibilities, pregnancy, religion, political opinion,
    national extraction, social origin

- [ ] Was the employee **temporarily absent due to illness or injury**? (s352)
  - If the reason for dismissal includes temporary absence → adverse action

- [ ] **Was the timing suspicious?** Did the dismissal occur shortly after a
  complaint, leave request, or return from parental leave?

- [ ] **Did anyone say something incriminating?** "She's becoming a headache with
  all these complaints" → adverse action smoking gun

**The reverse onus (s361):** The employer must prove the dismissal was NOT for a
prohibited reason. The employee only needs to show the existence of a workplace
right and the fact of dismissal — then the onus shifts to the employer. This is
extremely difficult to disprove if there's any connection in time or subject matter.

### Step 4: Unfair Dismissal — s387 Factors

If the employee is protected, the FWC will consider:

- [ ] **Was there a valid reason?** (s387(a)) — Capacity, conduct, or operational
  requirements. The FWC does not defer to the employer's view — it decides for
  itself whether the reason was "sound, defensible, or well-founded"
- [ ] **Was the employee notified of the reason?** (s387(b)) — Before or at the
  time of dismissal. Must be the actual reason, not a sanitised version
- [ ] **Was the employee given an opportunity to respond?** (s387(c)) — Must be a
  genuine opportunity, not a formality. Employee must know the case against them
- [ ] **Was there an unreasonable refusal of a support person?** (s387(d)) —
  Employer must not unreasonably refuse. Support person is for emotional support,
  not advocacy (unless Award/EA/contract allows)
- [ ] **If performance-related: was the employee warned?** (s387(e)) — Prior
  warnings that unsatisfactory performance could lead to dismissal
- [ ] **Size of employer's enterprise / HR expertise** (s387(f)-(g)) — Smaller
  employers given more latitude for procedural imperfections
- [ ] **Other matters** (s387(h)) — Catch-all. Length of service, prior record,
  disproportionate impact, harshness

### Step 5: Small Business Fair Dismissal Code (<15 employees)

If small business, the employer must comply with the Code for dismissal not to be unfair:

- [ ] **Summary dismissal (serious misconduct):** Did the employer genuinely
  believe on reasonable grounds that the conduct was serious enough for
  instant dismissal? Was it theft, fraud, violence, serious WHS breach?
  Did the employer report to police if criminal?

- [ ] **Other dismissal (performance/conduct):** Did the employer give a warning
  (verbal or written) that the employee was at risk of dismissal? Was the reason
  valid (capacity or conduct)? Did the employer give the employee an opportunity
  to respond and a reasonable chance to improve?

### Step 6: Redundancy Check

If redundancy:

- [ ] **Is it a genuine redundancy?** (s389)
  - Employer no longer requires the job to be done by anyone (due to
    operational changes)
  - Employer complied with any consultation obligation in Award/EA
  - **Was redeployment reasonable?** Could the employee have been redeployed
    within the employer's enterprise or an associated entity?

- [ ] If any of the above fails → not a genuine redundancy → unfair dismissal
  jurisdiction applies

### Step 7: Notice and Payment in Lieu (s117)

| Period of Continuous Service | Notice Period |
|---|---|
| ≤1 year | 1 week |
| 1–3 years | 2 weeks |
| 3–5 years | 3 weeks |
| >5 years | 4 weeks |
| >45 years old AND ≥2 years service | **Add 1 week** |

- [ ] Notice period: [X] weeks
- [ ] Payment in lieu of notice: employer can pay out the notice period instead
  of working it. Must be full amount including any incentive-based payments
- [ ] Can summary dismissal (no notice) for serious misconduct

### Step 8: Entitlements Owing on Termination

Calculate what must be paid:

- [ ] **Accrued untaken annual leave** — paid out. Loading if Award/EA/contract requires
- [ ] **Long service leave** — pro-rata if eligible under state legislation (check state)
- [ ] **Payment in lieu of notice** — if not worked
- [ ] **Redundancy pay** (s119 NES) — only if genuine redundancy:

| Continuous Service | Redundancy Pay |
|---|---|
| 1–2 years | 4 weeks |
| 2–3 years | 6 weeks |
| 3–4 years | 7 weeks |
| 4–5 years | 8 weeks |
| 5–6 years | 10 weeks |
| 6–7 years | 11 weeks |
| 7–8 years | 13 weeks |
| 8–9 years | 14 weeks |
| 9–10 years | 16 weeks |
| ≥10 years | 12 weeks (capped) |

- [ ] Small business (<15 employees) — exempt from redundancy pay
- [ ] **Superannuation** — SG on unused annual leave and payment in lieu? Only
  on payment in lieu of notice (not on annual leave payout — check ATO ruling)

### Step 9: Procedural Fairness Checklist

- [ ] Allegations/grounds put to employee in writing? (or clearly verbal for summary dismissal)
- [ ] Employee given reasonable opportunity to respond?
- [ ] Support person offered?
- [ ] Decision-maker unbiased (no pre-judgment)?
- [ ] Decision communicated clearly (reason + effective date)?
- [ ] Fair Work Information Statement provided on commencement? (s125 — procedural requirement)
- [ ] Separation certificate provided?
- [ ] Final pay within time limits? (generally within 7 days, or as per Award/EA)

### Step 10: Red Flags — Escalate to Solicitor

Flag immediately if:

- 🔴 Employee exercised a workplace right within the last 6 months (complaint, leave, safety refusal) → general protections risk, reverse onus
- 🔴 Employee in a protected category and performance/conduct is the stated reason → discrimination + adverse action
- 🔴 Employee on or recently returned from parental leave → adverse action
- 🔴 Whistleblower or witness in investigation → adverse action, whistleblower protections
- 🔴 Employee has a current workers compensation claim → adverse action, state WC legislation interaction
- 🔴 Union delegate or workplace representative → adverse action
- 🔴 Multiple employees being terminated → collective redundancy, consultation obligations
- 🔴 Redundancy but the position is being refilled → not genuine redundancy

## Output Format

```markdown
## Termination Risk Scan

**Employee:** [role], [service length], [state]
**Employer size:** [X FTE] — Small business (<15) / Other (≥15)
**Proposed termination:** [type — performance/misconduct/redundancy/other]

### Protection Status
**Unfair dismissal:** [Protected/Not protected] — qualifying period [met/not met]
**General protections:** [Risk assessment — High/Medium/Low]

### Key Risks

| # | Risk | Severity | Basis |
|---|---|---|---|
| 1 | General protections — adverse action | 🔴 | Employee lodged WHS complaint 3 weeks ago. Dismissal timing suspicious. Reverse onus applies (s361) |
| 2 | Procedural fairness — no show cause | 🟠 | Allegations not put in writing. Employee hasn't had opportunity to respond |

### Entitlements Owing
- Annual leave: [$X]
- Notice: [X weeks] or payment in lieu [$Y]
- Redundancy pay: [$Z — if applicable]
- Long service leave: [pro-rata $A / not applicable]
- **Total:** ~$[sum]

### Procedural Fairness Score
[X]/[Y] steps complete — gaps: [list missing steps]

### Recommendation
🔴 DO NOT proceed until [issues resolved]
🟠 Proceed with caution — [conditions]
🟢 Low risk — [conditions]

### If Proceeding
1. [First action — e.g., put allegations in writing]
2. [Second action — e.g., give 48 hours to respond]
3. [Post-termination — final pay within 7 days, separation certificate]

---

**This is not legal advice.** Terminations are high-risk employment events.
Uncapped general protections compensation can exceed $100K. Brief an
employment solicitor.
```

## Reference

- `/Users/max/Code/vibelaw/au/reference/EMPLOYMENT_WORKPLACE.md`
- Fair Work Act 2009 (Cth) — ss117 (notice), s119 (redundancy pay), ss340-361 (general protections/adverse action), s385-389 (unfair dismissal)
- Small Business Fair Dismissal Code
- *Board of Bendigo Regional Institute of TAFE v Barclay* [2012] HCA 32: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2012/32.html
