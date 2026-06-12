---
name: dpa-review-au
description: >
  Australian Data Processing Agreement review — APP 8 cross-border
  accountability, NDB breach notification obligations, data processing scope,
  sub-processor governance, security measures, audit rights, liability and
  indemnities under the Privacy Act 1988 (Cth). For Australian businesses
  reviewing vendor or customer DPAs. Use when someone says "review this DPA",
  "data processing agreement", "APP 8 compliance", "cross-border data terms",
  "sub-processor agreement", or "processor terms under Australian law".
argument-hint: "[paste/attach DPA or describe the data processing arrangement]"
---

# Data Processing Agreement Review (Australia)

## Purpose

Australian privacy law does not follow the GDPR controller/processor distinction
as a matter of explicit statutory drafting, but the practical reality is the same:
if you disclose personal information to a service provider (especially offshore),
APP 8 makes you accountable for what they do with it. A well-drafted DPA is the
primary mechanism for discharging that accountability obligation.

**The goal:** ensure the DPA contractually binds the data recipient to APP-equivalent
standards, gives you the breach visibility you need to meet your 30-day NDB
obligation, and does not contain terms that undercut your statutory accountability
under APP 8.

## Load the Reference

Before reviewing, read:

1. `/Users/max/Code/vibelaw/au/reference/INTERNET_DIGITAL_PRIVACY.md` →
   Privacy Act 1988, APP 8 (cross-border disclosure), APP 11 (security),
   NDB scheme, OAIC guidance
2. The practice profile at `~/.claude/plugins/config/legal_au/privacy/CLAUDE.md`
   → `## Privacy posture`, `## Data handling`, `## Breach response`

If the practice profile doesn't exist, say:

> I need your privacy posture before I can review a DPA against your specific
> obligations. Run the cold-start interview or tell me:
> - Your annual turnover (triggers APP entity threshold at $3M)
> - Whether you are the data discloser or data recipient in this DPA
> - Where the data will be processed (onshore, offshore, or hybrid)
> - Your current data breach response capability
> - Whether you have existing sub-processor registers
>
> I'll calibrate the review from there.

## The Review Framework

### 1. Threshold Classification

Start by confirming the APP entity status:

- **APP entity:** annual turnover >$3M (or excepted category — health service,
  credit reporting body, TFN recipient, Commonwealth contractor)
- **Small business:** <$3M turnover — still subject to basic obligations, but
  full APP 8 accountability may not apply. However, OAIC expects reasonable
  data handling regardless
- **State government entity:** covered by state privacy laws (PPIPA in NSW,
  PDP Act in VIC), not the federal Privacy Act. Different DPA analysis applies
- **Which side are you on:** discloser (sending data to a processor/service
  provider) or recipient (receiving data from a customer). The analysis is
  different — APP 8 applies to the discloser

Flag this in the output so the reader knows which framework applies.

### 2. APP 8 Cross-Border Accountability — The Core Obligation

APP 8.1 is the centre of gravity for Australian DPA review:

> Before an APP entity discloses personal information about an individual to
> a person who is not in Australia or an external Territory, the entity must
> take such steps as are reasonable in the circumstances to ensure that the
> overseas recipient does not breach the Australian Privacy Principles in
> relation to the information.

Key implications for DPAs:

- **Accountability cannot be contracted out.** The Australian discloser remains
  on the hook regardless of what the DPA says. If the processor in Singapore
  or the US has a breach, the OAIC will come after the Australian entity
- **"Reasonable steps"** — a properly drafted DPA with APP-equivalent
  contractual protections is the primary reasonable step. But it is not the
  only one — due diligence on the processor, ongoing monitoring, and audit
  rights also matter
- **Consent exception (APP 8.2(b)):** if the individual gives informed consent
  to the cross-border disclosure after being told that APP 8.1 won't apply,
  the reasonable-steps requirement is waived. This is a high bar — consent
  must be explicit, specific, and informed. A buried privacy policy reference
  won't cut it
- **Required or authorised by law exception (APP 8.2(d)):** limited — rarely
  applicable in commercial DPA contexts

Check: does the DPA acknowledge the discloser's APP 8 accountability, or does
it attempt to disclaim it? A clause saying "the processor is solely responsible
for data handling" is a red flag — it's legally ineffective and signals poor
Australian privacy hygiene.

### 3. Data Processing Scope — Purpose, Duration, Data Types, Data Subjects

A strong Australian DPA must define the processing scope with sufficient
particularity to demonstrate compliance with APP 6 (use and disclosure for
primary purpose only) and APP 3 (collection limited to what is necessary).

Review each element:

**Purpose limitation (APP 6):**
- Is the processing purpose clearly stated and limited?
- Does it tie back to the primary purpose of collection?
- "Any lawful purpose" or "as reasonably directed" is too broad under
  Australian principles-based law — the OAIC expects specificity
- If the processor can use data to improve its own services/models, flag
  this as a potential APP 6 issue if it was not disclosed at collection

**Duration:**
- Is there a defined retention period?
- Does it align with APP 11 (destroy or de-identify when no longer needed)?
- "Perpetual" or "for the term of the agreement plus [indefinite period]"
  needs justification against APP 11
- Check for data lifecycle provisions — creation, storage, archiving, deletion

**Data types:**
- Are the categories of personal information specified?
- Sensitive information (health, biometrics, criminal record, political
  opinions, etc.) triggers higher obligations under APP 3.3 — does the DPA
  acknowledge this?
- If the DPA says "all personal information provided by the discloser",
  that is acceptable but should be paired with an obligation on the discloser
  to minimise what it sends

**Data subjects:**
- Are the categories of individuals identified (customers, employees, users)?
- Employee records may be exempt from the Privacy Act for private sector
  employers — is the DPA inadvertently extending protections to exempt data?

### 4. Sub-Processor Governance

Sub-processors are the #1 blind spot in Australian DPAs. APP 8 applies at
every link in the chain — if your processor engages a sub-processor in
Vietnam, you are still accountable under APP 8.

Review:

**Prior approval:**
- Does the discloser have a right to approve sub-processors before engagement?
- General authorisation with notice-and-objection rights is the market
  standard — is the objection right meaningful (e.g., 30 days to object
  with termination right if objection is reasonable)?
- A list of pre-approved sub-processors at contract execution is good
  practice — if the DPA says "we'll tell you later", flag it

**Flow-down obligations:**
- Does the DPA require the processor to flow down APP-equivalent obligations
  to sub-processors?
- Does the processor remain liable for sub-processor acts/omissions?
- If the processor's sub-processor DPA is weaker than the head DPA, the
  APP 8 chain is broken — flag this

**Onward transfer:**
- Can sub-processors engage their own sub-processors? If so, the same
  controls must apply recursively
- The OAIC expects the Australian discloser to have visibility of the full
  data supply chain — a DPA that says "processor will use commercially
  reasonable efforts to ensure sub-processors comply" is weak

### 5. Security Measures (APP 11)

APP 11 requires APP entities to take reasonable steps to protect personal
information from misuse, interference, loss, unauthorised access, modification,
or disclosure. The DPA must specify what the processor will do.

Review:

**Specificity:**
- "Industry-standard security measures" is not enough. The DPA should
  reference specific controls: encryption at rest and in transit, access
  controls, network segmentation, vulnerability management, penetration
  testing cadence, incident response capability
- Alignment with recognised frameworks (ISO 27001, ASD Essential Eight,
  NIST CSF) is good practice — if the processor is certified, the DPA
  should reference the certification and require ongoing maintenance

**Australian-specific security considerations:**
- The Australian Signals Directorate (ASD) Essential Eight is the
  government-standard maturity model. For government contracts, Essential
  Eight alignment is increasingly mandatory
- The Privacy Act does not mandate specific technical controls, but the
  OAIC will ask "what steps did you take?" after a breach. A DPA that
  references a recognised framework is strong evidence of reasonable steps
- Hosting in Australian data centres (Sydney, Melbourne regions) is not
  strictly required by APP 8 but is relevant to the "reasonable steps"
  analysis — onshore processing reduces jurisdictional risk

### 6. Audit Rights

The OAIC expects APP entities to verify processor compliance, not just
assume it. Audit rights in the DPA are how you do that.

Review:

**Right to audit:**
- Does the discloser have a right to audit the processor's compliance?
- Is it on reasonable notice (typically 30 days)?
- Who bears the cost — discloser (standard) or processor (if material
  non-compliance found)?
- Can the discloser engage an independent auditor, or must it use the
  processor's own SOC 2/ISO 27001 report?
- SOC 2 reports are common in SaaS DPAs — they are useful but they
  are not a substitute for APP-specific audit rights. A SOC 2 report
  answers US trust services criteria, not APP 8 accountability

**Frequency:**
- Annual audit rights are standard
- After a security incident, an expedited right to audit is important
  but often negotiated out — flag if missing

### 7. Breach Notification — The NDB Interaction

This is the most operationally critical part of an Australian DPA. The NDB
scheme gives the discloser 30 days from *awareness* to assess and notify
eligible breaches. If the processor doesn't tell the discloser promptly,
the discloser will miss the deadline and face OAIC enforcement.

Review:

**Notification timeframes:**
- The DPA must require the processor to notify the discloser of a data
  breach **without undue delay** and in any event within a timeframe that
  allows the discloser to meet its 30-day NDB obligation
- 24-72 hours from processor awareness is the market standard for critical
  breaches. "Promptly" or "as soon as practicable" is too vague —
  push for a hard number
- The 30-day NDB clock starts when the discloser has *reasonable grounds
  to believe* an eligible data breach may have occurred. If the processor's
  initial notification is vague, the discloser must still start the
  assessment clock — the DPA should require the processor to provide enough
  detail for the discloser to assess eligibility

**Who notifies whom:**
- The DPA should specify: processor notifies discloser → discloser assesses
  eligibility → discloser notifies OAIC and affected individuals
- The processor should not notify OAIC or individuals directly unless the
  DPA specifically contemplates it (which is unusual — OAIC expects the
  APP entity to manage notifications)
- If the processor is an APP entity in its own right, it may have
  independent NDB obligations — the DPA should coordinate, not conflict

**Notification content:**
- The processor's notification to the discloser should include: description
  of the breach, categories and approximate number of individuals affected,
  categories and approximate number of records, likely consequences, measures
  taken or proposed, and contact point
- This aligns with the NDB statement requirements under s26WK of the
  Privacy Act

**Coordination:**
- The DPA should establish who leads communications with regulators
  and affected individuals
- Joint privilege considerations — communications between discloser and
  processor about a breach should be covered by common interest privilege
  where possible. Flag if the DPA is silent on privilege

### 8. Data Return and Deletion on Termination

APP 11 requires APP entities to destroy or de-identify personal information
when it is no longer needed. At contract end, the data is presumptively no
longer needed.

Review:

**Return or deletion:**
- Does the DPA require the processor to return or delete all personal
  information at the discloser's election?
- What is the timeline — 30 days, 90 days? Australian guidance says
  "reasonable period" — 30 days is defensible
- Is there a retention carve-out for legal obligations (tax, employment
  law)? This is acceptable but must be limited to the retention period
  required by law and the data must be secured during that period

**Certification of deletion:**
- Does the DPA require the processor to certify in writing that deletion
  is complete?
- For cloud services, "deletion" may mean logical deletion with eventual
  physical overwrite — the DPA should address this and set expectations
- Backup media: does the DPA address data in backups? Standard practice
  is to require deletion from live systems within the agreed timeline
  and from backups within the backup cycle (typically 30-90 days), with
  the data remaining protected during that period

### 9. Liability and Indemnities — APP 8 Accountability Cannot Be Contracted Out

This is where Australian DPAs differ most from GDPR-style DPAs:

**Statutory accountability is non-delegable:**
- APP 8 accountability is a statutory obligation on the Australian discloser.
  No contract term can shift that obligation to the processor
- A clause that says "the processor assumes all liability for data breaches"
  is misleading — it does not relieve the discloser of OAIC exposure
- What a liability clause *can* do is give the discloser a contractual
  right of recovery against the processor — but the OAIC will still
  pursue the discloser

**Liability caps:**
- Common in SaaS DPAs: liability capped at 12 months' fees or a fixed amount
- Under Australian law, liability caps are generally enforceable, but
  they cannot exclude liability for breach of statute (s64 ACL)
- Flag if the liability cap is so low it undermines the commercial
  incentive for the processor to comply — a $50,000 cap on a DPA where
  the data breach could cost $2M+ in notification costs is effectively a
  get-out-of-jail-free card for the processor

**Indemnities — what should be covered:**
- Data breach costs: regulatory fines (OAIC penalties under s13G —
  up to $2.22M for serious or repeated interference with privacy),
  notification costs (individual notification, call centre, credit
  monitoring), remediation costs (forensic investigation, system
  remediation), and legal costs
- Third-party claims: individuals suing the discloser (and the
  statutory tort for serious invasion of privacy, once enacted,
  will increase this exposure)
- The processor's breach of the DPA, negligence, or wilful misconduct

### 10. Governing Law and Dispute Resolution

Australian law is strongly preferred for APP 8 enforcement. If the processor
is offshore and governed by foreign law:

**Governing law:**
- Australian law (and specifically the law of NSW, Victoria, or the
  discloser's state) is the gold standard
- If the processor insists on its home jurisdiction law, the DPA must
  at minimum include an express term that the processor will comply with
  APP-equivalent standards regardless of governing law
- US-governed DPAs (California, Delaware, New York) are common with US
  SaaS providers — check whether the DPA references "applicable data
  protection law" broadly enough to capture the APPs

**Dispute resolution:**
- Australian courts should have non-exclusive jurisdiction at minimum
- Arbitration clauses: flag if the arbitration seat is offshore and the
  costs of enforcement would be disproportionate to the claim
- OAIC complaints: the DPA cannot exclude or limit an individual's right
  to complain to the OAIC — any clause attempting to do so is void

### 11. Additional Clauses Worth Checking

- **Data localisation:** does the DPA specify where data is stored and
  processed? Relevant for government contracts (Hosting Certification
  Framework) and sensitive sectors (health, defence)
- **Change of control:** what happens if the processor is acquired? The
  discloser should have termination rights if the acquirer has a poor
  privacy track record
- **Insurance:** does the processor carry cyber insurance appropriate
  to the data risk? The DPA should require maintenance of cyber insurance
  and evidence on request
- **Regulatory cooperation:** does the DPA require the processor to
  cooperate with OAIC investigations? This is not automatic under
  foreign law

## Output Format

```markdown
## DPA Review: [Document / Vendor Name]

**Date:** [today]
**APP entity:** Yes / No / Below threshold
**Role:** Discloser to processor / Recipient from customer
**Cross-border:** Yes / No (if yes, list jurisdictions)
**OAIC reference:** Privacy Act 1988, APP 8, APP 11, NDB scheme

### Executive Summary

[2-3 sentences — overall risk posture, worst gap, whether this DPA is fit
for purpose under Australian law]

### APP 8 Cross-Border Assessment

| Element | Status | Notes |
|---|---|---|
| APP 8.1 reasonable steps | ✓ / ⚠️ / ✗ | [whether the DPA + due diligence = reasonable steps] |
| Consent exception available | Yes / No | [whether consent could fill gaps] |
| Offshore jurisdictions | [list] | [adequacy/non-adequacy, any specific risks] |

### Processing Scope

| Element | Term in DPA | Gap |
|---|---|---|
| Purpose | [quoted or summarised] | [too broad / unclear / acceptable] |
| Duration | [term] | [retention concerns] |
| Data types | [categories] | [sensitive data flagged?] |
| Data subjects | [categories] | [employee records exemption interaction?] |

### Priority Issues

**1. [Issue]** — 🔴 Critical
   Clause: [reference]
   Finding: [what's wrong]
   Requirement: [APP 8 / APP 11 / NDB scheme reference]
   Fix: [specific clause amendment]

**2. [Issue]** — 🟠 Important
   [same structure]

**3. [Issue]** — 🟡 Improvement
   [same structure]

### Breach Notification — NDB Readiness

| Element | Term | Gap |
|---|---|---|
| Processor → Discloser timeline | [hours/days] | [can discloser meet 30-day clock?] |
| Notification detail | [specified / vague] | [sufficient for eligibility assessment?] |
| Coordination | [who leads] | [privilege addressed?] |

### Termination and Data Lifecycle

| Element | Term | Gap |
|---|---|---|
| Return/deletion right | [discloser election / processor decides] | |
| Timeline | [days] | |
| Certification | [required / not required] | |

### Liability and Indemnities

| Element | Term | Gap |
|---|---|---|
| Liability cap | [$ amount or formula] | [adequate vs potential breach costs?] |
| Indemnities for breach | [scope] | [covers OAIC fines, notification, remediation?] |
| APP 8 non-delegability acknowledged | Yes / No | |

### Governing Law

[Governing law, jurisdiction, arbitration — is it enforceable against an
offshore processor for APP 8 purposes?]

### Recommendations

1. [Fix this first — highest risk]
2. [Fix this second]
3. [Nice to have — negotiate if leverage permits]

### Next Step

[Specific action — "instruct your solicitor to prepare a DPA addendum",
"request SOC 2 report and sub-processor list", "brief OAIC if breach is
imminent"]

---

**This is not legal advice.** It is a compliance analysis of the DPA
against the Privacy Act 1988 (Cth), the Australian Privacy Principles,
and OAIC guidance. Have your solicitor review and negotiate the DPA
before signing.
```

## APP 8 vs GDPR Art 28 — Quick Comparison

| Element | GDPR Art 28 | Australia APP 8 |
|---|---|---|
| Accountability model | Controller liable; processor directly liable under GDPR | Discloser remains accountable; no direct APP liability for offshore processor |
| Required DPA terms | Prescribed list in Art 28(3) | No prescribed list — "reasonable steps" is the standard |
| Sub-processors | Prior specific or general written authorisation | Not prescribed, but OAIC expects control via DPA |
| Breach notification | 72 hours to controller (Art 33) | No statutory processor→controller timeline — DPA must fill this gap |
| Deletion | On controller request or end of services | APP 11 requires destruction when no longer needed |
| Audit | Processor must make available all info necessary to demonstrate compliance | Discloser expected to verify through audit rights in DPA |
| Governing law risk | GDPR has extraterritorial reach | APPs have limited extraterritorial effect — DPA is the primary enforcement mechanism |

## Reference

- Privacy Act 1988 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/pa1988108/
- APP 8 — Cross-border disclosure of personal information
- APP 11 — Security of personal information
- NDB scheme — Part IIIC, Privacy Act 1988
- OAIC Guide to securing personal information: https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/guide-to-securing-personal-information
- OAIC APP guidelines (Chapter 8 — APP 8): https://www.oaic.gov.au/privacy/australian-privacy-principles-guidelines/chapter-8-app-8-cross-border-disclosure-of-personal-information
- `/Users/max/Code/vibelaw/au/reference/INTERNET_DIGITAL_PRIVACY.md`
- `~/.claude/plugins/config/legal_au/privacy/CLAUDE.md` (practice profile)
