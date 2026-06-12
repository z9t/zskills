#!/usr/bin/env python3
"""Search and download academic papers from arXiv, Semantic Scholar, and Sci-Hub.

Usage:
    python search_sci.py "LLM agent architecture" --limit 15
    python search_sci.py "multi-agent LLM" --download --dest ~/Papers/
    python search_sci.py --id 2412.17481 --download
    python search_sci.py --doi "10.1038/nature12373" --download
    python search_sci.py --recommend 2412.17481 --limit 10
    python search_sci.py --author "Shunyu Yao" --limit 10
"""
import sys
import json
import time
import urllib.request
import urllib.parse
import urllib.error
import xml.etree.ElementTree as ET
import os
import re
import argparse

# ─── Semantic Scholar ──────────────────────────────────────────────────────────
SS_BASE = "https://api.semanticscholar.org/graph/v1/paper"
SS_FIELDS = "title,authors,year,citationCount,influentialCitationCount,externalIds,abstract"

def ss_search(query, limit=15):
    """Search Semantic Scholar. Keep query short (2-4 terms)."""
    url = (f"https://api.semanticscholar.org/graph/v1/paper/search"
           f"?query={urllib.parse.quote(query)}&limit={limit}"
           f"&fields={SS_FIELDS}")
    req = urllib.request.Request(url, headers={'User-Agent': 'HermesAgent/1.0'})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read())

def ss_paper(arxiv_id):
    """Get paper details by arXiv ID."""
    url = f"{SS_BASE}/arXiv:{arxiv_id}?fields={SS_FIELDS}"
    req = urllib.request.Request(url, headers={'User-Agent': 'HermesAgent/1.0'})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read())

def ss_recommend(arxiv_id, limit=10):
    """Get Semantic Scholar recommendations based on a paper."""
    payload = json.dumps({"positivePaperIds": [f"arXiv:{arxiv_id}"], "negativePaperIds": []}).encode()
    req = urllib.request.Request(
        "https://api.semanticscholar.org/recommendations/v1/papers/",
        data=payload, headers={'User-Agent': 'HermesAgent/1.0', 'Content-Type': 'application/json'}
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read())

def ss_author(name, limit=10):
    """Search for an author."""
    url = f"https://api.semanticscholar.org/graph/v1/author/search?query={urllib.parse.quote(name)}&limit={limit}&fields=name,hIndex,citationCount,paperCount"
    req = urllib.request.Request(url, headers={'User-Agent': 'HermesAgent/1.0'})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read())

# ─── arXiv ────────────────────────────────────────────────────────────────────
ARXIV_NS = {'a': 'http://www.w3.org/2005/Atom'}

def arxiv_fetch(arxiv_id):
    """Fetch arXiv entry metadata by ID."""
    url = f"https://export.arxiv.org/api/query?id_list={arxiv_id}"
    req = urllib.request.Request(url, headers={'User-Agent': 'HermesAgent/1.0'})
    with urllib.request.urlopen(req, timeout=15) as resp:
        root = ET.fromstring(resp.read())
    entries = root.findall('a:entry', ARXIV_NS)
    return entries[0] if entries else None

def arxiv_search(query, limit=5, sort='submittedDate'):
    """Search arXiv (fallback when Semantic Scholar returns nothing)."""
    q = urllib.parse.quote(query)
    url = (f"https://export.arxiv.org/api/query"
           f"?search_query=all:{q}&max_results={limit}"
           f"&sortBy={sort}&sortOrder=descending")
    req = urllib.request.Request(url, headers={'User-Agent': 'HermesAgent/1.0'})
    with urllib.request.urlopen(req, timeout=15) as resp:
        root = ET.fromstring(resp.read())
    entries = root.findall('a:entry', ARXIV_NS)
    total = root.find('{http://a9.com/-/spec/opensearch/1.1/}totalResults')
    return entries, int(total.text) if total is not None else 0

# ─── Download ─────────────────────────────────────────────────────────────────
SCI_HUB_BASE = "https://sci-hub.usualwant.com"

def make_filename(paper, suffix="pdf"):
    """Build: {id}__{short_title}__c{citation_count}.{suffix}"""
    ids = paper.get('externalIds', {})
    arxiv_id = ids.get('ArXiv', ids.get('DOI', paper.get('paperId', 'unknown')))
    # Shorten ID: drop version suffix for arXiv (e.g. 2412.17481v1 -> 2412.17481)
    arxiv_id = re.sub(r'v\d+$', '', str(arxiv_id))

    title = paper.get('title', 'untitled')
    # Strip non-alphanumeric, truncate to 40 chars
    title_short = re.sub(r'[^a-zA-Z0-9\s]', '', title)
    title_short = ' '.join(title_short.split())[:40].strip().replace(' ', '-').lower()

    citations = paper.get('citationCount', 0)

    return f"{arxiv_id}__{title_short}__c{citations}.{suffix}"

def download_arxiv(arxiv_id, dest="."):
    """Download PDF from arXiv."""
    url = f"https://arxiv.org/pdf/{arxiv_id}.pdf"
    dest_path = os.path.join(dest, f"{arxiv_id}.pdf")
    if os.path.exists(dest_path):
        print(f"  Already exists: {dest_path}")
        return dest_path
    req = urllib.request.Request(url, headers={'User-Agent': 'HermesAgent/1.0'})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            with open(dest_path, 'wb') as f:
                f.write(resp.read())
        print(f"  Downloaded: {dest_path} ({os.path.getsize(dest_path)//1024}KB)")
        return dest_path
    except Exception as e:
        print(f"  Failed: {e}")
        return None

def download_scihub(doi, dest=".", filename=None):
    """Download PDF from Sci-Hub by DOI."""
    url = f"{SCI_HUB_BASE}/{doi}"
    if filename:
        dest_path = os.path.join(dest, filename)
    else:
        dest_path = os.path.join(dest, f"{doi.replace('/','_')}.pdf")
    if os.path.exists(dest_path):
        print(f"  Already exists: {dest_path}")
        return dest_path
    req = urllib.request.Request(url, headers={'User-Agent': 'HermesAgent/1.0'})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = resp.read()
            # Sci-Hub redirects; check we got a real PDF
            if data[:4] != b'%PDF':
                print(f"  Unexpected content (not PDF): {dest_path}")
                print(f"  First 200 bytes: {data[:200]}")
                return None
            with open(dest_path, 'wb') as f:
                f.write(data)
        print(f"  Downloaded: {dest_path} ({os.path.getsize(dest_path)//1024}KB)")
        return dest_path
    except Exception as e:
        print(f"  Failed: {e}")
        return None

def download_paper(paper, dest="."):
    """Download a paper: arXiv first, then Sci-Hub via DOI."""
    ids = paper.get('externalIds', {})
    arxiv_id = ids.get('ArXiv')
    doi = ids.get('DOI')
    title = paper.get('title', 'unknown')[:50]
    citations = paper.get('citationCount', 0)

    # Try arXiv first
    if arxiv_id:
        clean_id = re.sub(r'v\d+$', '', arxiv_id)
        safe_name = make_filename({**paper, 'externalIds': {'ArXiv': clean_id}})
        dest_path = os.path.join(dest, safe_name)
        if os.path.exists(dest_path):
            print(f"  Already exists: {dest_path}")
            return dest_path
        url = f"https://arxiv.org/pdf/{clean_id}.pdf"
        req = urllib.request.Request(url, headers={'User-Agent': 'HermesAgent/1.0'})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = resp.read()
                if data[:4] == b'%PDF':
                    with open(dest_path, 'wb') as f:
                        f.write(data)
                    print(f"  arXiv [{clean_id}] -> {os.path.getsize(dest_path)//1024}KB")
                    return dest_path
        except Exception:
            pass

    # Fallback to Sci-Hub
    if doi:
        safe_name = make_filename(paper)
        dest_path = os.path.join(dest, safe_name)
        if os.path.exists(dest_path):
            print(f"  Already exists: {dest_path}")
            return dest_path
        return download_scihub(doi, dest, safe_name)

    print(f"  No arXiv ID or DOI found for: {title}")
    return None

# ─── Display ───────────────────────────────────────────────────────────────────
def print_paper(i, p, indent=""):
    ids = p.get('externalIds', {})
    arxiv = ids.get('ArXiv', 'N/A')
    doi = ids.get('DOI', '')
    year = p.get('year', '?')
    cites = p.get('citationCount', 0)
    icites = p.get('influentialCitationCount', 0)
    title = p.get('title', 'No title')
    authors = ', '.join(a.get('name', '') for a in p.get('authors', []))[:70]
    print(f"{indent}{i}. [{arxiv}] ({year}) cites={cites} (influential={icites})")
    print(f"{indent}   {title}")
    if authors:
        print(f"{indent}   {authors}")
    if doi:
        print(f"{indent}   DOI: {doi}")
    print()

def print_arxiv_entry(i, entry):
    ns = ARXIV_NS
    title = entry.find('a:title', ns).text.strip().replace('\n', ' ')
    arxiv_id = entry.find('a:id', ns).text.strip().split('/abs/')[-1]
    published = entry.find('a:published', ns).text[:10]
    authors = ', '.join(a.find('a:name', ns).text for a in entry.findall('a:author', ns))[:70]
    cats = ', '.join(c.get('term') for c in entry.findall('a:category', ns))
    print(f"{i}. [{arxiv_id}] {title}")
    print(f"   {published} | {cats}")
    print(f"   {authors}")
    print()

# ─── Main ──────────────────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description='Search and download academic papers')
    parser.add_argument('query', nargs='?', help='Search query (keep short for Semantic Scholar)')
    parser.add_argument('--id', help='arXiv ID to fetch details for')
    parser.add_argument('--doi', help='DOI to download via Sci-Hub')
    parser.add_argument('--recommend', help='Get recommendations based on arXiv ID')
    parser.add_argument('--author', help='Search for an author')
    parser.add_argument('--limit', type=int, default=15, help='Max results (default 15)')
    parser.add_argument('--download', action='store_true', help='Download PDFs')
    parser.add_argument('--dest', default='.', help='Download destination directory')
    parser.add_argument('--ss-only', action='store_true', help='Use Semantic Scholar only')
    parser.add_argument('--arxiv-only', action='store_true', help='Use arXiv only')
    args = parser.parse_args()

    os.makedirs(args.dest, exist_ok=True)

    # Rate limit between calls
    delay = 1.2  # Semantic Scholar: 1 req/sec

    if args.id:
        print(f"=== Fetching arXiv ID: {args.id} ===\n")
        try:
            data = ss_paper(args.id)
            print_paper(1, data)
            if args.download:
                time.sleep(delay)
                download_paper(data, args.dest)
        except Exception as e:
            print(f"SS lookup failed: {e}")
            # Fallback: try direct arXiv download
            if args.download:
                print("  Falling back to direct arXiv download...")
                result = download_arxiv(args.id, args.dest)
                if result:
                    print(f"  Success: {result}")
                else:
                    print("  Direct arXiv download also failed.")
        return

    if args.doi:
        print(f"=== Downloading DOI: {args.doi} ===\n")
        dest_path = os.path.join(args.dest, f"{args.doi.replace('/','_')}.pdf")
        download_scihub(args.doi, args.dest)
        return

    if args.recommend:
        print(f"=== Recommendations based on: {args.recommend} ===\n")
        time.sleep(delay)
        recs = ss_recommend(args.recommend, args.limit)
        papers = recs.get('data', [])
        for i, p in enumerate(papers, 1):
            print_paper(i, p)
        if args.download and papers:
            for p in papers:
                time.sleep(delay)
                download_paper(p, args.dest)
        return

    if args.author:
        print(f"=== Author search: {args.author} ===\n")
        result = ss_author(args.author, args.limit)
        authors = result.get('data', [])
        for a in authors:
            print(f"  {a.get('name')} | hIndex={a.get('hIndex')} | citations={a.get('citationCount')} | papers={a.get('paperCount')}")
        return

    if args.query:
        print(f"=== Search: {args.query} ===\n")

        if not args.arxiv_only:
            try:
                result = ss_search(args.query, args.limit)
                papers = result.get('data', [])
                total = result.get('total', 0)
                print(f"[Semantic Scholar] {total} total results, showing {len(papers)}\n")
                for i, p in enumerate(papers, 1):
                    print_paper(i, p)
                if args.download and papers:
                    for p in papers:
                        time.sleep(delay)
                        download_paper(p, args.dest)
                if papers and not args.ss_only:
                    pass  # Don't also search arXiv if SS returned results
                elif not papers:
                    print("[Semantic Scholar returned no results, falling back to arXiv]\n")
                    args.arxiv_only = True
            except Exception as e:
                print(f"Semantic Scholar error: {e}\n")
                args.arxiv_only = True

        if args.arxiv_only:
            print("[Searching arXiv]\n")
            try:
                time.sleep(4)  # arXiv rate limit
                entries, total = arxiv_search(args.query, args.limit)
                print(f"[arXiv] {total} total results, showing {len(entries)}\n")
                for i, entry in enumerate(entries, 1):
                    print_arxiv_entry(i, entry)
            except Exception as e:
                print(f"arXiv error: {e}")
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
