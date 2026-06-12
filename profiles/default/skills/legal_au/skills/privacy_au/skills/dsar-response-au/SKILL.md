---
name: dsar-response-au
description: >
  Australian data subject access request (DSAR) response — APP 12 access
  rights, reasonable period (OAIC suggests 30 days), reasonable charges,
  verifying identity, searching for personal information, applying
  exemptions (frivolous/vexatious, impact on others' privacy, legal
  proceedings, enforcement), FOI interaction for government agencies,
  employee records exemption, credit reporting (Part IIIA), health records
  (state laws), and practical response process. Key differences from GDPR:
  no absolute 30-day clock, charges permitted, no right to erasure (APP 13
  correction only). For Australian businesses and agencies responding to
  individual access requests. Use when someone says "DSAR", "access request",
  "APP 12 request", "individual wants their data", or "privacy access".
argument-hint: "[paste the access request, or describe who is asking and what they want]"
---

# Data Subject Access Request — Response (Australia)

## Purpose

APP 12 gives individuals the right to access personal information held
about them by an APP entity. Unlike GDPR, Australia has no statutory
30-day deadline, allows reasonable charges, and has no "right to be
forgotten" — only a right to correct errors under APP 13. But don't
be fooled into thinking Australian DSARs are easy: the OAIC actively
investigates access complaints, the interaction with FOI for government
agencies is complex, and the employee records exemption creates traps
for unwary private sector employers.

**The goal:** guide a lawful, defensible, and efficient response to an
APP 12 access request — what to do, in what order, what to watch out
for, and when to push back.

## Load the Reference

Before responding, read:

1. `/Users/max/Code/vibelaw/au/reference/INTERNET_DIGITAL_PRIVACY.md` →
   Privacy Act 1988, APP 12 (access), APP 13 (correction), NDB scheme,
   employee records exemption
2. The practice profile at `~/.claude/plugins/config/legal_au/privacy/CLAUDE.md`
   → `## Privacy posture`, `## Data handling`, `## Breach response`

If the practice profile doesn't exist, say:

> I need your privacy posture before I can guide this DSAR response.
> Run the cold-start interview or tell me:
> - Your annual turnover (APP entity threshold at $3M)
> - Whether you are a private sector entity or government agency
> - Whether the request relates to employee records
> - Whether you handle health records (and which state)
> - Whether you have an existing access request procedure
>
> I'll calibrate the response from there.

## APP 12 — The Statutory Framework

APP 12.1:

> If an APP entity holds personal information about an individual, the
> entity must, on request by the individual, give the individual access
> to the information.

Key elements:

- **"Holds"** — includes information stored by a third-party processor
  on the entity's behalf (APP 12 applies to information the entity has
  control over, not just physical possession)
- **"Personal information about an individual"** — information or an
  opinion about an identified individual, or an individual who is
  reasonably identifiable. This is broad — it includes inferred data,
  behavioural data, metadata, and derived insights
- **"On request"** — no prescribed form. A verbal request is valid
  (though you can require it in writing for practical reasons)

APP 12.2 sets out the response obligation — the entity must respond
within a *reasonable period* and give access in the *manner requested*
by the individual, if reasonable and practicable.

## Key Differences from GDPR — What Australian Practitioners Need to Know

Australian DSARs are not GDPR DSARs. The differences are material:

### 1. No Statutory 30-Day Deadline

GDPR Art 12(3) mandates response "without undue delay and in any
event within one month." Australia has no such hard deadline.

APP 12 says a "reasonable period." The OAIC's APP guidelines suggest
that 30 calendar days is *generally* reasonable, but this is guidance,
not law. What is reasonable depends on:

- The volume and complexity of the information
- Whether the individual has cooperated (e.g., provided sufficient
  identity verification)
- Whether exemptions need to be assessed
- The entity's resources (relevant but not a complete defence)

**Practical point:** aim for 30 days as your default, but document
your reasons if you need longer. If a request is complex (e.g.,
hundreds of thousands of emails), a longer period is defensible —
but you must communicate with the individual about timing.

### 2. You Can Charge

Unlike GDPR (which requires free access in most cases), APP 12
permits reasonable charges. The OAIC says charges must not be
"excessive" and should not discourage access. What is reasonable:

- Photocopying and postage costs — uncontroversial
- Staff time for searching and compiling — debated. The OAIC says
  charges "should not be used to discourage access." Charging for
  executive time to review for exemptions is questionable
- IT costs for data extraction — defensible if genuinely incurred
- **Cannot charge for making the request** — no application fee

**Practical point:** if the cost of responding is genuinely high,
quote the individual before incurring costs. If they refuse to pay,
you can refuse access under APP 12.3(d) (access would have a
significant impact on the entity's operations — though this exemption
is narrow).

### 3. No Right to Erasure — Correction Only (APP 13)

This is the single biggest difference. Australia has no GDPR-style
"right to be forgotten." You cannot be compelled to delete accurate
personal information just because the individual wants it deleted.

What APP 13 does give:

- Right to correct *inaccurate, out-of-date, incomplete, irrelevant,
  or misleading* personal information
- Entity must take reasonable steps to correct
- If corrected, entity must notify other APP entities to whom the
  information was disclosed (if requested by the individual)
- If the entity *refuses* to correct, it must give written notice
  of the refusal, reasons, and the complaint mechanism to the OAIC

APP 11.2 requires destruction or de-identification when information
is *no longer needed* for any purpose — but this is not an individual
right to demand deletion. It is an entity obligation.

The 2024 reforms are introducing a limited right to erasure — but
for now, if someone says "delete all my data," the correct response
is: "We can correct any inaccurate information under APP 13, and we
destroy information when no longer needed under APP 11. We do not
have a general obligation to delete accurate information on request."

### 4. No Data Portability Right

GDPR Art 20 gives a right to data portability — receive data in a
structured, commonly used, machine-readable format. Australia has
no equivalent under the APPs. The Consumer Data Right (CDR) does
provide portability in banking, energy, and telecommunications —
but that's a different regime.

If an individual asks for data in CSV or JSON format, you are not
obliged to provide it (unless CDR applies). However, providing it
in a readable format is good practice and may head off an OAIC
complaint.

## APP 12 Exemptions — When You Can Refuse Access

APP 12.3 sets out the grounds on which access can be refused.
These must be applied carefully — blanket refusal without considering
the specific request will attract OAIC scrutiny.

### Exemption: Frivolous or Vexatious (APP 12.3(b))

The OAIC has not published detailed guidance on this, but the
concept is drawn from FOI law:

- **Frivolous:** the request has no serious purpose or value. Not
  just "annoying" — genuinely trivial
- **Vexatious:** the request is intended to harass, annoy, or
  cause disproportionate burden. Repeated requests for the same
  information after it has been provided, abusive language,
  requests made in bad faith

**Practical point:** document your reasoning carefully. The OAIC
will test this ground if the individual complains. A single email
saying "this is frivolous" is not enough — you need to show why.

### Exemption: Impact on Privacy of Others (APP 12.3(a))

If giving access would have an unreasonable impact on the privacy
of other individuals, you can refuse. This is the most commonly
invoked exemption.

**The balancing exercise:**
- Does the information relate to other identifiable individuals?
- Would those individuals reasonably expect that information to
  remain confidential?
- Can the other individuals' information be redacted while still
  providing meaningful access to the requester's own information?
- Did the other individuals consent to the disclosure?

**Practical point:** if a file contains both the requester's
personal information and another person's personal information,
you must redact the other person's information unless they consent.
You cannot refuse access to the whole file just because it contains
some third-party information — redact and release the rest.

### Exemption: Anticipated Legal Proceedings (APP 12.3(c))

If the information is subject to legal professional privilege, or
if giving access would prejudice anticipated legal proceedings:

- **Privilege:** legal advice and litigation privilege are absolute —
  privileged documents can be withheld entirely
- **Prejudice to proceedings:** if a dispute is anticipated and
  giving access to certain information would disadvantage the entity
  in that dispute, this exemption may apply. But it cannot be used
  as a blanket shield — you must identify specific prejudice

### Exemption: Prejudice to Enforcement Activities (APP 12.3(e))

If giving access would prejudice enforcement-related activities of
an enforcement body (police, ASIC, ACCC, ATO, etc.):

- Narrow — only applies where the entity is acting for or on behalf
  of an enforcement body
- The enforcement body must have requested non-disclosure, or the
  entity must reasonably believe disclosure would prejudice an
  investigation

### Exemption: Unlawful Activity or Misconduct (APP 12.3(f))

If giving access would reveal evaluative information generated
within the entity in connection with a commercially sensitive
decision-making process, or if the request relates to:

- Suspected unlawful activity or misconduct
- An investigation into suspected unlawful activity or misconduct

Again, narrow — must be a genuine investigation, not a general
performance review.

### Exemption: Significant Impact on Operations

If responding would have a significant and unreasonable impact
on the entity's operations or resources — this is a catch-all
but is interpreted narrowly by the OAIC. A large request alone
is not enough; the impact must be disproportionate. Offering
to provide access in stages is a better response than outright
refusal.

## Special Regimes — When APP 12 Isn't the Whole Picture

### Employee Records Exemption (Private Sector)

Section 7B(3) of the Privacy Act exempts employee records held by
a private sector employer where the record relates directly to the
employment relationship.

**This is a complete exemption** — APP 12 does not apply to employee
records. A private sector employee cannot use APP 12 to access
their HR file.

**But:**
- The exemption only applies to *current and former* employment
  relationships. Job applicant records are covered by the APPs
- The exemption is for the *Privacy Act only*. Other laws (Fair
  Work Act, state workplace surveillance laws, WHS laws) may
  give access rights
- **Government employees are not covered** by this exemption —
  their access rights are governed by FOI and public sector
  employment law
- Contractors and independent contractors are *not* employees —
  the exemption does not apply to them

### Government Agencies — FOI Interaction

For Australian Government agencies (and some state agencies), an
APP 12 request is often also an FOI request under the Freedom of
Information Act 1982 (Cth).

Key considerations:

- **FOI has stricter timelines** — 30 days with possible extension
- **FOI has its own exemption regime** — broader than APP 12
- **FOI charges** — application fees and processing charges may
  apply (subject to public interest and hardship waivers)
- **OAIC dual role** — the OAIC is both the privacy regulator
  and the FOI review body. An individual who is unhappy with an
  APP 12 response from a government agency can complain to the
  OAIC under both privacy and FOI frameworks
- **FOI is a right of access to documents, not just personal
  information** — broader scope, different analysis

**Practical point:** if you are a government agency, treat every
APP 12 request as a potential FOI request and apply both frameworks.
If the individual hasn't specified which regime they're using,
assume both.

### Credit Reporting — Part IIIA

The Privacy Act Part IIIA establishes a separate credit reporting
regime with its own access rights:

- Credit reporting bodies (Equifax, Illion, Experian) must give
  individuals access to their credit information
- Credit providers (banks, lenders) have separate access obligations
- The access right under Part IIIA is broader in some respects —
  individuals can access credit eligibility information held by
  credit providers, not just credit reporting bodies
- If a request relates to credit information, it may be a Part IIIA
  request, not (or in addition to) an APP 12 request

### Health Records — State-Based Complexity

Health information is "sensitive information" under the Privacy Act
and covered by APP 12. But state laws may overlap:

- **NSW:** Health Records and Information Privacy Act 2002 (HRIP Act) —
  separate access regime for health information held by NSW public
  and private sector organisations
- **Victoria:** Health Records Act 2001 — similar separate regime
- **ACT:** Health Records (Privacy and Access) Act 1997
- If the entity holds health information and is in a state with
  health privacy legislation, check whether the state regime applies
  in addition to, or instead of, the federal APPs

## Practical Response Process

### Phase 1: Receive and Acknowledge

1. **Log the request.** Date received, method (email, form, verbal),
   identity of requester (as claimed), scope of information requested
2. **Acknowledge promptly** — within 5 business days is good practice.
   The acknowledgment should:
   - Confirm receipt
   - Explain the process and expected timeline
   - Request ID verification if not already provided
   - Ask the individual to narrow the scope if the request is broad
     ("all information you hold about me" — ask them to specify what
     they are looking for)
   - Advise if charges will apply (estimate if possible)
3. **Set the 30-day expectation** — tell them you aim to respond
   within 30 days, but it may take longer if the request is complex.
   This starts managing expectations from day one

### Phase 2: Verify Identity

Before you search for or disclose any personal information, verify
that the requester is who they claim to be:

- **Existing relationship:** if the individual is an existing customer,
  employee, or user, verify through existing channels (email to known
  address, phone call to known number, in-person ID check)
- **No existing relationship:** if you do not have a pre-existing
  relationship with the requester (e.g., someone claiming to be a
  former customer from years ago), you need stronger verification —
  certified copy of photo ID, statutory declaration
- **Authorised representative:** if someone is requesting on behalf
  of another individual (parent for child, attorney under power of
  attorney, legal representative), verify both the representative's
  identity and their authority to act
- **Do not disclose to unverified requesters** — this is itself a
  data breach. If you cannot verify identity, refuse access and
  explain why

### Phase 3: Search for Personal Information

This is often the hardest part. APP 12 covers all personal
information "held" by the entity — not just what's in a tidy database.

Search across:

- **Structured data:** CRM, HRIS, billing systems, user databases,
  analytics platforms
- **Unstructured data:** email archives, chat logs (Slack, Teams),
  shared drives, document management systems, call recordings,
  CCTV footage
- **Third-party held data:** information held by processors, cloud
  providers, and service providers on your behalf. You are
  responsible for retrieving it — push this obligation onto your
  vendors via the DPA
- **Metadata and inferred data:** IP logs, behavioural analytics,
  profiling scores, AI/ML model outputs. APP 12 covers this too
- **Archived and backup data:** you are expected to search archives
  if they are reasonably accessible. Offline backup tapes that
  would require significant effort to restore may be excluded on
  practicability grounds

**Document the search.** Keep a record of:
- Which systems were searched
- Search terms used
- What was found
- What was not searched and why (e.g., backup tapes, legacy systems
  no longer accessible)

This documentation is essential if the individual complains to the
OAIC — it shows you took reasonable steps.

### Phase 4: Compile the Response

For each item of personal information found:

1. **Is it about the requester?** If it's mixed (contains both
   the requester's PI and third-party PI), redact the third-party
   content. If it's entirely about a third party, exclude it
2. **Does an exemption apply?** Apply APP 12.3 exemptions as
   above. Document each exemption applied, including the specific
   ground and reasoning
3. **Is it privileged?** Legal professional privilege is absolute —
   do not disclose privileged documents. Get legal advice if unsure
4. **Can it be provided in the format requested?** APP 12.2 says
   access should be given in the manner requested if reasonable
   and practicable. If the individual asks for electronic copy,
   provide it (unless security or volume prevents it)

**What access looks like in practice:**
- A copy of the information (electronic or hard copy)
- An opportunity to inspect the information (e.g., view on screen)
- A summary or explanation (if the individual agrees — cannot
  substitute summary for access without consent)

### Phase 5: Respond

The response package should include:

1. **Cover document** summarising:
   - What information is provided
   - What has been redacted or withheld and on what grounds
   - What has not been searched and why
   - The individual's right to complain to the OAIC if dissatisfied
2. **The personal information itself** — organised, labelled, and
   in a usable format
3. **Notice of correction rights** — the individual has the right
   to request correction of inaccurate information under APP 13.
   Include instructions for how to do this
4. **Invoice** (if charges apply) — itemised and reasonable

### Phase 6: Keep Records

APP 1.2 and the OAIC expect APP entities to maintain records of
access requests:

- Date of request and identity of requester
- How identity was verified
- What was searched, and search terms
- What was provided, redacted, or withheld (and on what grounds)
- Date of response
- Any charges levied and paid

Retain these records for at least 7 years (aligning with general
limitation periods and OAIC investigation timeframes).

## Output Format

```markdown
## DSAR Response Plan: [Requester Name / Reference]

**Date received:** [date]
**APP entity:** Yes / No
**Response due:** [target date — aim for 30 days from receipt]
**OAIC reference:** Privacy Act 1988, APP 12, APP 13

---

### Request Summary

| Element | Detail |
|---|---|
| Requester | [name, relationship to entity] |
| Identity verified | Yes / No / In progress |
| Scope of request | [what they are asking for] |
| Format requested | [electronic / hard copy / inspection] |
| Special regime applies | None / FOI / Part IIIA / Employee records / State health |

### Identity Verification

[Method used, documents sighted, any issues — if not yet verified,
instructions for what is needed before disclosure]

### Search Plan

| System | Type | Search Terms | Expected Volume |
|---|---|---|---|
| [CRM] | Structured | [terms] | [estimate] |
| [Email archive] | Unstructured | [terms] | [estimate] |
| [Processor — AWS Sydney] | Cloud | [terms] | [estimate] |

### Assessment — What Can Be Provided

| Information Found | APP 12 Status | Basis |
|---|---|---|
| [description] | Provide | [APP 12.1 — personal information about the individual] |
| [description] | Redact | [APP 12.3(a) — unreasonable impact on privacy of others] |
| [description] | Withhold | [APP 12.3(c) — legal professional privilege] |
| [description] | Not searched | [Backup tape — not reasonably accessible] |

### Exemptions Applied

| Ground | Information Affected | Reasoning |
|---|---|---|
| APP 12.3(a) — impact on others' privacy | [documents] | [why redaction is necessary] |
| APP 12.3(c) — legal privilege | [documents] | [basis of privilege claim] |

### Charges

| Item | Amount | Basis |
|---|---|---|
| [e.g., Photocopying 50 pages] | [$] | [Reasonable cost recovery] |
| **Total** | [$] | |

### Response Package

- [ ] Cover document with rights notice
- [ ] Personal information (organised and labelled)
- [ ] Redaction schedule (what was redacted and why)
- [ ] APP 13 correction instructions
- [ ] OAIC complaint information
- [ ] Invoice (if applicable)

### Record Keeping

[Confirm that request, search, response, and exemptions are
documented and retained for 7 years]

---

**This is not legal advice.** This is an operational guide to
responding to an APP 12 access request under the Privacy Act
1988 (Cth) and OAIC guidance. Have your solicitor review
exemption claims before responding.
```

## DSAR — Common Pitfalls and Traps

1. **Treating APP 12 like GDPR** — the 30-day clock is not statutory,
   charges are permitted, and there is no right to erasure. Applying
   GDPR rules to an Australian DSAR leads to over-compliance and
   unnecessary cost
2. **Overlooking unstructured data** — email archives, Slack messages,
   and chat logs are the biggest source of personal information that
   gets missed. The OAIC will ask whether you searched them
3. **Blanket refusal on "burden" grounds** — the OAIC expects you
   to work with the individual to narrow the scope, not just say no
4. **Disclosing third-party information** — the most common cause of
   an access request turning into a data breach. Redact aggressively
5. **Ignoring the FOI dimension for government agencies** — if you
   are a government agency and you respond under APP 12 without
   considering FOI, you may fail to discharge FOI obligations
6. **Employee records exemption overreach** — the exemption covers
   *current and former* employee records for *private sector*
   employers only. It does not cover contractors, job applicants,
   or government employees
7. **Charging without notice** — the OAIC expects you to tell the
   individual about charges before incurring them. A surprise
   invoice after the fact invites complaints
8. **No documented search** — if the individual complains to the
   OAIC and you cannot show what you searched, the OAIC will assume
   you didn't search adequately

## Reference

- Privacy Act 1988 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/pa1988108/
- APP 12 — Access to personal information
- APP 13 — Correction of personal information
- OAIC APP Guidelines — Chapter 12 (APP 12): https://www.oaic.gov.au/privacy/australian-privacy-principles-guidelines/chapter-12-app-12-access-to-personal-information
- OAIC — Access to your personal information: https://www.oaic.gov.au/privacy/your-privacy-rights/access-your-personal-information
- Freedom of Information Act 1982 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/foia1982222/
- Privacy Act Part IIIA — Credit reporting
- Employee records exemption — s7B(3) Privacy Act 1988
- `/Users/max/Code/vibelaw/au/reference/INTERNET_DIGITAL_PRIVACY.md`
- `~/.claude/plugins/config/legal_au/privacy/CLAUDE.md` (practice profile)
