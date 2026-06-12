---
name: privilege-scan-au
description: >
  Agent-side privilege scan for Australian litigation — identifies documents
  protected by legal professional privilege (ss118-119 Evidence Act), common
  interest privilege, without prejudice privilege, and public interest immunity.
  Classifies documents for discovery/disclosure. Operational scanner. Use before
  discovery, or when user says "privilege check", "is this privileged",
  "discovery scan", "LPP review".
argument-hint: "[describe the document or communication — who created it, who received it, why, and in what context]"
---

# Privilege Scan — Document Classification (Agent-Side)

## ⚠️ Disclaimer (Must Include in Every Output)

> **This is not legal advice.** I am an AI assistant, not a solicitor or
> barrister. This scan classifies documents for potential privilege under the
> Evidence Act 1995 (Cth) but is not a substitute for professional review.
> Privilege claims in discovery are scrutinised by courts. Incorrect privilege
> claims can result in waiver, adverse costs orders, and professional conduct
> consequences. Brief a litigation solicitor before serving a list of documents
> or making privilege claims.

## What This Does

Scans documents and communications for privilege. Classifies into: LPP (legal
advice or litigation), common interest privilege, without prejudice privilege,
public interest immunity, or not privileged. Identifies waiver risks.

## Scan Protocol

### Step 1: Legal Professional Privilege — Legal Advice (s118 Evidence Act)

- [ ] **Is this a communication between client and lawyer?**
  - Internal company communications relaying legal advice? → Privilege may attach
    if the dominant purpose was giving/receiving legal advice
  - Communication between non-lawyers within a company? → Not privileged unless
    they are relaying legal advice

- [ ] **Was the dominant purpose giving or receiving legal advice?**
  - "Dominant" = the ruling, prevailing, or most influential purpose (Esso v
    Commissioner of Taxation [1999] HCA 67)
  - Mixed purpose documents (business AND legal advice) — identify the dominant one
  - Board papers containing legal advice — if dominant purpose is board decision-making
    (not legal advice), the legal advice portion may be severable

- [ ] **Is the lawyer acting as a lawyer?**
  - In-house counsel? → Same test applies (Commissioner of Taxation v
    PricewaterhouseCoopers [2022] FCA 152). But check: was counsel acting
    as a lawyer or as a commercial adviser?
  - Lawyer wearing multiple hats (company secretary + lawyer)? → Identify
    the dominant capacity for each communication

- [ ] **Is the communication confidential?**
  - Circulated beyond the client's legal team? → May have lost confidentiality
  - Shared with third parties (auditors, consultants, regulators)? → Check waiver

**Verdict:**
- ☑️ Privileged — s118 legal advice privilege. Do not disclose
- 🟡 Possibly privileged — s118 may apply, needs solicitor review
- ✖️ Not privileged — disclose if relevant to a fact in issue

### Step 2: Legal Professional Privilege — Litigation (s119 Evidence Act)

- [ ] **Was there existing or anticipated litigation at the time?**
  - "Anticipated" = real prospect, not a mere possibility
  - General regulatory risk ≠ anticipated litigation

- [ ] **Is this a communication between client/lawyer and a third party?**
  - Expert report commissioned for litigation? → s119 litigation privilege if
    dominant purpose was existing or anticipated litigation. Note: expert's
    overriding duty to the court (UCPR/FCR expert code) means privilege may
    be limited
  - Witness statements taken by solicitor? → Litigation privilege
  - Investigator's report? → Only if solicitor-engaged and dominant purpose
    is anticipated litigation, not HR/compliance investigation
  - Communications with potential witnesses? → Litigation privilege if in
    anticipation of litigation

- [ ] **Was the dominant purpose existing or anticipated litigation?**
  - Incident reports prepared for insurer? → Anticipation of litigation probable
  - Routine safety audits? → Not anticipation of specific litigation

**Verdict:**
- ☑️ Privileged — s119 litigation privilege. Do not disclose
- 🟡 Possibly privileged — needs review
- ✖️ Not privileged — disclose

### Step 3: Common Interest Privilege

- [ ] **Is there a common interest between multiple parties?**
  - Co-plaintiffs sharing legal advice → privileged between them
  - Co-defendants sharing legal strategy → privileged between them
  - Insurer and insured → common interest privilege generally applies
  - Assignor and assignee → may apply depending on commonality of interest

- [ ] **Has the communication been shared beyond the common interest group?**
  → If yes, privilege may be waived

### Step 4: Without Prejudice Privilege

- [ ] **Is this a communication in genuine settlement negotiations?**
  - Letters marked "without prejudice" → privileged on substantive issues
  - Settlement meetings and discussions → same
  - Mediation → additional statutory privilege (mediation legislation)

- [ ] **Are there any exceptions that would lift privilege?**
  - To prove settlement was reached and terms → privilege doesn't apply
  - To rebut allegations of undue influence or fraud → privilege doesn't apply
  - Calderbank offer relied on for costs → privilege waived
  - Unambiguous impropriety (rare) → privilege may not apply

### Step 5: Public Interest Immunity

- [ ] **Is this a government document where disclosure would harm the public interest?**
  - Cabinet documents → likely immune
  - National security, defence, international relations → may be immune
  - Police informer identity → protected
  - Internal government deliberations → may be immune (balance of public interest)

### Step 6: Waiver Check

- [ ] **Has the privileged document been disclosed to a third party?**
  - Inadvertent disclosure? → *Expense Reduction Analysts v Armstrong* [2013]
    HCA 46: was it obvious to the receiving party that a mistake was made?
    If yes, privilege may not be waived. If no, waiver likely
  - Selective disclosure? → Partial disclosure may waive privilege over the
    whole subject matter, not just the disclosed document
  - Putting privileged communications in issue? → If a party relies on legal
    advice as part of their case, privilege is waived

- [ ] **Has the document been circulated widely within an organisation?**
  - Board papers with legal advice seen by all directors? → Probably OK —
    directors are the client
  - Circulated to operational staff beyond need-to-know? → May waive privilege
  - Forwarded to external parties (auditors, consultants)? → Check if
    confidentiality maintained

### Step 7: Investigation Reports — The Tricky Category

- [ ] **Who commissioned the report?**
  - External solicitor engaged for dominant purpose of legal advice → privileged
  - HR or compliance department for internal purposes → not privileged
  - External consultant (not a lawyer) for compliance → not privileged

- [ ] **What was the stated purpose?**
  - "To obtain legal advice on exposure" → stronger privilege claim
  - "To investigate a workplace complaint" → weaker privilege claim (FWC and
    courts may order production)

**Red flag:** Internal investigation reports are almost always discoverable in
unfair dismissal and general protections proceedings. Do not assume they're
privileged just because a lawyer was involved.

### Step 8: Categories Not Privileged

- [ ] Documents that exist independently of the legal context (contracts, invoices,
  policies, correspondence with third parties)
- [ ] Communications where the lawyer is merely a conduit (passing on a message
  without providing legal advice)
- [ ] Communications with in-house counsel in a purely commercial/advisory role
  (not giving legal advice)
- [ ] Attachment documents that are not themselves privileged (e.g., a contract
  attached to a privileged email — the attachment is not privileged, but the
  email may be)

## Output Format

```markdown
## Privilege Scan

**Document:** [description — type, date, author, recipient(s)]
**Context:** [litigation existing/anticipated/general advice/other]

### Classification
**Privilege type:** [s118 legal advice / s119 litigation / common interest /
without prejudice / public interest immunity / NOT PRIVILEGED]
**Confidence:** [High / Medium / Low — with reasoning]

### Dominant Purpose Assessment
[Analysis — what was the ruling purpose of this communication?]

### Confidentiality
[Who has seen it? Has it been shared beyond solicitor-client? Any waiver risk?]

### Waiver Risk
🟢 Low / 🟡 Medium / 🔴 High
- [Risk factor — e.g., shared with auditor without confidentiality agreement]
- [Risk factor]

### Recommendation
- ☑️ Privilege claim — do not disclose
- 🟡 Marginal — brief solicitor before claiming privilege
- ✖️ Not privileged — include in discovery

---

**This is not legal advice.** Privilege is fact-specific and courts scrutinise
claims. Incorrect privilege claims have serious consequences. Brief a
litigation solicitor.
```

## Reference

- Evidence Act 1995 (Cth) — ss118-119
- *Esso Australia Resources v Commissioner of Taxation* [1999] HCA 67: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/1999/67.html
- *Expense Reduction Analysts v Armstrong* [2013] HCA 46: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2013/46.html
- *Commissioner of Taxation v PricewaterhouseCoopers* [2022] FCA 152
- `/Users/max/Code/vibelaw/au/reference/LITIGATION_DISPUTES.md`
