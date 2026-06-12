# Commonwealth Courts Portal — Search Reference

## Utility

`/Users/max/Code/vibelaw/scripts/comcourts-search`

Searches the Commonwealth Courts Portal (comcourts.gov.au) for federal court
filing records. Returns structured JSON. No API key required.

## Quick Usage

```bash
# Party name search (exact)
comcourts-search --name "Denuto" --json

# Partial name match
comcourts-search --name "Denuto" --partial --json

# By file number
comcourts-search --file-number "NSD615/2020" --json

# Open cases only, Fair Work, NSW registry
comcourts-search --name "Denuto" --partial --court federal --status open \
  --type "Fair Work" --registry "NSW" --json

# List available filters
comcourts-search --list-courts
comcourts-search --list-types
comcourts-search --list-registries
```

## Output Shape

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

## Covers

- Federal Court of Australia (FCA)
- Federal Circuit and Family Court of Australia (FCFCOA)
- Federal Magistrates Court (FMC — historical)

## Does NOT Cover

- High Court of Australia (use AustLII)
- State Supreme/District/Magistrates courts
- Judgment text (use AustLII for that)

## Court Prefixes

NSD (NSW), VID (Vic), QUD (Qld), SAD (SA), WAD (WA), TAD (Tas),
ACD (ACT), NTD (NT), SYG (Sydney FCFCOA), MLG (Melbourne FCFCOA),
BRG (Brisbane FCFCOA), ADG (Adelaide FCFCOA), PEG (Perth FCFCOA)

## When to Use vs AustLII

| Question | Use |
|---|---|
| "Does this company have federal court cases?" | comcourts-search |
| "What did the court decide?" | AustLII |
| "Is this case still ongoing?" | comcourts-search (status field) |
| "I need the full judgment text" | AustLII |

## Rate Limits

Government server — minimum 2 seconds between requests. Don't hammer.
