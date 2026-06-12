---
name: claim-chart-au
description: >
  Australian litigation claims and defences matrix — cross-references each
  allegation in the statement of claim against the defence response (admit/
  deny/not admit), supporting evidence, and reply. Use when analysing pleadings
  or preparing for trial, or when user says "claim chart", "pleadings analysis",
  "defence matrix".
argument-hint: "[describe the pleadings — provide statement of claim and defence]"
---

# Claims & Defences Matrix

## Purpose

A claim chart maps every allegation in the statement of claim against the
defence response. It identifies admitted facts (which need no evidence),
disputed facts (which are the focus of trial), and gaps in the evidence.
It's the single most useful tool for pleadings analysis and trial preparation.

## Load the Reference

`/Users/max/Code/vibelaw/au/reference/LITIGATION_DISPUTES.md`

## ⚠️ Disclaimer

> This is not legal advice. Claims charts are analytical tools. Pleadings
> must be reviewed by a litigation solicitor.

## The Matrix

### Structure

| # | SOC Para | Allegation | Defence | Status | Evidence | Notes |
|---|---|---|---|---|---|---|
| 1 | [3] | P and D entered into a contract on 15 Jan 2024 | Admitted | ✅ | Contract doc [ref] | Admitted fact — no evidence required |
| 2 | [4] | D was required to deliver goods by 3 April 2024 | Admitted | ✅ | Contract cl 5 | Admitted |
| 3 | [5] | D failed to deliver by due date | Denied | ❌ | Email 03/04/2024, delivery docket | DISPUTED — focus of trial |
| 4 | [6] | P suffered loss of $50,000 | Not admitted | ❓ | Profit & loss statements, expert report | D puts P to proof |

### Status Codes

- ✅ Admitted — no evidence required. Binding on the party who admitted
- ❌ Denied — disputed. Must be proved by the party alleging
- ❓ Not admitted — D does not know and cannot admit. P must prove
- ⚠️ Qualified admission — admitted with qualification (note the qualification)

### Using the Chart

**For trial preparation:**
- Focus on ❌ and ❓ items — these are what you need to prove
- ✅ items can be agreed in statement of agreed facts
- Map evidence to each disputed allegation

**For settlement:**
- Identify strength of evidence on disputed items
- Identify conceded items (can't be contested at trial)
- Assess overall prospects based on how many key allegations are disputed
  and what evidence supports them

**For witness preparation:**
- Which witnesses can give evidence on disputed items?
- Are there gaps that need additional witnesses?

### Tracking Amendments

- [ ] Note amended pleadings — which allegations changed?
- [ ] Track version history: original SOC → amended SOC → second amended SOC
- [ ] Flag if amendment was by consent or by leave (Aon v ANU considerations)

## Output Format

```markdown
## Claim Chart — [Matter Name]

**Pleadings:** SOC filed [date], Defence filed [date]
**Prepared:** [date]

### Summary
- Total allegations: [X]
- Admitted: [Y] — no evidence required
- Denied: [Z] — must be proved
- Not admitted: [A] — P must prove

### Matrix

| # | SOC | Allegation | Defence | Status | Evidence | Witness |
|---|---|---|---|---|---|---|
| 1 | [3] | [summary] | Admitted | ✅ | [doc ref] | — |

### Disputed Issues for Trial
1. [Key disputed fact — what needs to be proved]
2. [Key disputed fact]

### Evidence Gaps
- [Gap — allegation X has no documentary support]
- [Gap — witness needed for allegation Y]
```

## Reference

- `/Users/max/Code/vibelaw/au/reference/LITIGATION_DISPUTES.md`
- Civil Procedure Act 2010 (Vic) — overarching obligations on pleadings
- UCPR (NSW) — pleading requirements
- *Aon Risk Services v ANU* [2009] HCA 27 — amendments
