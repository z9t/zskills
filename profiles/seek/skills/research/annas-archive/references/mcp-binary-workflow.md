# Anna's Archive MCP Binary Workflow

The native ARM64 binary at `~/.hermes/skills/annas-archive/annas-mcp-mac-arm64` is the primary method for searching and downloading from Anna's Archive. It is faster and more reliable than web scraping.

## Setup

The binary requires a `.env` file in its **own directory** (not the profile's .env):

```
~/.hermes/skills/annas-archive/.env:
  ANNAS_SECRET_KEY=***
  ANNAS_DOWNLOAD_PATH=/Users/max/Know/Books
  ANNAS_BASE_URL=annas-archive.gl
```

## Usage

**Must `cd` to the binary's directory** before running — it reads `.env` relative to CWD:

```bash
cd ~/.hermes/skills/annas-archive
./annas-mcp-mac-arm64 book-search "search terms"
```

## Commands

- `book-search "<query>"` — returns title, author, MD5 hash, size, format, URL
- `book-download "<md5>" "<filename>"` — downloads to ANNAS_DOWNLOAD_PATH

## Direct MD5 Download

If the binary fails, direct curl from MD5 URL works:

```bash
curl -sL -H "User-Agent: Mozilla/5.0" \
  "https://annas-archive.gl/md5/<hash>" -o output.pdf
```

## Current Domains

Anna's Archive domains rotate. Check https://en.wikipedia.org/wiki/Anna%27s_Archive for current:
- annas-archive.gl
- annas-archive.gd  
- annas-archive.pk

## Workaround

When PDF download returns HTML error page, try EPUB format instead.
See `annas-archive-workaround` skill (in `.archive/`).

## Rate Limits

- 2 downloads then 60s sleep
- 429 errors persist 5+ minutes — do not hammer
- The MCP binary handles rate limiting internally
