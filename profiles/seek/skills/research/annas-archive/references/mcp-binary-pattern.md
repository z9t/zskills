# Anna's Archive MCP Binary — Direct Download Pattern

When the web interface is blocked (Cloudflare, rate limits), use the native ARM64 MCP binary.

## Binary location
`~/.hermes/skills/annas-archive/annas-mcp-mac-arm64`

## Setup
1. `cd ~/.hermes/skills/annas-archive` (binary reads .env relative to CWD)
2. Ensure `.env` has: `ANNAS_SECRET_KEY`, `ANNAS_DOWNLOAD_PATH`, `ANNAS_BASE_URL`
3. Current base URL: `annas-archive.gl` (may change — check Anna's wiki for current domain)

## Usage

### Search
```bash
./annas-mcp-mac-arm64 book-search "query terms"
```

### Download by MD5
```bash
./annas-mcp-mac-arm64 book-download "md5hash" "output-filename.pdf"
```

### Direct MD5 URL (fallback if binary fails)
```bash
curl -sL -H "User-Agent: Mozilla/5.0" "https://annas-archive.gl/md5/HASH" -o output.pdf
```

## Rate limits
- 2 downloads then 60s sleep to avoid 429s
- 429s persist for 5+ minutes — do not hammer
- Download path: configured via ANNAS_DOWNLOAD_PATH env var (defaults to ~/Know/Books)

## Session 30 May 2026
Used to download 17 books for Dr Tim across energy, solar, monitoring, automation topics.
Binary downloaded directly to user's machine (not macdaddy) then SCP'd over.
