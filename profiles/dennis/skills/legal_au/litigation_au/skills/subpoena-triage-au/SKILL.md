---
name: subpoena-triage-au
description: >
  Australian subpoena response triage — receipt, validity check, legitimate
  forensic purpose, oppression assessment, privilege review, third-party rights,
  cost recovery. Use when you receive a subpoena or notice to produce, or when
  user says "subpoena received", "notice to produce", "subpoena response",
  "got a subpoena".
argument-hint: "[describe the subpoena — issuing court, return date, documents sought, any privilege or confidentiality concerns]"
---

# Subpoena Triage — Response and Compliance (Australia)

## Purpose

Receiving a subpoena triggers obligations: preserve documents, review for
privilege, produce on time, and manage third-party rights. Getting it wrong
can result in contempt, adverse costs, and waiver of privilege. This skill
provides a systematic response framework.

## Load the Reference

`/Users/max/Code/vibelaw/au/reference/LITIGATION_DISPUTES.md`

## ⚠️ Disclaimer

> This is not legal advice. Subpoenas are court orders. Non-compliance is
> contempt. Privilege claims are scrutinised. Brief a litigation solicitor
> when responding to a subpoena.

## The Triage Framework

### Step 1: Receipt — Immediate Check

- [ ] **Return date:** [date] — when must documents be produced (or
  objection filed)?
- [ ] **Issuing court/tribunal:** FCA, Supreme, District, Magistrates,
  VCAT, NCAT? Different rules apply
- [ ] **Addressed to correct entity?** (Correct legal name, correct ACN/ABN)
- [ ] **Validly served?** Check service rules for the relevant jurisdiction.
  Subpoena must be served personally on a company (at registered office) or
  individual
- [ ] **Conduct money provided?** Subpoena must be accompanied by conduct
  money (nominal amount — $30-50 typically) for witness attendance. For
  production only — not always required but check court rules
- [ ] **Is there time to comply?** Subpoena must allow reasonable time.
  Last-minute subpoena (<7 days) may be challenged

### Step 2: Legitimate Forensic Purpose

The subpoena must have a **legitimate forensic purpose** — it must seek
documents that have apparent relevance to the proceedings. It cannot be
a "fishing expedition."

- [ ] Is it reasonably likely that the documents sought will add, in some
  way or other, to the relevant evidence in the case?
- [ ] Is the subpoena expressed in clear terms? (Categories should be
  specific, not "all documents relating to..." without limitation)
- [ ] Is the subpoena too broad? (Seeking documents that could not
  possibly be relevant to any fact in issue)

**If NO legitimate forensic purpose:** apply to set aside the subpoena
before the return date.

### Step 3: Oppression Assessment

A subpoena may be oppressive if:
- [ ] Excessive volume (thousands of documents requiring significant resources)
- [ ] Excessive burden (requiring disproportionate time/cost to locate)
- [ ] Confidentiality concerns (trade secrets, commercially sensitive,
  personal information of non-parties)
- [ ] Unreasonable time for compliance
- [ ] Documents held offshore (different jurisdiction — may require foreign
  discovery process instead)

**If oppressive:**
- Negotiate with issuing party to narrow scope
- If negotiation fails: apply to set aside or seek costs for compliance
- Court may limit scope, order issuing party to pay costs of compliance, or
  set aside

### Step 4: Privilege Review

Before production, review ALL documents within scope for:

- [ ] **Legal professional privilege** — s118 (legal advice) or s119
  (litigation). Claim privilege document by document. Prepare privilege
  list if required
- [ ] **Common interest privilege** — shared with co-plaintiff/co-defendant
- [ ] **Without prejudice privilege** — settlement communications
- [ ] **Public interest immunity** — government documents, national security,
  cabinet documents
- [ ] **Self-incrimination** — privilege against self-incrimination (may be
  abrogated by specific legislation — check. s128 Evidence Act provides
  certificate that evidence cannot be used against the person in other
  proceedings)
- [ ] **Confidentiality obligations** — contractual confidentiality
  obligations to third parties. This is NOT a ground to refuse production
  (if subpoena valid and documents relevant, confidentiality does not
  override). BUT giving notice to the third party may be required

### Step 5: Third-Party Rights

If the subpoenaed documents belong to or contain confidential information
of a non-party:

- [ ] **Give notice to the third party** before producing. They may wish to
  object or seek to set aside
- [ ] Allow reasonable time for the third party to take action
- [ ] Court may order: restricted access (confidentiality undertakings,
  suppression orders), redaction of third-party information
- [ ] Privacy Act: disclosure required by subpoena is an exception to APP 6
  (use or disclosure). No privacy breach in complying with a valid subpoena

### Step 6: Cost Recovery

- [ ] **Conduct money:** nominal amount served with subpoena (witness attendance)
- [ ] **Reasonable loss or expense:** for production of documents, the
  subpoenaed party can recover reasonable costs of compliance (searching,
  copying, legal review)
- [ ] **Substantial compliance costs:** if compliance will be expensive,
  negotiate with issuing party BEFORE incurring costs. Seek undertaking to
  pay. If they refuse, apply to court for costs order
- [ ] **Solicitor costs:** legal costs of privilege review generally NOT
  recoverable from issuing party (this is your cost of doing business —
  exceptional cases only)

### Step 7: Compliance

- [ ] **Format:** Produce documents in the format specified (electronic —
  generally PDF or native. Paper is increasingly rare but still used)
- [ ] **Place:** Produce to court registry (not to the issuing party directly).
  Issuing party inspects at registry and can copy
- [ ] **Time:** Produce by the return date. Late production without explanation
  is contempt
- [ ] **Continuing obligation:** If further responsive documents are found
  after the return date, produce supplementary

### Step 8: Objection and Setting Aside

If challenging the subpoena:

- [ ] **Before return date:** Notify issuing party of objection (in writing,
  stating grounds)
- [ ] **File application** to set aside subpoena (or for orders limiting scope,
  costs, or access)
- [ ] **Grounds:** no legitimate forensic purpose, oppression, privilege,
  abuse of process, fishing expedition, insufficient time
- [ ] **Return date:** Attend court (or have solicitor attend) to argue the
  objection

### Step 9: After Production

- [ ] **Inspect what was produced** (if you produced — review your own
  production to ensure nothing privileged was inadvertently included)
- [ ] **Confidentiality undertakings:** If sensitive material was produced,
  seek confidentiality undertakings from parties accessing it
- [ ] **Harman undertaking:** Documents produced under subpoena can only be
  used for the purpose of the proceedings — not for other purposes (collateral
  use is contempt)
- [ ] **Return of documents:** After proceedings conclude, subpoenaed documents
  are returned or destroyed per court orders

## Output Format

```markdown
## Subpoena Triage

**Issuing Court:** [court]
**Return Date:** [date] — [X] days remaining
**Documents Sought:** [summary of categories]

### Validity Check
- [ ] Properly addressed? [Yes/No]
- [ ] Validly served? [Yes/No — check rules]
- [ ] Conduct money? [Yes/No]
- [ ] Reasonable time? [Yes/No — X days]
- [ ] Legitimate forensic purpose? [Yes/No/Unclear]

### Scope Assessment
**Volume:** [estimated number of documents]
**Burden:** [estimated time/cost to locate and review]
**Oppressive?** [Yes/No — reasoning]

### Privilege
- [ ] LPP likely in scope? [Yes/No]
- [ ] Without prejudice material? [Yes/No]
- [ ] Third-party confidential information? [Yes/No — notice required]

### Third-Party Rights
- [ ] Non-party affected? [Yes/No — who, what notice given]
- [ ] Privacy concerns? [APP 6 exception applies — valid subpoena]

### Recommended Action
1. [Accept and comply — produce by return date]
2. [Negotiate scope with issuing party]
3. [Object — apply to set aside on grounds of [grounds]]
4. [Seek costs undertaking before compliance]

### Compliance Timeline
- [date]: [action]
- [date]: [action]
- [return date]: Produce or objection hearing

---

**This is not legal advice.** Subpoena non-compliance is contempt of court.
Brief a litigation solicitor.
```

## Reference

- `/Users/max/Code/vibelaw/au/reference/LITIGATION_DISPUTES.md`
- Evidence Act 1995 (Cth) — s128 (self-incrimination certificate)
- Federal Court Rules 2011 — Part 24 (subpoenas)
- UCPR 2005 (NSW) — Part 33 (subpoenas)
