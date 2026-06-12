---
name: company-lookup
description: >
  Australian company lookup — combines ABN search (ABR public register) with
  ASIC register links for entity details, name, type, status, GST, location,
  and ACN. Use when user needs to look up a company, validate a business, or
  check registration details. NOTE: director and officeholder details require
  a paid ASIC search — the free tier shows company registration data only.
  Use when user says "company lookup", "check this company", "ASIC search",
  "company details", "look up ACN", "who owns this business".
argument-hint: "[company name, ABN, or ACN — e.g., 'Commonwealth Bank', '48 123 123 124', '123 456 789']"
---

# Company Lookup — ABN + ASIC

## Purpose

Look up an Australian company using the public registers. Combines ABN lookup
(ABR — entity name, type, status, GST, location) with links to ASIC's register
for deeper company details. Returns everything available in the free tier.

**What's free:** Entity name, ABN/ACN, status, entity type, GST registration,
business location, and registration dates.

**What requires payment:** Director names, shareholders, officeholders, full
company extracts, and document searches. ASIC charges $9-17 per search.

## How to Use

### Look Up by Company Name

```bash
python3 ~/Code/vibelaw/scripts/abn-lookup.py --name "Commonwealth Bank"
```

Returns: list of matching entities with ABN, status, and location.

Then look up the right one by ABN:

```bash
python3 ~/Code/vibelaw/scripts/abn-lookup.py 48123123124
```

Returns: full entity details — entity name, type, GST status, location.

### Look Up by ABN or ACN

```bash
python3 ~/Code/vibelaw/scripts/abn-lookup.py 48 123 123 124
python3 ~/Code/vibelaw/scripts/abn-lookup.py --json 48123123124
```

An ACN (9 digits) can be converted to an ABN: prepend the ACN with the
correct check digits, or just search the ACN on the ABR — the ABN format
incorporates the ACN for companies.

### ASIC Connect (Free — Browser Required)

For company registration date, registered office address, and document
availability, use ASIC Connect in a browser:

https://connectonline.asic.gov.au → "Search ASIC Registers" → "Organisation & Business Names"

This requires a human in the browser (reCAPTCHA). It cannot be automated.

### ASIC Paid Search (Director Details)

For director names, shareholders, and company extracts:

https://connectonline.asic.gov.au → "Search ASIC Registers" → Purchase company extract

**Cost (2024):**
- Current company extract: $17
- Historical company extract: $20
- Personal name search (directorships): $9
- Document image (e.g., annual return): $19

## What Each Register Tells You

| Information | ABR (Free) | ASIC Connect (Free) | ASIC Paid |
|---|---|---|---|
| Entity name | ✅ | ✅ | ✅ |
| ABN | ✅ | — | — |
| ACN | ✅ (via ABN) | ✅ | ✅ |
| Entity type | ✅ | ✅ | ✅ |
| Status (Active/Cancelled) | ✅ | ✅ | ✅ |
| GST registration | ✅ | — | — |
| Business location | ✅ (state + postcode) | — | ✅ (full address) |
| Registration date | — | ✅ | ✅ |
| Registered office | — | ✅ | ✅ |
| **Director names** | — | — | ✅ ($17) |
| **Shareholders** | — | — | ✅ ($17) |
| **Officeholders** | — | — | ✅ ($17) |
| Company documents | — | — | ✅ ($19+) |
| Trading names (pre-2012) | ✅ (historical) | — | — |
| Business names (current) | — | ✅ | — |

## Integration with VibeLaw Skills

This skill is referenced by:
- `vibelaw-customize` — validates ABN/ACN during configuration
- `nda-review` — verifies counterparty is a real entity
- `contract-review` — checks entity type (company vs sole trader — different counterparty risk)
- `entity-compliance` — cross-references ASIC data for compliance checks

## Example Workflow

```
User: "Check out this company — ACN 123 456 789"

1. Look up ACN → ABN (company ABN incorporates ACN)
2. abn-lookup.py → entity name, type, GST, location
3. Confirm: Pty Ltd, Active, GST registered, NSW 2000
4. For director names: "ASIC charges $17 for a company extract.
   Would you like the link to ASIC Connect, or should I note this
   as 'director details not verified'?"
```

## Reference

- ABN Lookup script: `~/Code/vibelaw/scripts/abn-lookup.py`
- ABR public register: https://abr.business.gov.au
- ASIC Connect (free search): https://connectonline.asic.gov.au
- ASIC company search guide: https://asic.gov.au/online-services/search-asic-registers/
- ASIC fee schedule: https://asic.gov.au/online-services/search-asic-registers/asics-registers-fees/
- ABN to ACN conversion: For companies, ABN = "XX" + ACN (with some check digit maths)
