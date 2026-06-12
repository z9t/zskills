---
name: ip-contract-scan-au
description: >
  Agent-side IP contract scan — identify IP ownership gaps, assignment
  adequacy, moral rights consent, background IP licensing, and open source
  risk in Australian commercial contracts. Operational scanner. Use when
  reviewing contracts for IP risk, or when user says "IP contract check",
  "who owns the IP in this deal", "IP ownership scan".
argument-hint: "[describe the contract — who is creating IP, what type of IP, who is engaging whom]"
---

# IP Contract Scan — Ownership & Risk (Agent-Side)

## ⚠️ Disclaimer (Must Include in Every Output)

> **This is not legal advice.** I am an AI assistant, not a solicitor or
> barrister. This scan identifies potential IP ownership and licensing risks
> in commercial contracts under Australian law but is not a substitute for
> professional advice. IP ownership errors can result in the client not
> owning the IP they paid for. Brief an IP solicitor before signing.

## What This Does

Scans contracts for IP ownership gaps, assignment validity, moral rights
issues, background IP risks, and open source contamination. The key AU risk:
**Australia has no work-for-hire doctrine.** If a contractor creates IP and the
contract doesn't assign it in writing, the contractor owns it — even if you
paid for the work.

## Scan Protocol

### Step 1: Identify All IP Being Created

- [ ] **What IP will be created under this contract?**
  - Software / code
  - Written content (reports, manuals, specifications)
  - Designs (graphic, product, architectural)
  - Databases
  - Inventions / patents
  - Trade marks / branding
  - Audio / video / photography
  - Data / datasets

- [ ] **Who is creating it?** Employee? Contractor? Joint development?
  - **Employee** → employer generally owns IP created in the course of
    employment (Copyright Act s35(6)). But: inventions may not be covered
    unless they relate to the employee's duties
  - **Contractor** → **contractor owns IP unless assigned in writing.**
    This is the #1 AU IP trap
  - **Joint development** → joint ownership unless otherwise agreed.
    Joint owners each have rights to exploit, but must account to each
    other for profits. Can't grant exclusive licences without consent

### Step 2: IP Assignment Check

- [ ] **Is there an IP assignment clause?**
  - Must be in writing (Copyright Act s196(3) — assignment of future
    copyright must be in writing signed by assignor)
  - Must be signed by the assignor (not just the assignee)
  - Is it a present assignment of future IP? (Effective when the IP
    comes into existence, not requiring a further act)
  - Is "value" provided? (Not strictly required but supports validity)
  - Does it cover ALL IP types? Copyright + patents + designs + trade
    marks + circuit layouts + confidential information?

- [ ] **Assignment clause red flags:**
  - "Contractor agrees to assign" (promise to assign, not assignment itself —
    needs a further document)
  - "Parties will negotiate IP ownership in good faith" (not an assignment at all)
  - No mention of future IP (only covers IP existing at contract date)
  - Assignment only of "deliverables" (what about drafts, working files, ideas?)
  - No signature line for contractor on the assignment clause

🔴 If contractor IP is not properly assigned → contractor owns it. Fix before signing.

### Step 3: Moral Rights Check

- [ ] **Does the contract address moral rights?**
  - Moral rights (Copyright Act Part IX): right of attribution, right against
    false attribution, right of integrity (no derogatory treatment)
  - Moral rights are **non-assignable** — cannot be transferred. Can only be
    consented to for specific acts
  - Consent must be in writing
  - Consent must specify the acts or classes of acts consented to
  - Consent can be conditional

- [ ] **If the client will need to modify, adapt, or not attribute:**
  - Do they have written moral rights consent?
  - Is the consent specific enough? ("Consent to all acts" may not be sufficient)
  - Does the consent cover subcontractors and licensees?
  - Does the consent extend to future modifications?

🔴 If moral rights consent is missing or inadequate, the contractor (or their
employees) can assert moral rights against modifications, even if you own the
copyright. This is especially important for software, designs, and content
that will be modified.

### Step 4: Background IP

- [ ] **What pre-existing IP does each party bring to the project?**
  - Contractor's tools, templates, libraries, methodologies
  - Client's brand, content, data, systems

- [ ] **Is background IP properly licensed?**
  - Licence for the purpose of the project?
  - Exclusive or non-exclusive?
  - Does the licence survive termination? (If the product incorporates
    contractor's background IP, you need an ongoing licence)
  - Can the contractor use their background IP for other clients? (Usually yes,
    but check for exclusivity that would cripple their business)

- [ ] **Background IP trap:** The contractor builds a system using their
  proprietary framework. The contract assigns IP in the deliverables.
  But the framework (background IP) is not included. Client can't run
  the deliverables without the framework. Contract needs a licence for
  the framework.

### Step 5: Data Rights

- [ ] **What data is being created, collected, or processed?**
  - User data, customer lists, analytics, training data
  - Copyright in data compilations (databases — skill and labour in compilation)

- [ ] **Who owns the data?**
  - Data ownership ≠ IP ownership — needs separate treatment
  - If the contractor generates data, does the client own it?
  - Can the contractor use aggregated/anonymised data for other clients?

### Step 6: Open Source Risk

- [ ] **Does the project use open source software?**
  - GPL (copyleft): if incorporated, the whole project may need to be
    open-sourced under GPL. Major risk for proprietary software
  - MIT/BSD/Apache: permissive licences, low risk. Attribution required
  - AGPL: like GPL but triggers on network use (SaaS). Critical risk
  - Check: does the contractor's development environment include open
    source libraries? Are they permissive or copyleft?

🔴 If GPL/AGPL code is incorporated into proprietary software → may force
open-sourcing of the entire project. This is the #1 open source risk.

### Step 7: Improvement IP

- [ ] **Who owns improvements and modifications?**
  - If the client modifies the deliverables, who owns the modifications?
  - If the contractor learns from the project and improves their methods,
    can the client claim ownership of those improvements?
  - Grant-back licences: client owns improvements but grants contractor a
    licence to use them

### Step 8: IP Warranties and Indemnities

- [ ] **Does the contractor warrant IP originality and non-infringement?**
  - "All IP is original and does not infringe third-party rights" (standard)
  - "Contractor has obtained all necessary moral rights consents from
    individual creators"
  - "Contractor has disclosed all open source components and their licences"

- [ ] **Is there an IP infringement indemnity?**
  - If the deliverables infringe a third party's IP, who bears the cost?
  - Contractor indemnifies client? (Standard for bespoke development)
  - Client indemnifies contractor? (If client provides infringing materials)

### Step 9: Survival

- [ ] **Do IP clauses survive termination?**
  - Assignment survives termination (obviously — or the client loses the IP)
  - Moral rights consents survive
  - Background IP licence survives if needed for ongoing use
  - IP warranties and indemnities may need a time limit (but third-party
    infringement claims can arise years later)

## Output Format

```markdown
## IP Contract Scan

**Contract:** [name/description]
**Provider:** [contractor — name]
**Client:** [name]

### IP Ownership

| IP Type | Creator | Owned By | Assignment? | Risk |
|---|---|---|---|---|
| Software | Contractor | [Contractor/Client] | [clause X] | 🟢/🟡/🔴 |
| Content | Contractor staff | [Need consent] | [clause Y] | 🟡 |

### Critical Findings

🔴 **No present assignment of future copyright.** Clause [X] is a promise to
assign, not an assignment. Contractor will own IP unless a further assignment
document is executed. Fix: replace with "Contractor hereby assigns to Client
all present and future copyright..."

🟠 **Moral rights consent too broad.** Clause [Y] consents to "all acts."
May not be specific enough under Copyright Act s195AW. Fix: specify the
acts or classes of acts (modification, adaptation, not attributing, etc.)

🟡 **Background IP licence does not survive termination.** Clause [Z]. If
the deliverables incorporate contractor's proprietary framework, client
needs ongoing licence. Fix: add survival clause.

### Open Source

| Component | Licence | Risk |
|---|---|---|
| [Library X] | MIT | 🟢 Permissive |
| [Framework Y] | GPL-3.0 | 🔴 Copyleft — may force open-sourcing |

### Recommendations
1. 🔴 [Critical fix — brief solicitor before signing]
2. 🟠 [Important fix]
3. 🟡 [Improvement — not a dealbreaker]

---

**This is not legal advice.** IP ownership errors are expensive to fix later.
Brief an IP solicitor before signing.
```

## Reference

- Copyright Act 1968 (Cth) — s35(6) (employee works), s196 (assignment), Part IX (moral rights)
- `/Users/max/Code/vibelaw/au/reference/INTELLECTUAL_PROPERTY.md`
