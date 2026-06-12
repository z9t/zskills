---
name: federal-law-search-au
description: >
  Search Australian federal court records via the Commonwealth Courts Portal.
  Find cases by party name (individual or organisation), file number, date
  range, court, registry, and application type. The primary source for
  verifying federal court proceedings — complements AustLII's judgment
  database with the official court filing registry.
argument-hint: "[party name, file number, or case details to search for]"
---

# Australian Federal Law Search — Agent Protocol

## ⚠️ Disclaimer

> This is not legal advice. I am an AI, not a solicitor or barrister.
> This protocol describes how to search the Commonwealth Courts Portal
> for federal court filing records. Search results are public court
> records — they indicate cases exist but do not substitute for reading
> the actual judgment on AustLII. I cannot be held liable for any loss
> or damage arising from reliance on search results provided through
> this protocol.

## What This Is

The Commonwealth Courts Portal (`comcourts.gov.au`) is the official
registry of federal court filings in Australia. It covers:

- **Federal Court of Australia** (FCA)
- **Federal Circuit and Family Court of Australia** (FCFCOA)
- **Federal Magistrates Court** (FMC — historical)

This is NOT a judgment database — that's AustLII. This is the filing
registry: it tells you what cases exist, who the parties are, when
they were filed, what they're about, and whether they're open or closed.

## Primary Tool: comcourts-search

The generic utility at `/Users/max/Documents/Code/utilities/scripts/comcourts-search`
queries the Commonwealth Courts Portal and returns structured JSON.

### Basic Searches

```bash
# Party name search (exact match)
comcourts-search --name "Denuto" --json

# Partial name match (finds "Denuto Holdings", "Denuto Pty Ltd", etc.)
comcourts-search --name "Denuto" --partial --json

# File number search
comcourts-search --file-number "NSD615/2020" --json

# Open cases only
comcourts-search --name "Denuto" --partial --status open --json
```

### Filtered Searches

```bash
# By court
comcourts-search --name "Denuto" --partial --court federal --json

# By application type
comcourts-search --name "Denuto" --partial --type "Fair Work" --json

# By registry (state)
comcourts-search --name "Denuto" --partial --registry "NSW" --json

# By date range
comcourts-search --name "Denuto" --partial --after 01/01/2020 --before 31/12/2024 --json

# Combined filters
comcourts-search --name "Denuto" --partial --court federal --status open --type "Consumer Protection" --json
```

### Helper Flags

```bash
comcourts-search --list-courts      # Available court filters
comcourts-search --list-types       # Available application types
comcourts-search --list-registries  # Available registries
```

### Output Format

```json
{
  "query": {"name": "Denuto", "partial": true, "court": "any", "status": "any"},
  "count": 3,
  "cases": [
    {
      "party_name": "DENUTO PTY LTD",
      "file_number": "NSD1234/2023",
      "case_title": "FAIR WORK OMBUDSMAN v DENUTO PTY LTD & ORS",
      "application_type": "Fair Work",
      "filing_date": "15-Mar-2023",
      "registry": "NSW",
      "status": "Closed"
    }
  ]
}
```

## When to Use This vs AustLII

| Question | Use |
|---|---|
| "Does this company have any federal court cases?" | **comcourts-search** — filing registry |
| "What did the court decide in X v Y?" | **AustLII** — judgments database |
| "Is this case still ongoing?" | **comcourts-search** — status field (Open/Closed) |
| "I need the full judgment text" | **AustLII** — `https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/FCA/...` |
| "What's the citation for this case?" | **Both** — file number from comcourts, medium neutral citation from AustLII |
| "Has this person been involved in federal litigation?" | **comcourts-search** — party name search |

## Workflow: Verify Case Law References

When denuto cites a case, use this two-step verification:

1. **comcourts-search** — confirm the case exists in the filing registry
   ```bash
   comcourts-search --name "Denuto" --partial --json
   ```

2. **AustLII** — retrieve the actual judgment if available
   ```
   https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/FCA/2023/1234.html
   ```

If the case appears in comcourts-search but not on AustLII, the judgment
may not be published yet (recent filing, settlement, suppression order).
Report this honestly — don't fabricate a judgment summary.

## Application Types Reference

| Type | What It Covers |
|---|---|
| **Administrative Law** | Judicial review of government decisions, FOI, migration decisions |
| **Appeals And Related** | Appeals from lower courts or tribunals |
| **Bankruptcy** | Personal and corporate insolvency |
| **Competition Law** | ACCC actions, anti-competitive conduct |
| **Consumer Protection** | ACL matters, misleading conduct (s18), product liability |
| **Copyright** | Copyright infringement, moral rights (use G-IP for newer filings) |
| **Corporations** | Directors' duties, oppression, winding up, ASIC actions |
| **Fair Work** | Employment disputes, unfair dismissal, adverse action, enterprise agreements |
| **Human Rights** | Discrimination, disability, racial vilification complaints |
| **Industrial** | Union disputes, industrial action, right of entry |
| **Intellectual Property** | Patents, trade marks, designs, circuit layouts |
| **Migration** | Visa appeals, protection claims, judicial review of migration decisions |
| **Miscellaneous** | Catch-all for matters not fitting other categories |
| **Native Title** | Native title claims and determinations |
| **Taxation** | ATO disputes, tax appeals |

## Court Prefixes (File Numbers)

| Prefix | Court / Registry |
|---|---|
| NSD | New South Wales District (FCA/NSW) |
| VID | Victoria District (FCA/Vic) |
| QUD | Queensland District (FCA/Qld) |
| SAD | South Australia District (FCA/SA) |
| WAD | Western Australia District (FCA/WA) |
| TAD | Tasmania District (FCA/Tas) |
| ACD | ACT District (FCA/ACT) |
| NTD | Northern Territory District (FCA/NT) |
| SYG | Sydney (FCFCOA) |
| MLG | Melbourne (FCFCOA) |
| BRG | Brisbane (FCFCOA) |
| ADG | Adelaide (FCFCOA) |
| PEG | Perth (FCFCOA) |

## Polite Usage Rules

- **Minimum 2 seconds between requests.** The script enforces this.
- **Don't hammer the server.** Government infrastructure, not a CDN.
- **If you get an error, wait 30 seconds before retrying.**
- **Don't scrape all results.** Use filters to narrow searches.
- **Partial name search is more expensive server-side.** Only use when needed.

## Reference

- Commonwealth Courts Portal: https://www.comcourts.gov.au/public/esearch
- AustLII (judgments): https://www.austlii.edu.au
- Utility: `/Users/max/Documents/Code/utilities/scripts/comcourts-search`
- Helper doc: `/Users/max/Documents/Code/utilities/docs/comcourts-search-helper.md`
