---
name: scrapedo
description: Use Scrape.do for web search, extraction, JS-rendered pages, proxy-mode notes, and bounded crawls when the normal web_search/web_extract tools are blocked, weak, or need structured Google SERP data. Requires SCRAPEDO_ACCESS_TOKEN.
version: 1.0.0
platforms: [macos, linux]
metadata:
  hermes:
    tags: [research, web, scraping, extraction, search, crawl, scrapedo]
---

# Scrape.do

Use this skill when you need reliable public web search/extraction/crawling through Scrape.do, especially when the default `web_search` / `web_extract` backend is failing, blocked, rate-limited, or returning access-friction pages.

Scrape.do docs:
https://scrape.do/documentation/

## Requirements

Token env var:

```bash
SCRAPEDO_ACCESS_TOKEN=...
```

Known token locations on Max's machine:

```text
/Users/max/.hermes/profiles/research/.env
/Users/max/.hermes/.env
```

Do not print the token. Check presence/length only:

```bash
python3 - <<'PY'
import os, pathlib, re
for path in ['/Users/max/.hermes/profiles/research/.env','/Users/max/.hermes/.env']:
    p=pathlib.Path(path)
    if p.exists():
        for line in p.read_text(errors='ignore').splitlines():
            m=re.match(r'\s*SCRAPEDO_ACCESS_TOKEN\s*=\s*["\']?([^"\'\s#]+)', line)
            if m:
                print(path, 'SCRAPEDO_ACCESS_TOKEN set len=', len(m.group(1)))
PY
```

## Helper Script

This skill includes `scripts/scrapedo_cli.py`. It can:

- `me` — check Scrape.do async/account status without printing the token.
- `search "query"` — structured Google SERP JSON via `/plugin/google/search`.
- `extract URL` — extract a target page through Scrape.do, raw or markdown.
- `crawl URL --max-pages N` — bounded same-domain crawl using Scrape.do fetches and local link parsing.

Run it from the skill directory if loaded locally, or use the convenience copy at:

```text
/Users/max/.hermes/profiles/research/scripts/scrapedo_cli.py
```

Basic examples:

```bash
python3 /Users/max/.hermes/profiles/research/scripts/scrapedo_cli.py me
python3 /Users/max/.hermes/profiles/research/scripts/scrapedo_cli.py search 'site:usenix.org memory forensics volatility' --limit 5
python3 /Users/max/.hermes/profiles/research/scripts/scrapedo_cli.py extract 'https://example.com' --output markdown --max-chars 20000
python3 /Users/max/.hermes/profiles/research/scripts/scrapedo_cli.py extract 'https://example.com/app' --render --wait-until networkidle --output markdown
python3 /Users/max/.hermes/profiles/research/scripts/scrapedo_cli.py crawl 'https://example.com/docs/' --max-pages 10 --outdir /tmp/example-docs
```

## Direct API Patterns

### Basic page extract

```bash
python3 - <<'PY'
import os, urllib.parse, urllib.request
TOKEN=os.environ['SCRAPEDO_ACCESS_TOKEN']
target='https://httpbin.co/anything'
url='https://api.scrape.do/?' + urllib.parse.urlencode({'token': TOKEN, 'url': target})
print(urllib.request.urlopen(url, timeout=30).read().decode()[:1000])
PY
```

If the token is only in Hermes `.env`, load it first or use the helper script, which loads it automatically.

### Markdown output

Add:

```text
output=markdown
```

Example:

```text
https://api.scrape.do/?token=TOKEN&url=https%3A%2F%2Fexample.com&output=markdown
```

### JavaScript rendering

Add:

```text
render=true
waitUntil=domcontentloaded   # or networkidle where suitable
waitSelector=<css selector>  # optional
customWait=<milliseconds>    # optional
blockResources=true          # default; blocks CSS/images/fonts
```

Use render only when needed. It costs more and is slower.

### Structured Google search

Endpoint:

```text
https://api.scrape.do/plugin/google/search?token=TOKEN&q=your+query
```

Useful parameters:

```text
q              search query, required
hl             interface language, e.g. en
gl             country, e.g. us, gb, au
google_domain  regional Google domain
device         desktop or mobile
start          pagination offset
include_html   true to include raw Google HTML
```

Docs state `/plugin/google/search` costs 10 credits per request.

### Async / bulk jobs

Base URL:

```text
https://q.scrape.do
```

Auth header:

```text
X-Token: TOKEN
```

Core endpoints:

```text
POST   /api/v1/jobs
GET    /api/v1/jobs/{jobID}
GET    /api/v1/jobs/{jobID}/{taskID}
GET    /api/v1/jobs
DELETE /api/v1/jobs/{jobID}
GET    /api/v1/me
```

Example body:

```json
{
  "Targets": ["https://httpbin.co/anything"],
  "Super": true,
  "GeoCode": "us"
}
```

Best practice: use exponential backoff for polling, or `WebhookURL` for production jobs.

### Proxy Mode

Scrape.do can be used as an HTTP(S) proxy:

```text
host: proxy.scrape.do
port: 8080
username: YOUR_TOKEN
password: PARAMETERS
```

Example format:

```text
http://TOKEN:render=false&super=true@proxy.scrape.do:8080
```

Docs note that the OS/app must trust the Scrape.do CA certificate or SSL verification must be disabled for Proxy Mode. Prefer API mode unless proxy integration is specifically needed.

## Research Workflow

For a full source-pack/knowledge-base repair pass, see `references/security-kb-revisit-pattern.md`.

1. First try Scrape.do structured Google search for discovery:

```bash
python3 /Users/max/.hermes/profiles/research/scripts/scrapedo_cli.py search 'query here' --limit 10 --raw > /tmp/search.json
```

2. Select high-signal URLs.
3. Extract pages in markdown:

```bash
python3 /Users/max/.hermes/profiles/research/scripts/scrapedo_cli.py extract 'URL' --output markdown --out /tmp/source.md
```

4. Use `--render` only if the raw/markdown extract is empty, login-gated by JS, or missing main content.
5. For docs sites, use bounded crawl:

```bash
python3 /Users/max/.hermes/profiles/research/scripts/scrapedo_cli.py crawl 'https://example.com/docs/' --max-pages 20 --same-domain --outdir /tmp/example-docs
```

6. Save provenance: query, URL, timestamp, Scrape.do mode, render flag, local path, and access status.

## Safety And Ethics

- Use Scrape.do for public web data and authorized targets.
- Do not use it to log in, bypass paywalls, buy access, retrieve stolen data, or download malware.
- For adversarial/community/forum research, keep work read-only and metadata/snippet-level unless Max explicitly sets a lawful scope.
- Label access friction and provenance honestly: `public`, `blocked`, `cloudflare`, `snippet-only`, `metadata-only`, `login-required`, etc.

## Pitfalls

- Do not leak `SCRAPEDO_ACCESS_TOKEN` in command output, logs, or copied URLs.
- Google plugin requests cost credits; avoid broad loops without limits.
- `render=true` is slower and more expensive; use it as an escalation, not default.
- Some pages imported through Scrape.do/NotebookLM may return “Access Denied” or “Just a moment...” content. Verify extracted content before treating it as a real source.
- Proxy Mode may require SSL verification changes; prefer API mode for agent workflows.

## Verification

A safe smoke test:

```bash
python3 - <<'PY'
import os, pathlib, re, urllib.parse, urllib.request, json
for path in ['/Users/max/.hermes/profiles/research/.env','/Users/max/.hermes/.env']:
    p=pathlib.Path(path)
    if p.exists():
        for line in p.read_text(errors='ignore').splitlines():
            m=re.match(r'\s*SCRAPEDO_ACCESS_TOKEN\s*=\s*["\']?([^"\'\s#]+)', line)
            if m:
                os.environ['SCRAPEDO_ACCESS_TOKEN']=m.group(1); break
    if os.environ.get('SCRAPEDO_ACCESS_TOKEN'): break
TOKEN=os.environ['SCRAPEDO_ACCESS_TOKEN']
target='https://httpbin.co/anything?hermes=scrapedo_test'
url='https://api.scrape.do/?' + urllib.parse.urlencode({'token': TOKEN, 'url': target, 'output':'raw'})
body=urllib.request.urlopen(url, timeout=30).read().decode()
j=json.loads(body)
print('ok', j.get('url'), j.get('args'))
PY
```

Expected: HTTP 200 and returned `hermes=scrapedo_test` in args.
