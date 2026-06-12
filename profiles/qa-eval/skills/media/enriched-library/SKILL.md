---
name: enriched-library
description: Build and maintain enriched personal media libraries for Mac Mini and other Hermes machines, combining local file indexes with music, film, video, book, Wikipedia, Wikidata, MusicBrainz, Discogs, TMDb, OpenLibrary, and user-note metadata. Use when creating richer library databases, running downtime enrichment jobs, preparing TV/media-machine displays, or connecting content files to stories, credits, sources, and related works.
version: 1.0.0
metadata:
  hermes:
    tags: [media, enrichment, library, mac-mini, music, video, books, wikipedia, wikidata, sqlite, cron]
---

# Enriched Library

Use this skill when the user wants Hermes to turn a plain file index into a richer personal library: music with artist/album stories, films with posters and context, books with metadata and recommendations, or cross-library links between things the user owns.

Start with the Mac Mini media library, but keep the format portable across Hermes machines.

## Core Idea

The `.index/` folder answers "what files exist?".

The enriched library answers:

- What work is this file?
- Who made it?
- What public IDs and pages identify it?
- What stories, credits, tags, and related owned items make it interesting?
- Is the file local, cloud-only, missing, or just remote metadata?

Never overwrite factual metadata with model guesses. Store guesses as proposals with provenance and confidence.

## Recommended Layout

For the Mac Mini media root:

```text
MediaRoot/
  .index/
    library.sqlite
    scans/
      2026-04-25-z9t-macmini-files.jsonl
      2026-04-25-z9t-macmini-enrichment.jsonl
    exports/
      summary.md
      now-playing.json
      music.csv
      video.csv
      books.csv
      enrichment-queue.csv
      cloud-only.csv
    INDEX_ROOT.json
```

Use SQLite as the source of truth. Use JSONL as append-only evidence. Use Markdown, CSV, and compact JSON only as exports.

For schema details, read `references/sqlite-schema.sql` when creating or migrating the database.

## Library Format

Prefer one SQLite database per library root:

```text
.index/library.sqlite
```

Use these concepts:

- `files`: observed file paths, size, hashes, cloud availability, codecs, durations.
- `works`: the canonical creative work: album, recording, film, episode, book, video clip, audiobook, podcast, etc.
- `creators`: people/groups/companies.
- `work_creators`: relationship table: artist, author, director, producer, composer, actor, engineer.
- `identifiers`: external IDs and URLs: Wikidata, Wikipedia, MusicBrainz, Discogs, TMDb, IMDb, OpenLibrary, ISBN.
- `enrichments`: facts, summaries, story cards, source URLs, confidence, and verification status.
- `relations`: links between works, creators, events, scenes, movements, and owned items.
- `queue`: downtime tasks waiting to run.

For books, keep existing `library.json` and `futurereads.json` meaningful. Mirror them into SQLite rather than replacing them.

## Work Types

Use conservative `work_type` values:

```text
music_album
music_track
music_artist
film
tv_series
tv_episode
personal_video
creative_clip
book
audiobook
podcast_episode
unknown
```

For entertainment video on the Mac Mini, prefer `film`, `tv_series`, or `tv_episode`.

For raw project material, use `creative_clip` or `personal_video`; do not enrich it as a commercial film unless there is clear evidence.

## Availability States

Every file should have an availability state:

```text
local
cloud_only
placeholder
missing
remote_metadata_only
unknown
```

Do not download cloud files just to enrich them. Index provider metadata first.

For local files, record:

- logical size
- physical size if available
- mtime
- fast fingerprint
- content hash when affordable

For cloud or offloaded files, record:

- provider
- remote path or provider ID
- known size/checksum from provider metadata if available
- whether downloading is required for hashing or playback

## Enrichment Sources

Use public, stable IDs before free text:

### Music

Preferred order:

1. Embedded tags via `ffprobe`, `mediainfo`, or tag libraries.
2. MusicBrainz for artist/release/recording identity.
3. Wikidata for stable relationships and cross-domain links.
4. Wikipedia for readable summaries and context.
5. Discogs for releases, labels, formats, and credits.
6. Last.fm/listen-history style sources only if user has configured them.

Store MusicBrainz IDs and Wikidata QIDs whenever found.

### Film and TV

Preferred order:

1. Filename/folder parse plus duration.
2. TMDb or IMDb-style metadata when configured.
3. Wikidata for stable IDs and relationships.
4. Wikipedia for readable background.
5. Local user tags and notes.

### Books

Use the existing Books system:

- `~/Documents/Books/library.json`
- `~/Documents/Books/futurereads.json`
- `~/.hermes/scripts/import-books-folder.py`
- `~/.hermes/scripts/reconcile-library-filenames.py`
- `~/.hermes/scripts/daily-enrich-and-sync.py`

Mirror book entries into SQLite and preserve the JSON files as the user-facing book catalog.

### User Notes

User-authored notes outrank public sources for personal taste, ownership, plans, and interpretation. Keep them separate from sourced facts.

## Provenance Rules

Every enrichment fact must include:

```text
work_id
kind              # summary, story_card, credit, tag, relation, external_link, recommendation
value
source_name
source_url
retrieved_at
model_used
confidence
verification_status  # unverified, source-backed, inferred, user-confirmed, rejected
```

Never present model synthesis as a source-backed fact. If an agent writes a story card from several sources, store it as `kind=story_card`, `verification_status=inferred`, and include source URLs.

## Downtime Queue

Hermes can run enrichment during quiet hours or whenever the Mac Mini is idle.

Suggested queue task types:

```text
identify_file
extract_embedded_tags
match_musicbrainz
match_wikidata
find_wikipedia
find_discogs
find_tmdb
find_openlibrary
write_story_card
find_related_owned_items
export_now_playing
human_review
```

Run cheap deterministic tasks first. Save expensive or quota-limited model work for records that already have stable IDs.

## Cron Pattern

On Mac Mini, use a cron or systemd user timer that:

1. Runs a lightweight file scan for the configured media root.
2. Imports new scan evidence into `.index/library.sqlite`.
3. Adds queue tasks for new or changed files.
4. Runs a small enrichment budget.
5. Exports `summary.md` and `now-playing.json`.

Do not run more than one writer against the same SQLite file. Use `.index/enrichment.lock`.

Good defaults:

```text
scan every 1-6 hours
enrich every night
max 50-200 records per run
pause if CPU, disk, or memory pressure is high
```

## Now Playing Export

For TV/media-machine displays, generate:

```text
.index/exports/now-playing.json
```

Shape:

```json
{
  "file": "",
  "work": {
    "title": "",
    "type": "",
    "year": "",
    "primary_creator": "",
    "cover_image": "",
    "wikipedia_url": "",
    "wikidata_id": ""
  },
  "display_cards": [
    {
      "title": "",
      "body": "",
      "source_urls": [],
      "confidence": 0.0
    }
  ],
  "related_owned_items": []
}
```

Keep display cards short enough to read across a room. Prefer 1-3 cards over a wall of text.

## Integration With Media Index

When this skill is used with `media-index`:

1. Let `media-index` handle inventory, hashes, file metadata, duplicates, and cloud status.
2. Let `enriched-library` map files to works, external IDs, stories, credits, and recommendations.
3. Store both in the same `.index/library.sqlite` when possible.
4. If an older media index lacks enrichment tables, migrate additively. Do not destroy existing scan data.

For a concrete MM beets/quarantine example, see `references/beets-mm-music-import.md`.

## Beets on MM

When importing the MM music tree:

1. Inspect the dupeduper report before removing anything. The duplicate set is large and mostly overlaps `MusicMp3` ↔ `Spotify`.
2. Use the active beets config explicitly: `-c ~/.config/beets/music/config.yaml`.
3. Use `/home/z9t/.local/bin/beet` in SSH sessions if `beet` is not on PATH.
4. Preview questionable trees with `--pretend` before importing.
5. Import quarantine subtrees one at a time instead of the whole quarantine root.
6. For loose or unknown items, prefer `--quiet-fallback=asis`; plain `-q` can skip unexpectedly.
7. Re-run `beet stats` after each batch to confirm the library is growing as expected.

## Integration With Books

Books already have a strong JSON catalog. Do not discard it.

Recommended flow:

1. Read `~/Documents/Books/library.json` as owned books.
2. Read `~/Documents/Books/futurereads.json` as wishlist/enrichment queue.
3. Mirror both into `.index/library.sqlite`.
4. Record file availability separately from book metadata.
5. Use OpenLibrary, Google Books, Wikipedia/Wikidata, Internet Archive, Gutenberg, and existing Hermes book scripts for enrichment.

## Safety

- Do not delete, move, or rename content automatically.
- Do not download cloud-only files unless the user explicitly asks.
- Do not scrape aggressively; cache results and respect rate limits.
- Do not store API keys in SQLite, JSONL, CSV, or Markdown exports.
- Do not merge two works just because names are similar.
- Do not overwrite user notes with public metadata.
- If unsure whether a file is entertainment media or creative/project media, mark it `unknown` and queue `human_review`.
- Be careful with quarantine/import workflows: preview first, then batch imports; avoid assuming `-q` will keep ambiguous material.

## Books Folder Import and Library Reconciliation

Scan ~/Documents/Books for files, build library.json, reconcile mismatched filenames using file size.

Scripts:
- ~/.hermes/scripts/import-books-folder.py: Scan and import new files.
- ~/.hermes/scripts/reconcile-library-filenames.py: Match library entries to disk files by size.

Workflow:
1. Run import to add untracked files.
2. Run reconcile to fix filename mismatches.

## Daily Book Cron

Daily 2AM AEST cron (ID: 4e55d3b9a2f1):
python3 ~/.hermes/scripts/daily-enrich-and-sync.py --enrich-limit 50 --download-limit 20

Enriches futurereads.json and library.json using OL, GB, Anna's, Wiki, IA.
Downloads 20/day from Anna's/IA/Gutenberg.

