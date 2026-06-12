---
name: worker-classification-au
description: >
  Australian worker classification — employee vs independent contractor under
  the post-2022 HCA framework (Personnel Contracting, Jamsek). Determines
  entitlements to NES, Modern Award coverage, superannuation, payroll tax,
  workers compensation, and unfair dismissal protections. Use when someone
  asks "employee or contractor", "worker classification", "am I an employee",
  "sham contracting", "contractor vs employee".
argument-hint: "[describe the working arrangement — what does the contract say, what actually happens day to day]"
---

# Worker Classification — Employee vs Contractor (Australia)

## Purpose

Since 2022, the High Court has fundamentally changed how Australia classifies
workers. The old "multifactorial" or "totality" test is dead. Now: **look at
the contract first.** This skill walks through the post-Personnel Contracting
framework to determine whether someone is an employee (entitled to NES, Award
coverage, super, unfair dismissal) or a genuine independent contractor.

**Why it matters:**
- **Employees** get: NES (4 weeks annual leave, 10 days personal leave, etc.),
  Modern Award coverage, 11.5% super guarantee, workers compensation, unfair
  dismissal protection, PAYG withholding, payroll tax (employer pays)
- **Contractors** get: none of the above. They invoice, pay their own tax and
  super, and have no employment protections
- **Getting it wrong** = underpayment claims (backpay + penalties), sham
  contracting penalties (s357 Fair Work Act — up to $93,900 per contravention
  for companies), super guarantee charges, payroll tax audits, workers comp
  premium adjustments

## Load the Reference

Before analysing:
1. Read: `/Users/max/Code/vibelaw/au/reference/EMPLOYMENT_WORKPLACE.md`
2. Key legislation: Fair Work Act 2009 (Cth) ss13-15, 357-359
3. Key cases on AustLII:
   - *CFMMEU v Personnel Contracting Pty Ltd* [2022] HCA 1
   - *ZG Operations Australia Pty Ltd v Jamsek* [2022] HCA 2
   - *WorkPac Pty Ltd v Rossato* [2021] HCA 23 (casual employment)

## ⚠️ Mandatory Disclaimer

> This is not legal advice. I am an AI, not a solicitor or barrister. The
> information below is general education about Australian worker classification
> law. Misclassification carries serious consequences — underpayment backpay,
> sham contracting penalties (up to $93,900 per contravention for companies),
> super guarantee charges, payroll tax audits, and workers compensation premium
> adjustments. Brief an Australian employment solicitor before making
> classification decisions. I cannot be held liable for any loss or damage
> arising from reliance on this information.

## The Framework

### The Post-2022 Rule (Personnel Contracting + Jamsek)

The High Court in *Personnel Contracting* [2022] HCA 1 and *Jamsek* [2022]
HCA 2 established a two-step test:

**Step 1: What does the written contract say?**

Look at the contract. Not what happened in practice. Not the "substance" or
"reality" of the relationship. The contract — if there is a comprehensive
written agreement.

**Step 2: Is there a comprehensive written contract?**

- **Yes** → The contract determines the relationship. How the parties
  actually performed is only relevant to:
  - Whether the contract was varied
  - Whether the contract is a sham (doesn't reflect the true agreement)
  - Rectification (the contract contains an error)
- **No comprehensive written contract** → Look at the totality of the
  relationship (the old test still applies where there's no written agreement)

This was a MAJOR shift. Pre-2022, courts looked at "the totality of the
relationship" including how the parties actually behaved, regardless of
what the contract said. Post-2022, the contract is primary.

### The Key Distinction

An **employee** works in the business of the employer. A **contractor**
operates their own business.

Under the post-2022 framework, look at whether the contract gives the
principal the right to control *how, when, and where* the work is performed.
If the contract gives the principal extensive control → more likely employee.
If the contract gives the worker autonomy → more likely contractor.

### Contractual Indicators

| Indicator | Employee | Contractor |
|---|---|---|
| **Right to control** | Principal controls how, when, where work is done | Worker has autonomy over method, hours, location |
| **Exclusivity** | Works exclusively or primarily for one principal | Free to work for multiple clients |
| **Delegation** | Must perform work personally | Can subcontract or delegate |
| **Equipment** | Principal provides tools, equipment, systems | Worker provides their own |
| **Payment** | Paid for time (hourly, salary) | Paid for results (fixed fee, per project) |
| **Leave entitlements** | Entitled to annual leave, sick leave, etc. | No leave — invoice for work done |
| **Superannuation** | Employer pays 11.5% SG | Worker pays their own |
| **Tax** | PAYG withholding by employer | Worker handles own tax (ABN, GST if applicable) |
| **Insurance** | Covered by employer's workers comp | Own insurance (professional indemnity, public liability) |
| **Branding** | Works under employer's brand | Operates under own business name |
| **Risk** | Employer bears commercial risk | Worker bears profit/loss risk |
| **Integration** | Integrated into employer's business | Operates independently |

### Sham Contracting (s357 Fair Work Act)

It is unlawful to:
- Misrepresent an employment relationship as a contractor arrangement
- Dismiss or threaten to dismiss an employee to re-engage them as a contractor
- Make a false statement to persuade someone to become a contractor

**Penalty:** Up to $93,900 per contravention for bodies corporate (as at 2024).
This is strict liability in some circumstances — the employer's genuine belief
is not a defence (the reverse onus applies: the employer must prove they
didn't know and weren't reckless).

**Key case:** *Fair Work Ombudsman v Quest South Perth* [2015] FCAFC 37 —
two cleaners classified as contractors for years. Court found they were
employees. $100K+ in penalties.

### Superannuation — The Extended Definition

Even if someone is a genuine contractor for Fair Work Act purposes, they may
still be an **employee for superannuation purposes** under s12(3) of the
Superannuation Guarantee (Administration) Act 1992.

The test: is the person engaged under a contract that is **wholly or principally
for their labour**? If yes → employee for super purposes → employer must pay SG.

This catches many contractors who:
- Are engaged for their personal labour/skills
- Are paid primarily for their time (not a fixed project fee)
- Don't employ others to do the work

**Key case:** *Dental Corporation Pty Ltd v Moffet* [2020] FCAFC 118 —
a dentist engaged as a contractor was an employee for super purposes because
the contract was wholly or principally for his labour.

### Payroll Tax

The state-based payroll tax definition of "wages" can include payments to
contractors in certain circumstances (the "relevant contract" provisions).

Each state has contractor provisions in its payroll tax legislation. Generally,
payments to contractors are "wages" unless one of the exemptions applies
(e.g., the contractor provides services to the public generally, engages
others to do the work, or provides substantial equipment).

This means a business can have someone classified as a contractor for Fair
Work Act purposes but still pay payroll tax on their payments.

### Workers Compensation

State-based. The definition of "worker" for workers comp purposes is generally
broader than the Fair Work Act definition. Contractors may be deemed workers
for workers comp purposes in some states.

## The Classification Workflow

```
1. IS THERE A COMPREHENSIVE WRITTEN CONTRACT?
   ├── YES → Analyse the contract (Personnel Contracting/Jamsek)
   │         └── Does the contract give the principal the right to control?
   │             ├── YES → Likely employee
   │             └── NO → Likely contractor
   │
   └── NO → Apply totality test (old multifactorial approach)
            └── Consider: control, integration, delegation, equipment,
                payment method, leave, super, tax, insurance, branding

2. CHECK — Even if a contractor for FWA purposes:
   ├── Super: "Wholly or principally for labour"? → If yes, SG payable
   ├── Payroll tax: "Relevant contract" provisions? → If yes, payroll tax
   ├── Workers comp: State definition of "worker"? → If yes, comp premiums

3. SHAM CONTRACTING CHECK:
   ├── Is this arrangement a deliberate misrepresentation? → s357
   ├── Was an employee dismissed and re-engaged as a contractor? → s358
   └── Were false statements made? → s359
```

## Practical Steps

### If You're Being Engaged as a Contractor

- Get the written contract. Read it. The HCA says it matters above all else
- Check: does the contract give the principal control over how/when/where
  you work? That's the key indicator
- If you're told you're a contractor but you work exclusively for one
  business, use their equipment, have no real autonomy, and are paid hourly
  → you may be an employee. Get advice
- Even if you ARE a genuine contractor: check your super. If you're engaged
  for your personal labour, you may be owed SG

### If You're Engaging Someone

- Start with a written contract. Personnel Contracting says the contract
  is the starting point — if you don't have one, you're back to the
  uncertain totality test
- Be honest about the relationship. If they're really an employee, don't
  dress them up as a contractor. The FWO prosecutes sham contracting
- Even if they're a genuine contractor for FWA purposes, check if super
  is payable (labour-based contractor test)
- Check state payroll tax obligations on contractor payments
- Review regularly. A contractor relationship can drift into employment
  over time if control increases

## Output Format

```markdown
## Worker Classification

**Engager:** [company/individual]
**Worker:** [name]
**Arrangement:** [description — what's in the contract, what happens in practice]

### Classification

**Primary classification:** [Employee / Contractor — with reasoning]
**Confidence:** [High / Medium / Low — with caveats]

### Key Indicators

| Indicator | Finding | Weight |
|---|---|---|
| Written contract? | [Yes/No — comprehensive/simple/none] | [High] |
| Right to control | [What the contract says about control] | [High] |
| Exclusivity | [Works for one/multiple clients] | [Medium] |
| Delegation | [Can/cannot subcontract] | [Medium] |
| Equipment | [Who provides what] | [Medium] |
| Payment method | [Hourly/salary/fixed fee] | [Medium] |

### Superannuation (Separate Test)

**SG payable?** [Yes/No] — the contract is [wholly or principally for labour / not]

### Payroll Tax

**Payroll tax on payments?** [Yes/No/Check state rules] — [reasoning]

### Workers Compensation

**Workers comp required?** [Yes/No/Check state rules] — [reasoning]

### Sham Contracting Risk

🔴 / 🟠 / 🟡 / 🟢 [Risk level with explanation]

### Recommended Action
1. [If employee-like: consider reclassification, backpay, SG contributions]
2. [If contractor: formalise the written contract, ensure genuine autonomy]
3. [Brief employment solicitor — this has tax, super, and penalty implications]
```

## Key Cases

- *CFMMEU v Personnel Contracting Pty Ltd* [2022] HCA 1 — contract is primary; totality test only where no comprehensive written contract. Young backpacker labourer held to be employee despite being called a "self-employed contractor"
  https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2022/1.html

- *ZG Operations Australia Pty Ltd v Jamsek* [2022] HCA 2 — truck drivers were contractors, not employees. They owned their trucks, bore commercial risk. Decided same day as Personnel Contracting
  https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2022/2.html

- *WorkPac Pty Ltd v Rossato* [2021] HCA 23 — casual employment: no "firm advance commitment" to ongoing work = casual. Important for distinguishing casual employees from permanent employees. Not directly a contractor case but relevant to the broader HCA shift
  https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2021/23.html

- *Fair Work Ombudsman v Quest South Perth* [2015] FCAFC 37 — sham contracting. Two cleaners held to be employees despite being engaged as contractors. Key FWO enforcement example
  https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/FCAFC/2015/37.html

- *Dental Corporation Pty Ltd v Moffet* [2020] FCAFC 118 — extended SG definition. Dentist engaged as contractor was employee for super purposes
  https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/FCAFC/2020/118.html

## Reference

- `/Users/max/Code/vibelaw/au/reference/EMPLOYMENT_WORKPLACE.md`
- Fair Work Act 2009 (Cth) — ss13-15 (employee/contractor definitions), ss357-359 (sham contracting)
- Superannuation Guarantee (Administration) Act 1992 (Cth) — s12(3) (extended employee definition)
- FWO sham contracting guidance: https://www.fairwork.gov.au
- ATO employee/contractor decision tool: https://www.ato.gov.au
