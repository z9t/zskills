---
name: productivity-integrations
description: "Class-level productivity integrations: email, docs, sheets, slides, databases, maps, PDFs/OCR, Notion, Obsidian, and meeting pipelines."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [productivity, google-workspace, airtable, notion, obsidian, pdf, ocr, maps, email, meetings]
---

# Productivity Integrations

Use this umbrella for operational productivity tasks across SaaS and local document systems: Airtable, Google Workspace, Notion, Obsidian, Maps/geocoding/routing, PDF editing/extraction, OCR, PowerPoint, email, and Teams meeting summary pipelines.

## General pattern

1. Resolve account/project/vault/database/file IDs before writing.
2. Prefer official CLIs/APIs and read back after mutations.
3. For sending/sharing/publishing, verify the target and summarize the side effect.
4. Never expose secrets or private document content beyond what the user requested.

## Databases and workspaces

- Airtable: use REST for records CRUD, filters, and upserts; preserve field names/types.
- Notion: use the Notion API/CLI for pages and databases; map markdown carefully to blocks.
- Google Workspace: use Gmail/Calendar/Drive/Docs/Sheets tools; fetch IDs and permissions before edits.

## Local and personal knowledge bases

- Obsidian: search before creating duplicates; preserve backlinks, frontmatter, and vault conventions.
- Email: use the mail CLI for IMAP/SMTP search/send flows; resolve recipients before sending.

## Documents and presentations

- PDFs/OCR: extract text with OCR/PDF tools; for typo/title edits, write a new PDF and validate rendered text when possible.
- PowerPoint: create/read/edit decks with templates, slide notes, and image assets; verify slide count and content.

## Location and route data

Use maps/geocoding/routing tools for coordinates, POIs, routes, and timezones. Report source, confidence, route assumptions, and units.

## Meeting pipelines

For Teams meeting summaries, run the configured pipeline, verify transcript/source availability, and return summary files/links.
