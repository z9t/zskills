#!/usr/bin/env python3
"""Materialise and content-copy small priority iCloud containers.

Edit CONTAINERS for the case at hand or pass explicit paths by adapting the list.
Copies readable, non-dataless file contents to DEST_ROOT with MANIFEST.jsonl.
Uses content-stream copy instead of metadata-preserving copy because FileProvider
files may reject xattr/flag preservation even when contents are readable.
"""
import json
import os
import shutil
import subprocess
import time
from pathlib import Path

HOME = Path.home()
DEST_ROOT = Path(os.environ.get("DEST_ROOT", "/Volumes/T5")) / f"icloud_priority_contentcopy_{time.strftime('%Y%m%d_%H%M%S')}"
CONTAINERS = [
    ("obsidian", HOME / "Library/Mobile Documents/iCloud~md~obsidian"),
    ("whatsapp", HOME / "Library/Mobile Documents/57T9237FN3~net~whatsapp~WhatsApp"),
    ("onepassword_legacy_SENSITIVE", HOME / "Library/Mobile Documents/2BUA8C4S2C~com~agilebits~onepassword"),
    ("mail", HOME / "Library/Mobile Documents/com~apple~mail"),
    ("textinput", HOME / "Library/Mobile Documents/com~apple~TextInput"),
]


def flags(path: Path) -> str:
    proc = subprocess.run(["stat", "-f", "%Sf %z", str(path)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return proc.stdout.strip() or proc.stderr.strip()


def is_dataless(path: Path) -> bool:
    return "dataless" in flags(path).split()[0].split(",")


def materialise_files(container: Path) -> None:
    for root, _, files in os.walk(container):
        for name in files:
            path = Path(root) / name
            if is_dataless(path):
                subprocess.run(["brctl", "download", str(path)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def copy_content(src: Path, dst: Path) -> int:
    dst.parent.mkdir(parents=True, exist_ok=True)
    with src.open("rb") as fsrc, dst.open("wb") as fdst:
        shutil.copyfileobj(fsrc, fdst, length=1024 * 1024)
    st = src.stat()
    os.utime(dst, (st.st_atime, st.st_mtime))
    return dst.stat().st_size


def main() -> None:
    DEST_ROOT.mkdir(parents=True, exist_ok=True)
    manifest = DEST_ROOT / "MANIFEST.jsonl"
    with manifest.open("w") as out:
        for label, container in CONTAINERS:
            if not container.exists():
                out.write(json.dumps({"type": "missing", "container": label, "source": str(container)}) + "\n")
                continue
            materialise_files(container)
        time.sleep(int(os.environ.get("WAIT_SECONDS", "60")))
        summary = []
        for label, container in CONTAINERS:
            rec = {"container": label, "source": str(container), "copied_files": 0, "skipped_dataless": 0, "errors": 0, "bytes": 0}
            if container.exists():
                for root, _, files in os.walk(container):
                    for name in files:
                        src = Path(root) / name
                        rel = src.relative_to(container)
                        fl = flags(src)
                        if "dataless" in fl.split()[0].split(","):
                            rec["skipped_dataless"] += 1
                            out.write(json.dumps({"type": "skipped_dataless", "container": label, "rel": str(rel), "flags": fl}) + "\n")
                            continue
                        try:
                            size = copy_content(src, DEST_ROOT / label / rel)
                            rec["copied_files"] += 1
                            rec["bytes"] += size
                            out.write(json.dumps({"type": "file", "container": label, "rel": str(rel), "bytes": size, "source_flags": fl}) + "\n")
                        except Exception as exc:
                            rec["errors"] += 1
                            out.write(json.dumps({"type": "error", "container": label, "rel": str(rel), "error": repr(exc)}) + "\n")
            summary.append(rec)
            out.write(json.dumps({"type": "summary", **rec}) + "\n")
    print(json.dumps({"dest": str(DEST_ROOT), "manifest": str(manifest), "summary": summary}, indent=2))


if __name__ == "__main__":
    main()
