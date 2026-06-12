# Direct MD5 Download — Reliable Fallback

## When to use

When the MCP binary's `book-download` subcommand fails (parameter errors, silent failures,
wrong download paths), use direct curl downloads from MD5 hashes.

## Pattern

```bash
curl -sL --connect-timeout 15 -H "User-Agent: Mozilla/5.0" \
  "https://annas-archive.gl/md5/<md5_hash>" \
  -o output_filename.pdf
```

## Why this works better

- The binary's `book-download` subcommand showed parameter help text instead of downloading
- Files went to ANNAS_DOWNLOAD_PATH (often ~/Know/Books) rather than current directory
- Direct curl gives explicit control over output location
- Can verify file type immediately (PDF starts with %PDF, EPUB is ZIP)

## Verification

After download, check the file isn't HTML:
```bash
head -c 5 output.pdf  # Should be %PDF- not <html
```

If HTML, the hash was wrong or the domain is blocking. Wait 60s and retry.

## Rate Limiting

Same rules as the binary: 2 downloads then 60s sleep. 429s persist 5+ minutes.

## Bulk Download Script Pattern

```bash
md5s=(
  "hash1|filename1.pdf"
  "hash2|filename2.epub"
)
for entry in "${md5s[@]}"; do
  hash="${entry%%|*}"
  name="${entry##*|}"
  curl -sL --connect-timeout 15 -H "User-Agent: Mozilla/5.0" \
    "https://annas-archive.gl/md5/${hash}" -o "$name"
  echo "$name: $(wc -c < "$name")B"
done
```
