---
name: chronology-au
description: >
  Australian litigation chronology — structured event timeline with DD/MM/YYYY
  dates, source references, and significance to cause of action and limitation
  periods. Use when building a matter chronology, or when user says "chronology",
  "timeline", "sequence of events".
argument-hint: "[describe the matter and key events — provide dates and source documents]"
---

# Litigation Chronology

## Purpose

A chronology is the backbone of any litigation matter. It maps every relevant
event in chronological order, linked to source documents, and tagged by
significance. It's used in pleadings, briefs to counsel, witness preparation,
settlement negotiations, and trial.

## Load the Reference

`/Users/max/Code/vibelaw/au/reference/LITIGATION_DISPUTES.md`

## ⚠️ Disclaimer

> This is not legal advice. Chronologies are case management tools. They do
> not replace legal analysis. Brief a litigation solicitor.

## Structure

### DD/MM/YYYY — Event Description
**Source:** [Document reference — contract cl X, email from A to B dated Y, invoice #Z]
**Significance:** [Why this matters — breach occurred here, limitation runs from here, notice was given, etc.]

### Date Format

Use DD/MM/YYYY throughout. Australian courts use this format. Common errors:
- US format (MM/DD/YYYY) — do not use. "03/04/2024" is ambiguous
- Write months in words for important dates: "3 April 2024"

## The Chronology Framework

### Layer 1: Key Dates from Pleadings
Extract from statement of claim and defence:
- Date of contract/relationship
- Date of alleged breach
- Date of damage/loss
- Date of demand/notice
- Date proceedings filed
- Date defence filed

### Layer 2: Documentary Evidence
Add events supported by documents:
- Emails
- Letters
- Invoices
- Meeting minutes
- Text messages
- Diary entries

### Layer 3: Contextual Events
Add events that provide context:
- Industry developments
- Regulatory changes
- Personnel changes
- Market conditions

## Link to Limitation Periods

Flag events that trigger limitation periods:
- 🔴 Limitation trigger: date of breach — 6 years contract / 3 years tort (PI)
- 🔴 Limitation trigger: date of discoverability — personal injury
- 🔴 Limitation trigger: date of publication — defamation 1 year

## Output Format

```markdown
## Chronology — [Matter Name]

**Matter:** [description]
**Court:** [court/file number]
**Prepared:** [date]

| Date | Event | Source | Significance |
|---|---|---|---|
| 15/01/2024 | Contract signed between P and D | Contract [ref] | Establishes contractual relationship |
| 03/04/2024 | D failed to deliver goods by due date | Contract cl 5, email 03/04/2024 | 🔴 Breach — limitation runs from this date |
| 10/04/2024 | P sent letter of demand | Letter [ref] | Notice of breach, pre-litigation step |

### Limitation Deadlines
- Breach of contract: 6 years from 03/04/2024 → expires 03/04/2030 ✅
- [No urgency]

### Key Themes
- [theme]
- [theme]
```

## Reference

- `/Users/max/Code/vibelaw/au/reference/LITIGATION_DISPUTES.md`
