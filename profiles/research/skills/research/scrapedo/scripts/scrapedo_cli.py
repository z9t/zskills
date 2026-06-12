#!/usr/bin/env python3
"""Small Scrape.do helper for Hermes research profile.

Token lookup order:
  1. SCRAPEDO_ACCESS_TOKEN in current environment
  2. /Users/max/.hermes/profiles/research/.env
  3. /Users/max/.hermes/.env

Commands:
  search  "query"                 Google SERP JSON via /plugin/google/search
  extract URL                      Fetch a page via api.scrape.do, raw or markdown
  crawl   URL --max-pages N        Bounded same-domain crawl using extract + link parsing
  me                                Async API account/concurrency status
"""
from __future__ import annotations

import argparse
import csv
import html.parser
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import deque
from pathlib import Path

ENV_PATHS = [
    Path('/Users/max/.hermes/profiles/research/.env'),
    Path('/Users/max/.hermes/.env'),
]


def load_token() -> str:
    token = os.environ.get('SCRAPEDO_ACCESS_TOKEN')
    if token:
        return token.strip()
    pat = re.compile(r'^\s*SCRAPEDO_ACCESS_TOKEN\s*=\s*["\']?([^"\'\s#]+)')
    for path in ENV_PATHS:
        if not path.exists():
            continue
        for line in path.read_text(errors='ignore').splitlines():
            m = pat.match(line)
            if m:
                return m.group(1).strip()
    raise SystemExit('SCRAPEDO_ACCESS_TOKEN not found in env or Hermes .env files')


def http_json(url: str, headers: dict[str, str] | None = None, method: str = 'GET', body: bytes | None = None, timeout: int = 60):
    req = urllib.request.Request(url, data=body, method=method, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
            ctype = r.headers.get('content-type', '')
            if 'json' not in ctype.lower():
                return {'_status': r.status, '_content_type': ctype, '_body': raw.decode('utf-8', 'replace')}
            obj = json.loads(raw.decode('utf-8', 'replace'))
            if isinstance(obj, dict):
                obj.setdefault('_status', r.status)
            return obj
    except urllib.error.HTTPError as e:
        raw = e.read().decode('utf-8', 'replace')
        try:
            obj = json.loads(raw)
        except Exception:
            obj = {'_body': raw}
        obj['_status'] = e.code
        return obj


def api_url(params: dict[str, object]) -> str:
    token = load_token()
    merged = {'token': token, **params}
    return 'https://api.scrape.do/?' + urllib.parse.urlencode(merged, doseq=True)


def cmd_me(args):
    token = load_token()
    obj = http_json('https://q.scrape.do/api/v1/me', headers={'X-Token': token})
    print(json.dumps(obj, indent=2, ensure_ascii=False))


def cmd_search(args):
    token = load_token()
    params = {
        'token': token,
        'q': args.query,
        'hl': args.hl,
        'gl': args.gl,
        'device': args.device,
    }
    if args.start:
        params['start'] = args.start
    if args.include_html:
        params['include_html'] = 'true'
    url = 'https://api.scrape.do/plugin/google/search?' + urllib.parse.urlencode(params)
    obj = http_json(url, timeout=args.timeout)
    if args.raw:
        print(json.dumps(obj, indent=2, ensure_ascii=False))
        return
    results = obj.get('organic_results') or obj.get('organic') or obj.get('results') or []
    out = []
    for i, r in enumerate(results[: args.limit], 1):
        out.append({
            'rank': i,
            'title': r.get('title'),
            'url': r.get('link') or r.get('url'),
            'snippet': r.get('snippet') or r.get('description'),
        })
    print(json.dumps({'status': obj.get('_status'), 'query': args.query, 'results': out}, indent=2, ensure_ascii=False))


def cmd_extract(args):
    params = {'url': args.url, 'output': args.output, 'timeout': args.timeout * 1000}
    if args.render:
        params.update({'render': 'true', 'waitUntil': args.wait_until, 'blockResources': str(args.block_resources).lower()})
    if args.super:
        params['super'] = 'true'
    if args.geo:
        params['geoCode'] = args.geo
    url = api_url(params)
    req = urllib.request.Request(url, headers={'User-Agent': args.user_agent})
    try:
        with urllib.request.urlopen(req, timeout=args.timeout + 10) as r:
            data = r.read().decode('utf-8', 'replace')
            if args.out:
                Path(args.out).parent.mkdir(parents=True, exist_ok=True)
                Path(args.out).write_text(data, encoding='utf-8')
                print(json.dumps({'status': r.status, 'bytes': len(data), 'path': args.out}, indent=2))
            else:
                print(data[: args.max_chars])
                if len(data) > args.max_chars:
                    print(f'\n[truncated: {len(data)} chars total]', file=sys.stderr)
    except urllib.error.HTTPError as e:
        body = e.read().decode('utf-8', 'replace')
        print(json.dumps({'status': e.code, 'error': body[:1000]}, indent=2), file=sys.stderr)
        sys.exit(1)


class LinkParser(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() == 'a':
            d = dict(attrs)
            href = d.get('href')
            if href:
                self.links.append(href)


def normalize_link(base: str, href: str) -> str | None:
    if href.startswith(('mailto:', 'tel:', 'javascript:', '#')):
        return None
    u = urllib.parse.urljoin(base, href)
    p = urllib.parse.urlsplit(u)
    if p.scheme not in ('http', 'https'):
        return None
    return urllib.parse.urlunsplit((p.scheme, p.netloc, p.path or '/', p.query, ''))


def same_domain(a: str, b: str) -> bool:
    return urllib.parse.urlsplit(a).netloc.lower() == urllib.parse.urlsplit(b).netloc.lower()


def fetch_raw(url_: str, args) -> str:
    params = {'url': url_, 'output': 'raw', 'timeout': args.timeout * 1000}
    if args.render:
        params.update({'render': 'true', 'waitUntil': args.wait_until})
    req = urllib.request.Request(api_url(params), headers={'User-Agent': 'Hermes Scrape.do crawler'})
    with urllib.request.urlopen(req, timeout=args.timeout + 10) as r:
        return r.read(args.max_bytes).decode('utf-8', 'replace')


def cmd_crawl(args):
    start = args.url
    q = deque([start])
    seen = set()
    rows = []
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    while q and len(seen) < args.max_pages:
        url_ = q.popleft()
        if url_ in seen:
            continue
        seen.add(url_)
        try:
            body = fetch_raw(url_, args)
            status = 'ok'
        except Exception as e:
            body = ''
            status = f'error:{type(e).__name__}:{str(e)[:160]}'
        slug = re.sub(r'[^A-Za-z0-9._-]+', '_', urllib.parse.urlsplit(url_).path.strip('/') or 'index')[:80]
        path = outdir / f'{len(seen):03d}-{slug}.html'
        path.write_text(body, encoding='utf-8')
        title = ''
        m = re.search(r'<title[^>]*>(.*?)</title>', body, flags=re.I|re.S)
        if m:
            title = re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', m.group(1))).strip()
        rows.append({'url': url_, 'status': status, 'bytes': len(body), 'title': title, 'path': str(path)})
        if body and args.max_depth > 0:
            lp = LinkParser(); lp.feed(body)
            for href in lp.links:
                nu = normalize_link(url_, href)
                if not nu or nu in seen:
                    continue
                if args.same_domain and not same_domain(start, nu):
                    continue
                if len(seen) + len(q) >= args.max_pages * 4:
                    break
                q.append(nu)
        time.sleep(args.delay)
    manifest = outdir / 'crawl-manifest.csv'
    with manifest.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['url','status','bytes','title','path'])
        w.writeheader(); w.writerows(rows)
    print(json.dumps({'pages': len(rows), 'manifest': str(manifest), 'outdir': str(outdir)}, indent=2))


def main():
    ap = argparse.ArgumentParser(description='Scrape.do search/extract/crawl helper')
    sub = ap.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('me')
    s.set_defaults(func=cmd_me)

    s = sub.add_parser('search')
    s.add_argument('query')
    s.add_argument('--limit', type=int, default=5)
    s.add_argument('--hl', default='en')
    s.add_argument('--gl', default='us')
    s.add_argument('--device', default='desktop', choices=['desktop','mobile'])
    s.add_argument('--start', type=int, default=0)
    s.add_argument('--include-html', action='store_true')
    s.add_argument('--raw', action='store_true')
    s.add_argument('--timeout', type=int, default=60)
    s.set_defaults(func=cmd_search)

    s = sub.add_parser('extract')
    s.add_argument('url')
    s.add_argument('--output', default='markdown', choices=['raw','markdown'])
    s.add_argument('--render', action='store_true')
    s.add_argument('--wait-until', default='domcontentloaded')
    s.add_argument('--block-resources', action=argparse.BooleanOptionalAction, default=True)
    s.add_argument('--super', action='store_true')
    s.add_argument('--geo')
    s.add_argument('--timeout', type=int, default=60)
    s.add_argument('--max-chars', type=int, default=20000)
    s.add_argument('--out')
    s.add_argument('--user-agent', default='Hermes Scrape.do extractor')
    s.set_defaults(func=cmd_extract)

    s = sub.add_parser('crawl')
    s.add_argument('url')
    s.add_argument('--max-pages', type=int, default=10)
    s.add_argument('--max-depth', type=int, default=1)
    s.add_argument('--same-domain', action=argparse.BooleanOptionalAction, default=True)
    s.add_argument('--render', action='store_true')
    s.add_argument('--wait-until', default='domcontentloaded')
    s.add_argument('--timeout', type=int, default=60)
    s.add_argument('--max-bytes', type=int, default=1_000_000)
    s.add_argument('--delay', type=float, default=0.2)
    s.add_argument('--outdir', default='/tmp/scrapedo-crawl')
    s.set_defaults(func=cmd_crawl)

    args = ap.parse_args()
    args.func(args)

if __name__ == '__main__':
    main()
