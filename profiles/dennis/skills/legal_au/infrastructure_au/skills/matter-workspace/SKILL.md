---
name: matter-workspace-au
description: >
  Australian legal matter workspace — creates a structured file for managing
  a legal matter: parties, timeline, deadlines, costs exposure, evidence log,
  correspondence, and next steps. Built for Australian litigation (loser pays
  costs, Calderbank offers, limitation periods, court hierarchies). Use when
  opening a new legal matter, or when the user says "new matter", "open a file",
  "start a matter", "matter workspace".
argument-hint: "[describe the matter — who's involved, what happened, what jurisdiction]"
---

# Matter Workspace — Australian Legal Matter Management

## Purpose

Creates a structured workspace for an Australian legal matter. This is the
file that tracks everything — parties, court numbers, key dates, limitation
periods, costs exposure, evidence, correspondence, and next steps.

**The goal:** one Markdown file per matter that the agent reads/writes across
sessions. Human-readable. Machine-structured. Australian-specific: it knows
about loser-pays costs, Calderbank offers, limitation periods by state, and
court hierarchy.

## ⚠️ Mandatory Disclaimer

> This is a matter management tool. It does not provide legal advice. I am an
> AI, not a solicitor or barrister. The workspace created here is an
> organisational aid — it does not replace a solicitor's file management,
> and information recorded here is not protected by legal professional
> privilege unless it forms part of communications with your solicitor.
> I cannot be held liable for any loss or damage arising from missed
> deadlines, incorrect limitation period calculations, or reliance on
> this tool.

## What This Builds

A structured Markdown file at a user-specified location. Default filename:
`[matter-name]-[YYYY-MM-DD].md`. Contains YAML frontmatter for machine
readability plus structured sections for human use.

## The Workspace Structure

### YAML Frontmatter (Machine-Readable)

```yaml
---
matter:
  name: ""
  reference: ""
  type: [litigation/transaction/advisory/compliance/dispute]
  jurisdiction: [NSW/VIC/QLD/WA/SA/TAS/ACT/NT/CTH]
  court: [FCA/FCCA/Supreme/District/Magistrates/NCAT/VCAT/other]
  court_file_number: ""
  status: [pre-filing/active/settled/judgment/appeal/closed]

client:
  name: ""
  entity_type: [individual/sole_trader/partnership/ptyltd/public/trust/government]
  abn: ""
  acn: ""

other_parties:
  - name: ""
    role: [plaintiff/defendant/applicant/respondent/cross-claimant]
    entity_type: ""
    represented_by: ""

legal_team:
  solicitor: {name: "", firm: "", contact: ""}
  barrister: {name: "", chambers: "", contact: ""}

key_dates:
  incident_date: ""
  filing_date: ""
  service_date: ""
  first_directions: ""
  mediation: ""
  hearing_date: ""
  judgment_date: ""
  appeal_deadline: ""
  limitation_expiry: ""

costs:
  costs_jurisdiction: [standard/indemnity/no-costs]
  calderbank_offers: []
  costs_exposure_estimate: ""

created: ""
last_updated: ""
---
```

### Section 1: Matter Summary

```markdown
## Matter Summary

**What happened:** [2-3 sentence plain-English summary]

**What's at stake:** [money, injunction, declaration, regulatory penalty,
reputation — be specific about quantum where known]

**Current status:** [where things stand right now]

**Next milestone:** [the next thing that's going to happen and when]
```

### Section 2: Parties

```markdown
## Parties

### Our Client
- **Name:** [full legal name]
- **Entity:** [Pty Ltd / individual / etc.]
- **ABN/ACN:** [if applicable]
- **Role in matter:** [plaintiff / defendant / applicant / respondent]
- **Contact person:** [name, role, phone, email]
- **Instructions:** [summary of client's instructions and objectives]

### Other Parties

| Party | Role | Entity Type | ABN/ACN | Solicitor | Position |
|---|---|---|---|---|---|
| [Name] | [Plaintiff] | [Pty Ltd] | [ACN] | [Firm] | [Their claim/defence in one line] |
```

### Section 3: Jurisdiction & Court

```markdown
## Jurisdiction

**State/Territory:** [NSW / VIC / etc.]
**Court/Tribunal:** [Supreme Court of Victoria / VCAT / FCA / etc.]
**Court file number:** [if filed]
**Division/List:** [Commercial Court / Common Law / etc.]
**Judge/Member:** [if assigned]

**Jurisdictional notes:**
- Limitation period: [X years from Y — cite Act and section]
- Costs jurisdiction: [standard costs follow event / indemnity / no-costs tribunal]
- Appeal rights: [to which court, within how many days]
```

### Section 4: Limitation Periods

Australian limitation periods are state-based and cause-of-action-specific.
This section auto-calculates deadlines.

```markdown
## Limitation Periods

| Cause of Action | State | Period | Start Date | Expiry Date | Status |
|---|---|---|---|---|---|
| Breach of contract | [VIC] | 6 years | [date of breach] | [date] | [OK / WARNING / EXPIRED] |
| Negligence (PI) | [VIC] | 3 years | [date of discoverability] | [date] | [OK] |
| Defamation | [VIC] | 1 year | [date of publication] | [date] | [WARNING — 3 months remaining] |

**Standard limitation periods by state:**

| State | Contract | Tort (PI) | Defamation | Property | Equity |
|---|---|---|---|---|---|
| NSW | 6 years | 3 years (12 years longstop) | 1 year | 12 years | By analogy |
| VIC | 6 years | 3 years (12 years longstop) | 1 year | 15 years | By analogy |
| QLD | 6 years | 3 years | 1 year | 12 years | By analogy |
| CTH | 6 years | N/A (state) | N/A | N/A | N/A |
```

### Section 5: Costs Tracker

Critical for Australian litigation — loser pays costs.

```markdown
## Costs

**Costs jurisdiction:** [standard costs follow event / indemnity costs / no-costs (tribunal)]

**Costs exposure estimate:** $[estimated adverse costs if unsuccessful at hearing]
- Party-party costs: $[estimate]
- Disbursements: $[expert reports, filing fees, counsel fees]
- **Total exposure:** $[sum]

**Calderbank Offers**

| Date | Offer | Made By | Amount | Open Until | Beaten? |
|---|---|---|---|---|---|
| [date] | [summary] | [party] | $[amount] | [date] | [yes/no/tbd] |

**Note:** A Calderbank offer that is not beaten at judgment can shift costs
from standard to indemnity. Update this table whenever an offer is made or received.
```

### Section 6: Timeline

```markdown
## Timeline

| Date | Event | Details | Documents |
|---|---|---|---|
| [YYYY-MM-DD] | [Incident / breach] | [What happened] | — |
| [YYYY-MM-DD] | [Letter of demand sent] | [Summary] | [filename.pdf] |
| [YYYY-MM-DD] | [Proceedings filed] | [Court, file number] | [Statement of Claim] |
| [YYYY-MM-DD] | [Defence filed] | [Summary of defence] | [Defence.pdf] |
| [YYYY-MM-DD] | [First directions hearing] | [Orders made] | [Court orders] |
```

### Section 7: Evidence Log

```markdown
## Evidence

### Documents

| # | Description | Date | Source | Privileged? | Filed? |
|---|---|---|---|---|---|
| 1 | [Contract dated X] | [date] | Client | No | No |
| 2 | [Email chain re: Y] | [date] | Client | Yes — LPP | No |

### Witnesses

| Name | Role | Statement? | Will Attend? | Notes |
|---|---|---|---|---|
| [Name] | [Fact/expert] | [Yes/No/In progress] | [Yes/No/TBD] | [Key evidence they give] |

### Expert Reports

| Expert | Field | Report Date | Served? | Key Opinion |
|---|---|---|---|---|
| [Name] | [Specialty] | [date] | [Yes/No] | [One-line summary] |
```

### Section 8: Correspondence Log

```markdown
## Correspondence

| Date | From | To | Method | Subject | Privileged? |
|---|---|---|---|---|---|
| [date] | [name/firm] | [name/firm] | [Email/Letter/Phone] | [Subject] | [Yes/No] |
```

### Section 9: Legal Research

```markdown
## Legal Research

### Key Legislation
| Act | Section | Relevance |
|---|---|---|
| [e.g., Competition and Consumer Act 2010 (Cth)] | [s18] | [Misleading or deceptive conduct — applies to X] |

### Key Cases
| Case | Citation | AustLII | Principle |
|---|---|---|---|
| [Party names] | [[year] Court Number] | [link] | [One-line principle] |
```

### Section 10: Next Steps & Deadlines

```markdown
## Next Steps

| # | Action | Owner | Deadline | Status | Priority |
|---|---|---|---|---|---|
| 1 | [Draft letter of demand] | [Solicitor] | [date] | [In progress] | 🔴 |
| 2 | [Brief counsel] | [Solicitor] | [date] | [Not started] | 🟠 |
| 3 | [File defence] | [Solicitor] | [date — 28 days from service] | [Not started] | 🔴 |
| 4 | [Client to provide documents] | [Client] | [date] | [Waiting] | 🟡 |

### Upcoming Deadlines
- [date]: [Defence due — 28 days from service on [date]]
- [date]: [Directions hearing — [court] at [time]]
- [date]: [Limitation period expires — [cause of action]]
- [date]: [Calderbank offer expires]
```

## Output

When creating a new matter:

```markdown
## Matter Workspace Created

**File:** `[matter-name]-[date].md`
**Location:** [path]

**Matter:** [name]
**Type:** [litigation / transaction / advisory]
**Jurisdiction:** [state] — [court/tribunal]
**Limitation:** [period] — Expires [date]

### Critical Deadlines
- [immediate deadline — within 7 days]
- [near-term deadline — within 30 days]

### First Actions
1. [Most urgent action]
2. [Second action]

I'll update this workspace as the matter progresses. To add an event,
document, or deadline, just tell me and I'll log it.

---

**This is not legal advice.** I am an AI, not a solicitor. This workspace is an
organisational tool. Costs estimates are indicative only. Limitation periods must
be verified by a solicitor. Missed deadlines can be fatal to your case.
```

## Australian-Specific Features

This workspace is designed for Australian litigation:

- **Loser pays costs** — the costs tracker is front and centre because adverse
  costs exposure is often the biggest risk in AU litigation
- **Calderbank offers** — formal settlement offers tracked separately. Beating
  your own Calderbank offer can shift costs to indemnity
- **Limitation periods by state** — auto-flagged. Each state has different periods
  for different causes of action
- **Court hierarchy** — FCA, Supreme, District, Magistrates, NCAT, VCAT.
  Each has different rules, costs jurisdictions, and appeal paths
- **Without prejudice** — correspondence logged with privilege status
- **AGLC4 citations** — case citations in Australian format with AustLII links
- **Split profession** — separate fields for solicitor and barrister
- **No jury trials** — no jury-related fields (voir dire, jury instructions, etc.)

## Updating the Workspace

Just tell me what happened and I'll update the relevant section:

- "We filed the defence today" → updates timeline, next steps, status
- "They made a Calderbank offer — $50K" → adds to costs tracker, updates next steps
- "New expert report from Dr Smith" → adds to evidence log
- "Directions hearing set for 15 June" → updates key dates, adds deadline
- "Found this case — Mabo v Queensland (No 2)" → adds to legal research with AustLII link

## Reference

No legal reference required — this is a matter management tool. It references:
- Limitation Acts by state (for period calculations)
- Court rules (for filing deadlines)
- The user's VibeLaw config (for jurisdiction, entity type, solicitor details)
