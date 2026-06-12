# Anna's Archive MCP Binary — Usage Pattern

## Location

`~/.hermes/skills/annas-archive/annas-mcp-mac-arm64` — native ARM64 macOS binary.

## Setup

Config lives at `~/.hermes/skills/annas-archive/.env`:
```
ANNAS_SECRET_KEY=9JDUT7...
ANNAS_DOWNLOAD_PATH=/Users/max/Know/Books
ANNAS_BASE_URL=annas-archive.gl
```

Must `cd` to the skill directory before running (binary reads `.env` from PWD).

## Usage

```bash
cd ~/.hermes/skills/annas-archive

# Search
./annas-mcp-mac-arm64 book-search "residential battery storage solar economics"

# Download by MD5 hash
./annas-mcp-mac-arm64 book-download "<md5_hash>" "Output_Title.pdf"

# Or direct MD5 URL download (works when binary fails)
curl -sL "https://annas-archive.gl/md5/<hash>" -o output.pdf
```

## Current Domains

Anna's domains rotate. Check Wikipedia for current:
- `annas-archive.gl` (primary)
- `annas-archive.gd` (fallback)
- `annas-archive.pk` (secondary)

## Rate Limiting

- 2 downloads then 60s sleep
- 429s persist for 5+ minutes
- Counter at `~/.config/z9t/annas_downloads.json`

## Pitfalls

- Binary must be run from its directory (reads .env relative)
- MD5 downloads more reliable than search-based downloads
- EPUB format often works when PDF fails
- Direct curl downloads sometimes work when the binary fails
