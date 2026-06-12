# Batch Download Pattern — Anna's Archive (June 2026)

## Proven curl-based approach

For bulk downloads (10+ books), direct MD5 URL downloads are more reliable than the MCP binary:

```bash
# Download from MD5 hash directly
curl -sL --connect-timeout 15 -H "User-Agent: Mozilla/5.0" \
  "https://annas-archive.gl/md5/<md5_hash>" \
  -o output.pdf

# Verify it's a real PDF, not HTML redirect
file output.pdf  # should say "PDF document"
head -c 4 output.pdf  # should be "%PDF" not "<htm"
```

## Bulk download script pattern

```bash
downloads=(
  "ba114e3cb1578d14b701ac2aef52baec|Solar_Electricity_Handbook.pdf"
  "890b06cf9efb6dc72d4da31ed6e40320|Virtual_Power_Plant_Integration.pdf"
)

for entry in "${downloads[@]}"; do
  hash="${entry%%|*}"; name="${entry##*|}"
  curl -sL --connect-timeout 15 -H "User-Agent: Mozilla/5.0" \
    "https://annas-archive.gl/md5/${hash}" -o "$name" 2>&1
  echo "$name: $(wc -c < "$name")B"
done
```

## Verifying output directory

Downloads from the MCP binary go to `ANNAS_DOWNLOAD_PATH`, NOT the current directory:
- Check `~/.hermes/skills/annas-archive/.env` for the path
- Default is typically `~/Know/Books/`

## Current working base URL
- `annas-archive.gl` — confirmed working June 2026
- `annas-archive.gd` — alternative
- `annas-archive.pk` — alternative
