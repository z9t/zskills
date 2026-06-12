#!/usr/bin/env python3
"""Compare raw session JSONL records with parsed JSONL records.

This is intentionally format-tolerant: it extracts likely ids, roles, timestamps,
and text from common Claude/Codex/Hermes-style records. It does not prove semantic
correctness; it produces mechanical evidence for a QA reviewer.
"""
from __future__ import annotations

import argparse
import collections
import json
from pathlib import Path
from typing import Any, Iterable


def iter_jsonl(path: Path):
    errors = []
    records = []
    with path.open("r", encoding="utf-8", errors="replace") as f:
        for i, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                records.append((i, json.loads(line)))
            except Exception as exc:
                errors.append({"line": i, "error": str(exc), "prefix": line[:160]})
    return records, errors


def get_path(obj: Any, paths: list[list[str]]):
    for path in paths:
        cur = obj
        ok = True
        for key in path:
            if isinstance(cur, dict) and key in cur:
                cur = cur[key]
            else:
                ok = False
                break
        if ok and cur not in (None, ""):
            return cur
    return None


def extract(record: dict[str, Any]) -> dict[str, Any]:
    rid = get_path(record, [
        ["id"], ["uuid"], ["message", "id"], ["payload", "id"],
        ["sessionId"], ["session_id"], ["payload", "session_id"],
    ])
    role = get_path(record, [
        ["role"], ["message", "role"], ["payload", "role"],
        ["type"], ["event", "role"],
    ])
    ts = get_path(record, [
        ["timestamp"], ["created_at"], ["time"], ["message", "timestamp"],
        ["payload", "timestamp"], ["payload", "created_at"],
    ])
    cwd = get_path(record, [["cwd"], ["payload", "cwd"], ["message", "cwd"]])
    text = get_path(record, [
        ["text"], ["content"], ["message", "content"], ["payload", "text"],
        ["payload", "message", "content"],
    ])
    if isinstance(text, list):
        text = " ".join(str(x.get("text", x)) if isinstance(x, dict) else str(x) for x in text)
    elif isinstance(text, dict):
        text = json.dumps(text, sort_keys=True)[:500]
    elif text is not None:
        text = str(text)
    return {"id": str(rid) if rid is not None else None, "role": str(role) if role is not None else None, "timestamp": str(ts) if ts is not None else None, "cwd": str(cwd) if cwd is not None else None, "text_prefix": (text or "")[:120]}


def summarize(path: Path) -> dict[str, Any]:
    rows, errors = iter_jsonl(path)
    extracted = [{"line": line, **extract(obj if isinstance(obj, dict) else {})} for line, obj in rows]
    ids = [r["id"] for r in extracted if r["id"]]
    timestamps = [r["timestamp"] for r in extracted if r["timestamp"]]
    return {
        "path": str(path),
        "records": len(rows),
        "parse_errors": errors,
        "role_counts": dict(collections.Counter(r["role"] or "[missing]" for r in extracted)),
        "ids_present": len(ids),
        "duplicate_ids": [k for k, v in collections.Counter(ids).items() if v > 1][:50],
        "earliest_timestamp": min(timestamps) if timestamps else None,
        "latest_timestamp": max(timestamps) if timestamps else None,
        "sample": extracted[:5],
        "_rows": extracted,
    }


def compare(raw: Path, parsed: Path) -> dict[str, Any]:
    rs = summarize(raw)
    ps = summarize(parsed)
    raw_ids = {r["id"] for r in rs["_rows"] if r["id"]}
    parsed_ids = {r["id"] for r in ps["_rows"] if r["id"]}
    out = {
        "raw": {k: v for k, v in rs.items() if k != "_rows"},
        "parsed": {k: v for k, v in ps.items() if k != "_rows"},
        "delta_records": ps["records"] - rs["records"],
        "missing_ids_in_parsed": sorted(raw_ids - parsed_ids)[:100] if raw_ids and parsed_ids else [],
        "extra_ids_in_parsed": sorted(parsed_ids - raw_ids)[:100] if raw_ids and parsed_ids else [],
        "warnings": [],
    }
    if rs["parse_errors"]:
        out["warnings"].append("raw_parse_errors")
    if ps["parse_errors"]:
        out["warnings"].append("parsed_parse_errors")
    if ps["records"] > rs["records"]:
        out["warnings"].append("parsed_has_more_records_than_raw")
    if out["missing_ids_in_parsed"]:
        out["warnings"].append("raw_ids_missing_from_parsed")
    if out["extra_ids_in_parsed"]:
        out["warnings"].append("parsed_ids_not_found_in_raw")
    if rs["role_counts"] != ps["role_counts"]:
        out["warnings"].append("role_counts_differ")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path)
    ap.add_argument("--parsed", type=Path)
    ap.add_argument("--raw-dir", type=Path)
    ap.add_argument("--parsed-dir", type=Path)
    ap.add_argument("--sample", type=int, default=10)
    args = ap.parse_args()

    if args.raw and args.parsed:
        print(json.dumps(compare(args.raw, args.parsed), indent=2, sort_keys=True))
        return 0

    if args.raw_dir and args.parsed_dir:
        raw_files = sorted(args.raw_dir.rglob("*.jsonl"))[: args.sample]
        results = []
        for raw in raw_files:
            rel = raw.relative_to(args.raw_dir)
            parsed = args.parsed_dir / rel
            if parsed.exists():
                results.append(compare(raw, parsed))
            else:
                results.append({"raw": str(raw), "parsed": str(parsed), "error": "parsed counterpart missing"})
        print(json.dumps({"pairs_checked": len(results), "results": results}, indent=2, sort_keys=True))
        return 0

    ap.error("provide --raw/--parsed or --raw-dir/--parsed-dir")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
