#!/usr/bin/env python3
"""Salvage resident iCloud Drive files while preserving skeletons and dataless manifests.

Designed for macOS iCloud Drive recovery. It copies only non-dataless resident
files, mirrors directories/symlinks, logs failures, and writes manifests. Re-run
safely: existing destination files are skipped.

Example:
  python3 icloud_dataless_salvage.py \
    --src "$HOME/Library/Mobile Documents/com~apple~CloudDocs/Documents" \
    --dest /Volumes/MAC/M2_Documents_Salvage_20260520_191213 \
    --roots Code Codex projects sites SessionFiles \
    --request-download Code Codex
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import time
from pathlib import Path


def run_find(args: list[str], timeout: int) -> tuple[list[Path], bool]:
    try:
        p = subprocess.run(args, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout)
        lines = p.stdout.splitlines()
        return [Path(x) for x in lines if x and not x.startswith("find:")], False
    except subprocess.TimeoutExpired as e:
        out = e.stdout or ""
        if isinstance(out, bytes):
            out = out.decode(errors="replace")
        return [Path(x) for x in out.splitlines() if x and not x.startswith("find:")], True


def du(path: Path) -> str:
    try:
        return subprocess.check_output(["/usr/bin/du", "-sh", str(path)], text=True, stderr=subprocess.STDOUT).strip()
    except Exception as e:
        return f"ERR {e}"


class Salvager:
    def __init__(self, src: Path, dest: Path, roots: list[str], max_depth: int, timeout: int, request_download: list[str]):
        self.src = src
        self.dest = dest
        self.docs_dest = dest / "Documents"
        self.roots = roots
        self.max_depth = max_depth
        self.timeout = timeout
        self.request_download = request_download
        self.log_path = dest / "icloud_dataless_salvage.log"
        self.manifest_path = dest / "icloud_dataless_salvage_manifest.json"
        self.copied = self.exists = self.failed = self.links = self.dirs = 0

    def log(self, msg: str) -> None:
        self.dest.mkdir(parents=True, exist_ok=True)
        with self.log_path.open("a", encoding="utf-8") as f:
            f.write(msg + "\n")
            f.flush()

    def rel_dest(self, p: Path) -> Path:
        return self.docs_dest / p.relative_to(self.src)

    def request_hydration(self) -> None:
        for root in self.request_download:
            p = self.src / root
            if p.exists():
                subprocess.Popen(["/usr/bin/brctl", "download", str(p)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                self.log(f"BRCTL_DOWNLOAD_REQUESTED {p}")

    def copy_link(self, p: Path) -> None:
        d = self.rel_dest(p)
        d.parent.mkdir(parents=True, exist_ok=True)
        if d.exists() or d.is_symlink():
            return
        try:
            os.symlink(os.readlink(p), d)
            self.links += 1
        except Exception as e:
            self.log(f"LINK_FAIL\t{p}\t{type(e).__name__}: {e}")

    def copy_file(self, p: Path) -> None:
        d = self.rel_dest(p)
        d.parent.mkdir(parents=True, exist_ok=True)
        if d.exists():
            self.exists += 1
            return
        try:
            shutil.copy2(p, d, follow_symlinks=False)
            self.copied += 1
        except Exception as e:
            self.failed += 1
            self.log(f"FILE_FAIL\t{p}\t{type(e).__name__}: {e}")

    def write_manifest(self, stage: str) -> None:
        files = dirs = bytes_ = deepest = 0
        deepest_paths: list[str] = []
        if self.docs_dest.exists():
            for dp, dns, fns in os.walk(self.docs_dest):
                dirs += len(dns)
                files += len(fns)
                rel = Path(dp).relative_to(self.docs_dest)
                depth = 0 if str(rel) == "." else len(rel.parts)
                if depth > deepest:
                    deepest = depth
                    deepest_paths = [dp]
                elif depth == deepest and len(deepest_paths) < 10:
                    deepest_paths.append(dp)
                for fn in fns:
                    try:
                        bytes_ += (Path(dp) / fn).lstat().st_size
                    except Exception:
                        pass
        self.manifest_path.write_text(json.dumps({
            "stage": stage,
            "updated": time.ctime(),
            "src": str(self.src),
            "dest": str(self.dest),
            "copied": self.copied,
            "exists": self.exists,
            "failed": self.failed,
            "links": self.links,
            "dirs_made": self.dirs,
            "dest_files": files,
            "dest_dirs": dirs,
            "dest_bytes": bytes_,
            "dest_du": du(self.docs_dest),
            "deepest_depth": deepest,
            "deepest_paths": deepest_paths,
        }, indent=2), encoding="utf-8")

    def salvage_root(self, root_name: str) -> None:
        root = self.src / root_name
        if not root.exists():
            self.log(f"MISS_ROOT {root_name}")
            return
        self.log(f"ROOT_START {root_name} {time.ctime()}")
        dataless_file = self.dest / f"{root_name}_dataless_placeholders.txt"
        for depth in range(1, self.max_depth + 1):
            dirs, to_dirs = run_find(["/usr/bin/find", str(root), "-maxdepth", str(depth), "-type", "d", "-print"], self.timeout)
            for p in dirs:
                d = self.rel_dest(p)
                if not d.exists():
                    d.mkdir(parents=True, exist_ok=True)
                    self.dirs += 1
            links, to_links = run_find(["/usr/bin/find", str(root), "-maxdepth", str(depth), "-type", "l", "-print"], self.timeout)
            for p in links:
                self.copy_link(p)
            files, to_files = run_find(["/usr/bin/find", str(root), "-maxdepth", str(depth), "-type", "f", "!", "-flags", "+dataless", "-print"], self.timeout)
            for p in files:
                self.copy_file(p)
            dataless, _ = run_find(["/usr/bin/find", str(root), "-maxdepth", str(depth), "-type", "f", "-flags", "+dataless", "-print"], min(20, self.timeout))
            dataless_file.write_text("\n".join(map(str, sorted(set(dataless)))) + "\n", encoding="utf-8")
            timed_out = to_dirs or to_links or to_files
            self.log(f"DEPTH_DONE {root_name} {depth} dirs={len(dirs)} links={len(links)} resident_files={len(files)} copied={self.copied} exists={self.exists} failed={self.failed} dataless_seen={len(dataless)} timeout={timed_out}")
            self.write_manifest(f"{root_name}:depth:{depth}")
            if timed_out:
                self.log(f"STOP_ROOT_TIMEOUT {root_name} depth={depth}; rerun later or lower --timeout/--max-depth strategy")
                break
        self.log(f"ROOT_DONE {root_name} {time.ctime()}")

    def run(self) -> None:
        self.dest.mkdir(parents=True, exist_ok=True)
        self.docs_dest.mkdir(parents=True, exist_ok=True)
        self.log(f"START {time.ctime()} SRC={self.src} DEST={self.dest}")
        self.request_hydration()
        for root in self.roots:
            self.salvage_root(root)
        self.write_manifest("complete")
        self.log(f"END {time.ctime()}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True, type=Path)
    ap.add_argument("--dest", required=True, type=Path)
    ap.add_argument("--roots", nargs="+", default=["Code", "Codex", "projects", "sites", "SessionFiles"])
    ap.add_argument("--max-depth", type=int, default=30)
    ap.add_argument("--timeout", type=int, default=60)
    ap.add_argument("--request-download", nargs="*", default=[])
    args = ap.parse_args()
    Salvager(args.src.expanduser(), args.dest, args.roots, args.max_depth, args.timeout, args.request_download).run()


if __name__ == "__main__":
    main()
