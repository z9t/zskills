---
name: legal-hold-au
description: >
  Australian litigation hold — document preservation notices for anticipated
  litigation, regulatory investigations, or notice of claim. Covers Privacy
  Act data retention conflict (must delete vs must preserve), scope, spoliation
  risk, and electronic evidence preservation. Use when you anticipate litigation
  or receive a regulatory notice, or when user says "litigation hold", "document
  hold", "preservation notice", "spoliation risk".
argument-hint: "[describe the anticipated litigation or investigation — which documents, which custodians, urgency]"
---

# Litigation Hold — Document Preservation (Australia)

## Purpose

Once litigation is anticipated or a regulatory investigation commences, the
duty to preserve documents arises. Failing to preserve (spoliation) can result
in adverse inferences, contempt, costs sanctions, and professional conduct
consequences. The unique AU complication: the Privacy Act requires deletion
of personal information when no longer needed — creating a direct conflict
with the duty to preserve for litigation.

## Load the Reference

`/Users/max/Code/vibelaw/au/reference/LITIGATION_DISPUTES.md`

## ⚠️ Disclaimer

> This is not legal advice. Litigation holds are fact-specific and must be
> tailored. Spoliation has serious consequences — adverse inferences, contempt,
> costs sanctions. Brief a litigation solicitor when issuing a hold notice.

## The Framework

### Step 1: When Does the Duty Arise?

The duty to preserve arises when litigation is **reasonably anticipated** —
not just a possibility, but a real prospect.

**Triggers:**
- Letter of demand received
- Statement of claim filed (or threatened in writing)
- Regulatory notice (ACCC s155, ASIC s19, OAIC investigation)
- Accident/incident that is likely to result in a claim
- Internal whistleblower complaint alleging serious misconduct
- Disciplinary process that may lead to FWC proceedings
- Contract dispute where formal notice of dispute has been given

**When the duty does NOT arise:**
- General commercial disputes without formal escalation
- Routine operational risk
- Speculation about potential claims

### Step 2: What Must Be Preserved?

All documents relevant to the anticipated litigation:
- Emails (sent and received, including deleted items)
- Instant messages (Teams, Slack, WhatsApp — including personal accounts if
  used for work)
- Electronic documents (Word, Excel, PDFs, databases)
- Physical documents (files, notebooks, diaries)
- Audio/video recordings
- Social media posts
- Text messages
- Machine data (logs, metadata, system records)
- Cloud storage (OneDrive, SharePoint, Google Drive, Dropbox)

### Step 3: Scope the Hold

Identify:
- [ ] **Custodians** — who has potentially relevant documents? (Key personnel,
  witnesses, decision-makers)
- [ ] **Time period** — what date range is relevant? (Start from the earliest
  relevant event to the present. Continuing obligation — ongoing)
- [ ] **Subject matter** — what types of documents are likely relevant?
- [ ] **Systems** — where are documents stored? (Email server, file server,
  cloud, personal devices, messaging platforms)

### Step 4: The Hold Notice

Issue a written notice to all custodians. Must include:
- [ ] Clear statement that litigation/investigation is anticipated
- [ ] Description of the matter (sufficient for custodians to understand scope)
- [ ] Categories of documents to preserve
- [ ] Date range
- [ ] Clear instruction: **DO NOT DELETE, DESTROY, OR MODIFY** any potentially
  relevant documents (even under routine document destruction policies)
- [ ] Instruction: preserve all formats (including deleted items, drafts,
  metadata, attachments)
- [ ] Consequences of non-compliance (disciplinary action, personal liability,
  adverse inferences against the company)
- [ ] Contact person for questions
- [ ] Acknowledgement form (custodian confirms receipt and compliance)

### Step 5: The Privacy Act Conflict

**The problem:**
- APP 11.2: An entity must take reasonable steps to destroy or de-identify
  personal information that is no longer needed for any purpose
- Litigation hold: DO NOT delete or destroy documents

**The solution:**
- Litigation/anticipated litigation IS a purpose for retaining personal
  information under the Privacy Act
- APP 11.2 does not require destruction where the entity is required by law
  to retain the information (or where retention is reasonably necessary for
  legal proceedings)
- Retaining documents under a litigation hold notice is preservation "as
  required or authorised by or under an Australian law" — exception to
  APP 11.2

**Practical steps:**
- [ ] Document the litigation hold as the reason for retention
- [ ] Limit access to the retained documents (need-to-know basis — satisfies
  APP 11 security obligation)
- [ ] After proceedings conclude: review whether continued retention is
  necessary (consider appeal period, limitation period for related claims)

### Step 6: Electronic Evidence Preservation

- [ ] **Emails:** Suspend auto-delete policies. Preserve entire mailbox or
  relevant folders. Export to PST or similar for independent preservation
- [ ] **IM/Chat:** Export from Teams, Slack, WhatsApp. Screenshots are
  supplementary, not sufficient — metadata matters
- [ ] **Databases:** Take snapshot or export relevant data
- [ ] **Cloud storage:** Preserve current state. Be aware that syncing can
  overwrite — consider read-only access during preservation
- [ ] **Social media:** Screenshots + archive tools
- [ ] **Metadata:** Preserve document properties (author, creation date,
  modification date, edit history)

### Step 7: Monitoring and Compliance

- [ ] Follow up with custodians to confirm compliance
- [ ] Regular reminders (quarterly for long-running matters)
- [ ] New custodians: issue hold notice promptly (new employees, newly
  identified relevant personnel)
- [ ] Release notice: when the matter concludes and appeal periods expire,
  issue a release notice lifting the hold

### Step 8: Spoliation Consequences

Failing to preserve documents can result in:
- Adverse inference: court may infer the destroyed documents were unfavourable
- Contempt of court
- Costs sanctions (adverse costs orders)
- Professional conduct complaints (against solicitors who failed to advise on
  preservation)
- In the worst cases: default judgment or defence struck out

## Output — Hold Notice Template

```markdown
## Litigation Hold Notice

**To:** [Custodian name/s]
**From:** [Legal counsel / authorised officer]
**Date:** [date]
**Matter:** [brief description of anticipated litigation]

### IMPORTANT — DO NOT DELETE

This notice requires you to preserve all documents that may be relevant to
[describe matter]. You must NOT delete, destroy, modify, or discard any
potentially relevant documents — even under routine document management
policies.

### What to Preserve
- [Describe categories of documents]
- Date range: [start date] to present (ongoing)

### Where Documents May Be Located
- [List systems, email, file servers, personal devices]

### What You Must Do
1. Immediately stop any routine deletion of [categories] of documents
2. Do not delete emails, files, messages related to [subject]
3. Preserve all formats: originals, drafts, attachments, metadata
4. Do not delete or modify documents even if you think they're harmful —
   that is spoliation and has serious consequences

### Acknowledgement
Please reply confirming you have read and understood this notice and
will comply. Contact [name, phone, email] with questions.

### Consequences of Non-Compliance
Failure to preserve documents can result in adverse inferences against
the company, personal liability, disciplinary action, and contempt of court.

---

This notice remains in effect until you receive a written release.
```

## Reference

- `/Users/max/Code/vibelaw/au/reference/LITIGATION_DISPUTES.md`
- Evidence Act 1995 (Cth)
- Privacy Act 1988 (Cth) — APP 11.2 (destruction of personal information)
