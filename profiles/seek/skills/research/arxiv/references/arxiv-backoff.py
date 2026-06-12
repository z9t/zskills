"""
Reference: arXiv API exponential backoff with Retry-After support.
Drop this pattern into any script that calls export.arxiv.org — it handles
persistent 429s that can outlast the nominal "3-second" guideline by minutes.

Usage:
    entries = arxiv_search_with_backoff("LLM agent reasoning", limit=25)
"""

import urllib.request, urllib.parse, urllib.error
import xml.etree.ElementTree as ET
import time

ARXIV_NS = {"a": "http://www.w3.org/2005/Atom"}

def arxiv_search_with_backoff(query, limit=20, sort="relevance", retries=5):
    """Search arXiv with exponential backoff on 429.

    Backoff schedule (retries=5): 15s, 30s, 60s, 120s, 240s.
    Honors Retry-After header — if arXiv tells us how long to wait, we use that
    instead of the calculated backoff.
    """
    q = urllib.parse.quote(query)
    url = (f"https://export.arxiv.org/api/query"
           f"?search_query=all:{q}&max_results={limit}"
           f"&sortBy={sort}&sortOrder=descending")
    for attempt in range(retries):
        req = urllib.request.Request(url, headers={"User-Agent": "HermesAgent/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                root = ET.fromstring(resp.read())
            return root.findall("a:entry", ARXIV_NS)
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < retries - 1:
                ra = e.headers.get("Retry-After")
                wait = int(ra) if ra else (2 ** attempt) * 15
                print(f"429 rate-limited, retrying in {wait}s "
                      f"(attempt {attempt+1}/{retries})...")
                time.sleep(wait)
            else:
                raise

def arxiv_by_id_with_backoff(arxiv_id, retries=3):
    """Fetch a single paper by ID with backoff."""
    url = f"https://export.arxiv.org/api/query?id_list={arxiv_id}"
    for attempt in range(retries):
        req = urllib.request.Request(url, headers={"User-Agent": "HermesAgent/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                root = ET.fromstring(resp.read())
            return root.findall("a:entry", ARXIV_NS)
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < retries - 1:
                wait = (2 ** attempt) * 10
                time.sleep(wait)
            else:
                raise
