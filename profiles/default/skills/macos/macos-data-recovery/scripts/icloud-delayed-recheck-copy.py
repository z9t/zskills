#!/usr/bin/env python3
"""Recheck a previous iCloud batch manifest and copy delayed materialisations.

Usage:
  SOURCE_ROOT=/path/to/source/root python3 icloud-delayed-recheck-copy.py /path/to/MANIFEST.jsonl

Appends delayed_file / delayed_recheck_summary entries to the manifest and copies
newly resident files into the manifest's parent directory using the same relative paths.
"""
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

MANIFEST = Path(sys.argv[1])
DEST_ROOT = MANIFEST.parent
SOURCE_ROOT = Path(os.environ["SOURCE_ROOT"]).expanduser()


def flags(path: Path) -> str:
    proc = subprocess.run(["stat", "-f", "%Sf %z", str(path)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return proc.stdout.strip() or proc.stderr.strip()


def copy_content(src: Path, dst: Path) -> int:
    dst.parent.mkdir(parents=True, exist_ok=True)
    with src.open("rb") as fsrc, dst.open("wb") as fdst:
        shutil.copyfileobj(fsrc, fdst, length=1024 * 1024)
    st = src.stat()
    os.utime(dst, (st.st_atime, st.st_mtime))
    return dst.stat().st_size


def main() -> None:
    still = []
    for line in MANIFEST.open(errors="replace"):
        try:
            obj = json.loads(line)
        except Exception:
            continue
        if obj.get("type") == "still_dataless" and "rel" in obj:
            still.append(obj["rel"])
    print(json.dumps({"manifest": str(MANIFEST), "still_from_manifest": len(still)}), flush=True)
    copied = skipped = errors = bytes_total = 0
    with MANIFEST.open("a") as out:
        out.write(json.dumps({"type": "delayed_recheck_start", "count": len(still), "ts": time.time()}) + "\n")
        for rel in still:
            src = SOURCE_ROOT / rel
            try:
                fl = flags(src)
                if "dataless" in fl.split()[0].split(","):
                    skipped += 1
                    continue
                size = copy_content(src, DEST_ROOT / rel)
                copied += 1
                bytes_total += size
                out.write(json.dumps({"type": "delayed_file", "rel": rel, "bytes": size, "source_flags": fl}) + "\n")
            except Exception as exc:
                errors += 1
                out.write(json.dumps({"type": "delayed_error", "rel": rel, "error": repr(exc)}) + "\n")
        summary = {"type": "delayed_recheck_summary", "copied": copied, "still_dataless": skipped, "errors": errors, "bytes": bytes_total}
        out.write(json.dumps(summary) + "\n")
    print(json.dumps(summary), flush=True)


if __name__ == "__main__":
    main()
