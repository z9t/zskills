#!/usr/bin/env python3
"""Read-only local fallback search for recovery/secret-bearing documents.

Searches macOS Spotlight and common local cloud mounts (Google Drive for desktop,
iCloud Drive) for user-supplied terms. It reports candidate paths, metadata, and
optional phrase-hit booleans without printing phrase contents.

Usage examples:
  python local_drive_secret_search.py --terms proton recovery phrase z9t@pm.me --max-results 100
  python local_drive_secret_search.py --terms proton recovery --phrase "example fragment" --json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import time
from pathlib import Path

DEFAULT_ROOTS = [
    "~/Library/CloudStorage",
    "~/Google Drive",
    "~/Library/Mobile Documents/com~apple~CloudDocs",
    "~/Library/Mobile Documents",
]

DEFAULT_EXCLUDES = [
    "/node_modules/",
    "/.venv/",
    "/venv/",
    "/site-packages/",
    "/Library/Caches/",
    "/ZxcvbnData/",
]

INTERESTING_EXTS = {
    "", ".pdf", ".txt", ".md", ".rtf", ".asc", ".json", ".csv",
    ".doc", ".docx", ".pages", ".png", ".jpg", ".jpeg", ".heic",
    ".zip", ".7z", ".tar", ".gz", ".html", ".eml", ".mbox",
}


def expand_roots(roots: list[str]) -> list[str]:
    out: list[str] = []
    for root in roots:
        p = os.path.expanduser(root)
        if any(ch in p for ch in "*?["):
            out.extend(str(x) for x in Path().glob(p))
        elif os.path.exists(p):
            out.append(p)
    return list(dict.fromkeys(out))


def keep_path(path: str, excludes: list[str]) -> bool:
    low = path.lower()
    if any(ex.lower() in low for ex in excludes):
        return False
    return os.path.splitext(low)[1] in INTERESTING_EXTS


def stat_row(path: str) -> dict:
    try:
        st = os.stat(path)
        row = {
            "path": path,
            "size": st.st_size,
            "mtime": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(st.st_mtime)),
            "year": time.localtime(st.st_mtime).tm_year,
        }
        if os.path.isfile(path) and st.st_size and st.st_size <= 25_000_000:
            with open(path, "rb") as f:
                row["sha256_prefix"] = hashlib.sha256(f.read()).hexdigest()[:12]
        return row
    except Exception as exc:  # pragma: no cover - diagnostic output only
        return {"path": path, "stat_error": str(exc)}


def mdfind(term: str, root: str | None = None, timeout: int = 45) -> list[str]:
    cmd = ["mdfind"]
    if root:
        cmd += ["-onlyin", root]
    cmd.append(term)
    try:
        cp = subprocess.run(cmd, text=True, capture_output=True, timeout=timeout)
        return [line for line in cp.stdout.splitlines() if line]
    except Exception:
        return []


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--terms", nargs="+", required=True, help="Search terms such as provider/account/recovery/phrase")
    ap.add_argument("--phrase", action="append", default=[], help="Secret phrase fragment to test; never printed")
    ap.add_argument("--root", action="append", default=[], help="Additional/override root; may be repeated")
    ap.add_argument("--max-results", type=int, default=100)
    ap.add_argument("--json", action="store_true", help="Emit JSON (default also emits JSON; kept for explicit callers)")
    args = ap.parse_args()

    roots = expand_roots(args.root or DEFAULT_ROOTS)
    hits: dict[str, dict] = {}

    # Spotlight content/name search.
    for term in args.terms:
        for root in roots:
            for path in mdfind(term, root):
                if keep_path(path, DEFAULT_EXCLUDES):
                    hits.setdefault(path, {"matched_terms": set(), "sources": set()})
                    hits[path]["matched_terms"].add(term)
                    hits[path]["sources"].add("spotlight")

    # Filename walk, useful when Spotlight has not indexed a local cloud mount.
    lower_terms = [t.lower() for t in args.terms]
    for root in roots:
        for dirpath, dirnames, filenames in os.walk(root):
            low_dir = dirpath.lower()
            if any(ex.strip("/").lower() in low_dir for ex in DEFAULT_EXCLUDES):
                dirnames[:] = []
                continue
            for name in filenames + dirnames:
                path = os.path.join(dirpath, name)
                low = path.lower()
                if any(term in low for term in lower_terms) and keep_path(path, DEFAULT_EXCLUDES):
                    hits.setdefault(path, {"matched_terms": set(), "sources": set()})
                    hits[path]["matched_terms"].add("filename")
                    hits[path]["sources"].add("walk")
            if len(hits) >= args.max_results * 5:
                break

    rows = []
    for path, meta in hits.items():
        row = stat_row(path)
        row["matched_terms"] = sorted(meta["matched_terms"])
        row["sources"] = sorted(meta["sources"])
        row["phrase_hits"] = {}
        for i, phrase in enumerate(args.phrase, 1):
            # Only report boolean hit labels; never include phrase text in output.
            row["phrase_hits"][f"phrase_{i}"] = path in mdfind(phrase, os.path.dirname(path))
        low = path.lower()
        score = 0
        for token, weight in [("proton", 30), ("recovery", 25), ("recover", 20), ("phrase", 25), ("pm.me", 35), ("protonmail", 35)]:
            if token in low or any(token in str(t).lower() for t in meta["matched_terms"]):
                score += weight
        if low.endswith(".pdf"):
            score += 20
        if row.get("year") and row["year"] <= 2019:
            score += 30
        row["score"] = score
        rows.append(row)

    rows.sort(key=lambda r: (-r.get("score", 0), r.get("mtime", "")))
    print(json.dumps(rows[: args.max_results], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
