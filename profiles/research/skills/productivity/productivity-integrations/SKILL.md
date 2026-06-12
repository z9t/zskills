---
name: productivity-integrations
description: "Use when operating productivity SaaS and document workflows from Hermes: Airtable, Google Workspace, Notion, maps/location data, PDFs/OCR, PowerPoint decks, and Teams meeting pipelines."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [productivity, airtable, google-workspace, notion, maps, pdf, powerpoint, teams]
    related_skills: []
---

# Productivity Integrations

## Overview

Use this umbrella for productivity systems and document workflows: Airtable records, Google Workspace, Notion pages/databases, OpenStreetMap-style location intelligence, PDF/OCR extraction and edits, PowerPoint decks, and Microsoft Teams meeting pipeline operations.

## When to Use

- User asks to read/write Airtable, Notion, Google Drive/Docs/Sheets/Gmail/Calendar, or similar SaaS objects.
- User asks for map lookup, geocoding, nearby places, routes, or timezone by location.
- User asks to extract, OCR, edit, split, merge, or summarize PDFs/documents.
- User asks to create/read/edit PowerPoint decks.
- User asks about Teams transcripts, recordings, summaries, action items, or Graph subscriptions.

## Safety and Auth

- Prefer existing CLI/API auth state; do not ask users to paste secrets into chat.
- For external writes or sends, confirm recipient/scope/content when ambiguous.
- Return stable IDs/URLs after side effects.
- For documents, preserve originals and write edited copies unless the user explicitly asks to overwrite.

## Airtable

Use REST API via `curl` and a Personal Access Token with least scopes.

```bash
curl -H "Authorization: Bearer $AIRTABLE_TOKEN" https://api.airtable.com/v0/meta/bases
curl -H "Authorization: Bearer $AIRTABLE_TOKEN" "https://api.airtable.com/v0/$BASE_ID/$TABLE?maxRecords=10"
```

Use formula filters carefully and URL-encode them.

## Google Workspace

Use the configured Google CLI/API path for Gmail, Calendar, Drive, Docs, Sheets, and Contacts. Verify target account and file IDs before writing or sharing.

## Notion

Prefer `ntn` CLI when installed; fall back to direct API calls.

```bash
ntn search "query"
ntn page get <page-id>
```

Remember that Notion integrations only see pages/databases explicitly shared with the integration.

## Maps and Location Intelligence

Use open data sources where possible: Nominatim/OSM for geocoding, Overpass for POIs, OSRM for routes. Include coordinates and data-source caveats.

## PDFs, OCR, and Documents

Decision tree:

1. If there is a URL, try `web_extract` first.
2. For text PDFs, use PyMuPDF or equivalent extraction.
3. For scanned PDFs, use marker/OCR.
4. For `.pptx`, use PowerPoint-specific tooling.
5. For PDF edits, use `nano-pdf` when natural-language page edits are appropriate.

## PowerPoint

Use `python-pptx` and package-safe helpers for deck creation/reading/editing. Always preserve templates, layouts, notes, and media where relevant. Verify generated decks by opening or parsing them.

## Teams Meeting Pipeline

Use `hermes teams-pipeline` subcommands for Teams transcript/recording/action-item workflows. Watch Graph subscription expiry; subscriptions often need renewal within 72 hours.

## Common Pitfalls

1. **Confusing read and write scopes.** Check auth and permissions before API calls.
2. **Overwriting source documents.** Create edited copies by default.
3. **Trusting OCR blindly.** Spot-check low-confidence or layout-heavy pages.
4. **Using maps data without caveats.** OSM/Overpass coverage varies by area.
5. **Forgetting Teams subscription expiry.** Check status before relying on webhooks.

## Verification Checklist

- [ ] Target account/workspace/base/page/file identified.
- [ ] Auth and permissions checked.
- [ ] Writes returned IDs/URLs and were read back where possible.
- [ ] Documents were preserved or backed up.
- [ ] Time-sensitive pipeline/subscription state was verified.
