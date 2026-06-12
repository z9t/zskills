# Direct Curl Download — When MCP Binary Fails

The `annas-mcp-mac-arm64` binary is the preferred method, but `book-download`
sometimes fails with parameter errors even with correct MD5 hashes. In these
cases, direct curl downloads work:

```bash
curl -sL --connect-timeout 15 -H "User-Agent: Mozilla/5.0" \
  "https://annas-archive.gl/md5/<md5_hash>" \
  -o output_filename.pdf
```

Check result:
- PDF: starts with `%PDF` — success
- EPUB: binary format, larger than 10KB — success
- HTML: starts with `<html` — failed, try different domain or wait
- Small file (<5KB): likely an error page, try again

## Workflow

1. Search with MCP binary: `./annas-mcp-mac-arm64 book-search "query"`
2. Grab MD5 hash from search results
3. If `book-download` fails with parameter error: use curl with the MD5 hash
4. Verify download quality (file size > 5KB, correct format)

## Rate Limiting

Same limits apply: 2 downloads then 60s sleep. 429s persist 5+ minutes.

## When Binary Download Fails

The binary's `book-download` shows parameter help text even with valid arguments.
This is a known issue. The workaround is DIRECT CURL — same MD5 URL, more
reliable. Downloaded files go to `ANNAS_DOWNLOAD_PATH` (~/Know/Books) when
using the binary, or to current directory with direct curl.

## Current Working Domains (31 May 2026)

Active: annas-archive.gl
Check Wikipedia for updates: https://en.wikipedia.org/wiki/Anna%27s_Archive
