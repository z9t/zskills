# Anna's Archive MCP Binary — Quick Reference

## Binary Location
`~/.hermes/skills/annas-archive/annas-mcp-mac-arm64` — native ARM64 macOS binary for Anna's Archive book search and download.

## Setup
1. `cd ~/.hermes/skills/annas-archive` (binary reads .env from CWD)
2. Create `.env` with:
   - `ANNAS_SECRET_KEY=...` (from seek profile's .env)
   - `ANNAS_DOWNLOAD_PATH=~/Know/Books`
   - `ANNAS_BASE_URL=annas-archive.gl` (check wiki for current domain)

## Usage
```bash
# Search
./annas-mcp-mac-arm64 book-search "residential battery storage solar energy"

# Download by MD5 hash
./annas-mcp-mac-arm64 book-download "ba114e3cb157..." "Book_Title.pdf"

# Direct download (fallback when MCP fails)
curl -sL -H "User-Agent: Mozilla/5.0" \
  "https://annas-archive.gl/md5/{hash}" -o "Book.pdf"
```

## Current Domains
Anna's Archive rotates domains. Current as of May 2026:
- annas-archive.gl (primary)
- annas-archive.gd
- annas-archive.pk
Check `https://en.wikipedia.org/wiki/Anna%27s_Archive` for current list.

## Rate Limits
- 2 downloads then 60s sleep to avoid 429 errors
- 429s persist for 5+ minutes — do NOT hammer
- Slow download option is free and reliable

## Output
Downloads go to `ANNAS_DOWNLOAD_PATH`, not CWD. Check there after downloading.
The binary writes Go stack traces to stderr on failure — these are noisy but harmless.
