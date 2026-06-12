---
name: legal-search-au
description: >
  Australian legal search directory — programmatic and browser sources for
  case law, legislation, and court records. Federal + Victorian focus.
  Documents what works programmatically vs what needs a browser.
argument-hint: "[case name, legislation title, or 'sources' to list all]"
---

# Australian Legal Search — Source Directory

## Programmatic (CLI) — Works Without Browser

### Commonwealth Courts Portal
```bash
legal-search comcourts --name "Dennis"
comcourts-search --name "Dennis" --partial --json
```
Federal court filing registry. Search by party name or file number.
See `federal-law-search-au` skill for full docs.

### LawCite Citator
```bash
legal-search lawcite "[2009] HCA 14"
```
Free citator — check if a case is still good law. Limited programmatic access.
URL format: `https://www.austlii.edu.au/cgi-bin/LawCite?cit=[2009]+HCA+14`

## Browser-Only — Cloudflare / React SPAs

These sites require JavaScript. Navigate to them manually:

| Source | URL | Notes |
|---|---|---|
| AustLII | https://www.austlii.edu.au/ | Free case law + legislation. Cloudflare-protected. |
| AustLII Advanced Search | https://www.austlii.edu.au/advanced_search.shtml | Boolean search, date filters |
| BarNet Jade | https://jade.io/ | Free case law, noting-up, advanced search |
| OpenLaw Australia | https://openlaw.com.au/ | Free case law, clean interface |
| Victorian Legislation | https://www.legislation.vic.gov.au/ | Official Vic acts and statutory rules |

## Victorian Courts — AustLII Direct Links

| Court | AustLII URL |
|---|---|
| Supreme Court (VSC) | https://www.austlii.edu.au/cgi-bin/viewtoc/au/cases/vic/VSC/ |
| Court of Appeal (VSCA) | https://www.austlii.edu.au/cgi-bin/viewtoc/au/cases/vic/VSCA/ |
| County Court (VCC) | https://www.austlii.edu.au/cgi-bin/viewtoc/au/cases/vic/VCC/ |
| VCAT | https://www.austlii.edu.au/cgi-bin/viewtoc/au/cases/vic/VCAT/ |
| Vic Consolidated Acts | https://www.austlii.edu.au/cgi-bin/viewtoc/au/legis/vic/consol_act/ |

## Search Workflow

1. **Federal court filings** → `comcourts-search` (programmatic)
2. **Case law** → AustLII Advanced Search (browser)
3. **Legislation** → AustLII or legislation.vic.gov.au (browser)
4. **Noting-up** → Jade (browser) or LawCite
5. **Recent decisions not on AustLII** → court's own website

## Why Programmatic Access Is Limited

- AustLII: Cloudflare bot protection (since ~2024)
- Jade: React SPA with internal API (no public endpoint)
- OpenLaw: React SPA
- Victorian legislation: React SPA

Only the Commonwealth Courts Portal and LawCite remain programmatically
accessible without browser automation.

## Utility

`~/Code/vibelaw/scripts/legal-search`
