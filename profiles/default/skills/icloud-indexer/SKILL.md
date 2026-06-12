---
name: icloud-indexer
description: Index and query Apple Notes and iCloud Drive files for knowledge graph organization
triggers:
  - "index icloud"
  - "search notes"
  - "search icloud files"
---

# iCloud Indexer Skill

Index Apple Notes and iCloud Drive files to create a searchable knowledge graph.

## Google Drive Integration

Google Workspace is now integrated via OAuth2. Auth status: `~/.hermes/google_token.json`

**Key findings from comparison:**
- iCloud "Google Drive/" subfolder: 61 files (Google-native docs/sheets synced locally)
- Live Google Drive: 500 files (mostly music videos — jazz/soul/funk MP4s)
- Overlap: The 61 Google-native files in iCloud are NOT in the first 500 Drive API results (they use Drive API search which prioritizes recent files — the Drive appears dominated by a ~500-title music video archive)
- Total unique content: ~4,580 units across both platforms

**API usage:**
```bash
GAPI="python /Users/max/.hermes/skills/productivity/google-workspace/scripts/google_api.py"
$GAPI drive search "" --max 500  # List Drive files
```

## Combined Index

All indexed data stored in:
- `~/.hermes/icloud-index/notes.json` - Apple Notes (1,239 notes)
- `~/.hermes/icloud-index/files.json` - iCloud Drive files (4,080 files)
- `~/.hermes/icloud-index/google-drive-live.json` - Live Google Drive (500 files)
- `~/.hermes/icloud-index/combined-index.json` - Combined index with sync relationships
- `~/.hermes/icloud-index/unified-files.json` - Deduplicated unified file list (4,580 files)
- `~/.hermes/icloud-index/knowledge-graph.json` - Unified knowledge graph (47 nodes)

## Usage

### Re-index iCloud data
```bash
python3 ~/.hermes/scripts/icloud-indexer.py
```

### Search Notes
Search the notes JSON directly:
```bash
grep -i "keyword" ~/.hermes/icloud-index/notes.json
```

Or use Python:
```python
import json
import os
with open(os.path.expanduser("~/.hermes/icloud-index/notes.json")) as f:
    notes = json.load(f)
    for note in notes:
        if "search_term" in note["title"].lower():
            print(f"{note['folder']}: {note['title']}")
```

### Search Files
```bash
grep -i "keyword" ~/.hermes/icloud-index/files.json
```

## Index Statistics

- **Notes**: 1,239 across 19 folders
- **iCloud Drive**: 4,080 files across 96 directories (~134 GB scanned)
- **Total iCloud Size**: 134.14 GB

### Top iCloud Drive Folders
1. Footage: 243.31 GB (693 items)
2. Visuals: 83.64 GB (2,449 items)
3. W Final Render: 46.95 GB (7,123 items)
4. MAC_BACKUP-18.10.2020: 43.62 GB (56,139 items)
5. SavoyFloorplan3d: 35.98 GB (1,310 items)
6. Audiobooks: 18.57 GB (611 items)
7. Coding: 10.38 GB (40,073 items)
8. Cybersecurity Books: 6.69 GB (901 items)
9. DownloadsFolderiMac: 6.32 GB (556 items)
10. Google Drive: 6.19 GB (809 items)

### Key Indexed Subfolders
- **Coding**: Python, security tools, scrapers, proxies
- **data**: Google Calendar scripts, scraping, census data
- **apex_local_mw**: Bulk data, blocklists, client links
- **Visuals**: Videos, loops, stock footage
- **Footage**: GoPro, drone content, events
- **Audiobooks**: Sapiens, Alan Watts, history books
- **stable-diffusion-webui**: AI image generation
- **Google Drive**: Sheets, docs from work
- **WealthofNations**: AV equipment (Roland, Allen & Heath)
- **DisplaysweetPDF 2022-23**: Work documents
- **Forms**: Legal forms, Jobkeeper, permits

### Top Note Folders
1. Notes: 775 notes
2. MH: 115 notes
3. Ideas: 75 notes
4. Technical: 52 notes
5. Venues: 42 notes

## Notes Folders

Apple Notes contain:
- Coding, Contacts, Events, Gigs, Green thumb, Health, Home Automation
- ID Docs, Ideas, Internet Visualisation Collective, MH, Notes
- Personal, Red Key, Sec, Tasks, Technical, Travel, Venues

## iCloud Drive Structure

For recovery checks of iCloud Drive Documents / Mobile Documents, use `references/mobiledocs-recovery.md`. It covers exact paths, allocated vs apparent size, dataless placeholders, and deep read-only completeness probes.

For salvage/recovery to an attached disk when files are `compressed,dataless`, use `references/icloud-dataless-salvage.md` and the reusable helpers `scripts/icloud_dataless_salvage.py` and `scripts/icloud_chunked_remote_salvage.py`. Prefer priority-root, resident-file, chunked/idempotent passes over one huge `rsync`/tar stream. When the best iCloud cache is on one Mac but the destination drive is attached to another, use the chunked remote helper rather than hand-rolled tar loops. For a concrete time-critical Mac wipe / external-HDD recovery pattern, see `references/m2-documents-hdd-salvage-2026-05.md`.

Key directories:
- 101 breaks_2.0 - Event content
- Alfred Workflows - macOS automation
- Audiobooks
- Coding - Python/scripts
- Cybersecurity Books
- DisplaysweetPDF 2022-23 - Work documents
- Google Drive
- New DL's - Downloads
- Visuals - Media files
- WealthofNations

## Re-indexing

To update the index after new notes are added:
```bash
python3 ~/.hermes/icloud-indexer.py
```

This will:
1. Fetch latest Apple Notes via memo CLI
2. Scan iCloud Drive for new/modified files
3. Rebuild the knowledge graph
4. Update last-update.txt timestamp
