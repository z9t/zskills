#!/usr/bin/env python3
"""Extract a JSON array stored in a macOS UserDefaults plist key.

Useful for sandboxed macOS apps that store recent history/transcripts as JSON
inside `~/Library/Containers/<bundle-id>/Data/Library/Preferences/<bundle-id>.plist`.
Reads only; never modifies the source plist.
"""
from __future__ import annotations

import argparse
import csv
import json
import plistlib
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any

APPLE_EPOCH = datetime(2001, 1, 1, tzinfo=timezone.utc)


def apple_time_to_iso(value: Any) -> str:
    try:
        seconds = float(value)
    except (TypeError, ValueError):
        return ""
    return (APPLE_EPOCH + timedelta(seconds=seconds)).astimezone().isoformat(timespec="seconds")


def load_json_key(plist_path: Path, key: str) -> Any:
    with plist_path.open("rb") as f:
        prefs = plistlib.load(f)
    raw = prefs.get(key)
    if raw is None:
        raise KeyError(f"Key not found: {key}")
    if isinstance(raw, bytes):
        raw = raw.decode("utf-8")
    if isinstance(raw, str):
        return json.loads(raw)
    return raw


def normalize_rows(value: Any, timestamp_key: str | None) -> list[dict[str, Any]]:
    if not isinstance(value, list):
        raise TypeError(f"Expected JSON list, got {type(value).__name__}")
    rows: list[dict[str, Any]] = []
    for index, item in enumerate(value, start=1):
        row = {"index": index}
        if isinstance(item, dict):
            row.update(item)
        else:
            row["value"] = item
        if timestamp_key and timestamp_key in row:
            row[f"{timestamp_key}_iso"] = apple_time_to_iso(row.get(timestamp_key))
        rows.append(row)
    return rows


def write_json(rows: list[dict[str, Any]], path: Path) -> None:
    path.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")


def write_csv(rows: list[dict[str, Any]], path: Path) -> None:
    fields: list[str] = []
    for row in rows:
        for key in row:
            if key not in fields:
                fields.append(key)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def write_markdown(rows: list[dict[str, Any]], path: Path, text_key: str | None, title_key: str | None) -> None:
    lines = ["# Extracted UserDefaults JSON History", "", f"Entries: {len(rows)}", ""]
    for row in rows:
        title = row.get(title_key or "", "") if title_key else ""
        if not title:
            title = row.get("timestamp_iso") or row.get("timestamp_apple_iso") or row.get("timestamp") or row.get("index")
        lines.extend([f"## {row.get('index')}. {title}", ""])
        for key, value in row.items():
            if key in {"index", text_key}:
                continue
            lines.append(f"- {key}: {value}")
        if text_key and text_key in row:
            lines.extend(["", str(row.get(text_key, "")).strip()])
        lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract a JSON array from a plist key")
    parser.add_argument("--plist", required=True, type=Path)
    parser.add_argument("--key", required=True, help="plist key containing JSON, e.g. transcriptHistory")
    parser.add_argument("--out", required=True, type=Path, help="output directory")
    parser.add_argument("--timestamp-key", default="timestamp", help="field to convert from Apple epoch; empty disables")
    parser.add_argument("--text-key", default="text", help="field to render as body text in Markdown; empty disables")
    parser.add_argument("--title-key", default="", help="optional Markdown title field")
    args = parser.parse_args()

    value = load_json_key(args.plist, args.key)
    rows = normalize_rows(value, args.timestamp_key or None)
    args.out.mkdir(parents=True, exist_ok=True)
    base = args.key
    write_json(rows, args.out / f"{base}.json")
    write_csv(rows, args.out / f"{base}.csv")
    write_markdown(rows, args.out / f"{base}.md", args.text_key or None, args.title_key or None)
    print(f"Source plist: {args.plist}")
    print(f"Key: {args.key}")
    print(f"Rows: {len(rows)}")
    print(f"Output: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
