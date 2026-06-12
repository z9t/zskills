---
name: annas-archive
description: Search and download books, papers, and articles from Anna's Archive — the largest shadow library search engine. Use when Max or minim needs to find books, academic texts, or reference material.
---

# Anna's Archive — Book & Paper Search

## When to use
- Finding books, textbooks, academic texts, reference material
- Locating specific ISBNs or DOIs
- Building reference libraries for projects
- Max says "find me a copy of X book" or "see if this exists"

## Primary method: local MCP binary

The preferred approach uses `annas-mcp-mac-arm64`:

```bash
cd ~/.hermes/skills/annas-archive
./annas-mcp-mac-arm64 book-search "search terms here"
./annas-mcp-mac-arm64 book-download "<md5_hash>" "output_filename.pdf"
```

**Requires** the `.env` file in the same directory with:
- `ANNAS_SECRET_KEY` — the API key
- `ANNAS_BASE_URL` — current domain (annas-archive.gl as of May 2026)
- `ANNAS_DOWNLOAD_PATH` — where downloads go (e.g. `/Users/max/Know/Books`)

**Pitfall:** You MUST `cd` into the skills dir first. The binary reads `.env` from its working directory, not its binary path. The `.env` file must be at `~/.hermes/skills/annas-archive/.env` and contain ANNAS_SECRET_KEY, ANNAS_BASE_URL, and ANNAS_DOWNLOAD_PATH.

**Pitfall:** The `book-download` subcommand accepts MD5 hash as first arg, filename as second. If downloads fail silently, check `ANNAS_DOWNLOAD_PATH` — files go there, not the current directory. Downloaded files often end up in `~/Know/Books/`.

**Pitfall:** Between searches, sleep at least 2 seconds to avoid 429 rate limits. For bulk downloads, 2 books then 60s sleep.

## Fallback: Direct curl downloads

If the binary fails (parameter errors, rate limiting), download directly from MD5 URLs:

```bash
curl -sL --connect-timeout 15 -H "User-Agent: Mozilla/5.0" \
  "https://annas-archive.gl/md5/<md5_hash>" \
  -o output.pdf
```

Check the downloaded file — if it's HTML (starts with `<html`) rather than PDF/EPUB, the hash was wrong or the domain is blocking. Wait and retry.

## Current domains (May 2026)

Active: annas-archive.gl, annas-archive.gd, annas-archive.pk
Check Wikipedia for current list: `https://en.wikipedia.org/wiki/Anna%27s_Archive`

## Rate limits
- Slow downloads: throttled but free
- Space requests at least 3 seconds apart
- 429s can persist for 5+ minutes — do NOT hammer
- After 2 downloads, sleep 60s if doing bulk

## Workaround: EPUB → PDF conversion

When PDF download fails but EPUB works (see annas-archive-workaround skill):
```bash
ebook-convert book.epub book.pdf
```

## File format preferences
- PDF: preferred for papers and formatted books
- EPUB: preferred for e-reader books, convertible to PDF

## Organisation
Save downloads to project-appropriate locations:
- Reference books → `~/know/` or project folder
- Papers → `~/know/max_knowall/AI_Research/Papers/`
- Design references → project-specific assets folder
