#!/usr/bin/env python3
"""Batch materialise iCloud dataless files and copy resident contents.

Environment:
  SOURCE_ROOT=/path/to/iCloud/folder
  DEST_ROOT=/Volumes/T5
  MAX_FILES=5000
  WAIT_SECONDS=240

Measures success by copied files and post-run dataless delta, not brctl rc alone.
"""
import json
import os
import shutil
import subprocess
import time
from pathlib import Path

SOURCE_ROOT = Path(os.environ["SOURCE_ROOT"]).expanduser()
DEST_ROOT = Path(os.environ.get("DEST_ROOT", "/Volumes/T5")) / f"icloud_batch_recovered_{time.strftime('%Y%m%d_%H%M%S')}"
MAX_FILES = int(os.environ.get("MAX_FILES", "5000"))
WAIT_SECONDS = int(os.environ.get("WAIT_SECONDS", "240"))
TEXT_EXT = {".md", ".txt", ".json", ".jsonl", ".yaml", ".yml", ".toml", ".py", ".sh", ".js", ".ts", ".tsx", ".jsx", ".css", ".html", ".xml", ".csv", ".log"}


def run(cmd, timeout=60):
    return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=timeout)


def flags(path: Path) -> str:
    proc = run(["stat", "-f", "%Sf %z", str(path)], 10)
    return proc.stdout.strip() or proc.stderr.strip()


def dataless_files(root: Path):
    proc = run(["find", str(root), "-xdev", "-type", "f", "-flags", "+dataless", "-print"], 180)
    return [Path(line) for line in proc.stdout.splitlines()]


def priority_key(path: Path):
    rel = str(path.relative_to(SOURCE_ROOT))
    score = 0 if path.suffix.lower() in TEXT_EXT else 1
    if "/out/" in rel:
        score += 1
    return (score, rel)


def copy_content(src: Path, dst: Path) -> int:
    dst.parent.mkdir(parents=True, exist_ok=True)
    with src.open("rb") as fsrc, dst.open("wb") as fdst:
        shutil.copyfileobj(fsrc, fdst, length=1024 * 1024)
    st = src.stat()
    os.utime(dst, (st.st_atime, st.st_mtime))
    return dst.stat().st_size


def main() -> None:
    before = sorted(dataless_files(SOURCE_ROOT), key=priority_key)
    selected = before[:MAX_FILES]
    DEST_ROOT.mkdir(parents=True, exist_ok=True)
    manifest = DEST_ROOT / "MANIFEST.jsonl"
    print(json.dumps({"source_root": str(SOURCE_ROOT), "pre_dataless": len(before), "selected": len(selected), "dest": str(DEST_ROOT), "manifest": str(manifest)}), flush=True)
    with manifest.open("w") as out:
        for idx, path in enumerate(selected, 1):
            rel = str(path.relative_to(SOURCE_ROOT))
            try:
                proc = run(["brctl", "download", str(path)], 20)
                if proc.returncode or proc.stderr:
                    out.write(json.dumps({"type": "brctl", "i": idx, "rel": rel, "rc": proc.returncode, "stderr": proc.stderr[:500]}) + "\n")
            except Exception as exc:
                out.write(json.dumps({"type": "brctl_error", "i": idx, "rel": rel, "error": repr(exc)}) + "\n")
            if idx % 100 == 0:
                print(json.dumps({"requested": idx}), flush=True)
        print(json.dumps({"requested_total": len(selected), "wait_seconds": WAIT_SECONDS}), flush=True)
        time.sleep(WAIT_SECONDS)
        copied = skipped = errors = bytes_total = 0
        for path in selected:
            rel = str(path.relative_to(SOURCE_ROOT))
            try:
                fl = flags(path)
                if "dataless" in fl.split()[0].split(","):
                    skipped += 1
                    out.write(json.dumps({"type": "still_dataless", "rel": rel, "flags": fl}) + "\n")
                    continue
                size = copy_content(path, DEST_ROOT / rel)
                copied += 1
                bytes_total += size
                out.write(json.dumps({"type": "file", "rel": rel, "bytes": size, "source_flags": fl}) + "\n")
            except Exception as exc:
                errors += 1
                out.write(json.dumps({"type": "copy_error", "rel": rel, "error": repr(exc)}) + "\n")
        after_count = len(dataless_files(SOURCE_ROOT))
        summary = {"type": "summary", "selected": len(selected), "copied": copied, "still_dataless_selected": skipped, "errors": errors, "bytes": bytes_total, "post_dataless_total": after_count, "delta_total": len(before) - after_count}
        out.write(json.dumps(summary) + "\n")
        print(json.dumps(summary), flush=True)


if __name__ == "__main__":
    main()
