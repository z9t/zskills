#!/usr/bin/env python3
"""Chunked iCloud Drive transfer to a remote attached disk over SSH.

Use when a Mac with the useful iCloud cache/hydration view is NOT the Mac with
the destination disk attached. The script copies priority roots in small tar
chunks, can resume from a chunk number, and keeps temp list files tiny/ephemeral
so a nearly-full local disk does not fail mid-run.

Example:
  python3 icloud_chunked_remote_salvage.py \
    --src "$HOME/Library/Mobile Documents/com~apple~CloudDocs/Documents" \
    --remote user@host.local \
    --dest /Volumes/MAC/M2_Documents_Salvage_YYYYMMDD_HHMMSS/Code_Codex \
    --roots Code Codex \
    --chunk-size 50 \
    --hydrate-wait 3

Resume a root after a crash:
  python3 icloud_chunked_remote_salvage.py ... --roots Codex --start-chunk 481
"""
from __future__ import annotations

import argparse
import math
import subprocess
import time
from pathlib import Path


def log(path: Path, msg: str) -> None:
    line = f"{time.strftime('%H:%M:%S')} {msg}"
    print(line, flush=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def collect(src: Path, root: str, timeout: int) -> list[str]:
    base = src / root
    if not base.exists():
        return []
    paths: list[str] = []
    for args in [
        ["/usr/bin/find", str(base), "-type", "d", "-print"],
        ["/usr/bin/find", str(base), "-type", "l", "-print"],
        ["/usr/bin/find", str(base), "-type", "f", "-print"],
    ]:
        p = subprocess.run(args, text=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=timeout)
        for line in p.stdout.splitlines():
            try:
                paths.append(str(Path(line).relative_to(src)))
            except Exception:
                pass
    return sorted(set(paths))


def is_dataless(path: Path) -> bool:
    try:
        out = subprocess.check_output(["/bin/ls", "-lO", str(path)], text=True, stderr=subprocess.DEVNULL, timeout=2)
        return "dataless" in out
    except Exception:
        return False


def hydrate(src: Path, items: list[str], wait: int) -> None:
    for rel in items:
        p = src / rel
        if p.is_file() and not p.is_symlink() and is_dataless(p):
            try:
                subprocess.Popen(["/usr/bin/brctl", "download", str(p)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            except Exception:
                pass
    if wait:
        time.sleep(wait)


def remote_summary(remote: str, dest: str) -> None:
    subprocess.run(["ssh", remote, f"/usr/bin/du -sh {dest!r}; find {dest!r} -type f | wc -l; find {dest!r} -type d | wc -l"], timeout=90)


def run_chunk(src: Path, remote: str, dest: str, items: list[str], idx: int, total: int, root: str, args, log_path: Path) -> None:
    # Keep list file tiny and delete it immediately; do not accumulate thousands in /tmp on a near-full Mac.
    lf = Path(args.tmp_dir).expanduser() / f"icloud_chunk_{root}_{idx:04d}.txt"
    lf.write_text("\n".join(items) + "\n", encoding="utf-8")
    log(log_path, f"START {root} chunk {idx}/{total} entries={len(items)}")
    hydrate(src, items, args.hydrate_wait)
    cmd = f"mkdir -p {dest!r} && tar -C {dest!r} -xf -"
    p1 = subprocess.Popen(["/usr/bin/tar", "-C", str(src), "-cf", "-", "-T", str(lf)], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    p2 = subprocess.Popen(["ssh", remote, cmd], stdin=p1.stdout, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert p1.stdout is not None
    p1.stdout.close()
    try:
        _out2, err2 = p2.communicate(timeout=args.chunk_timeout)
    except subprocess.TimeoutExpired:
        p1.kill(); p2.kill(); lf.unlink(missing_ok=True)
        log(log_path, f"TIMEOUT {root} chunk {idx}")
        return
    err1 = p1.stderr.read().decode(errors="replace") if p1.stderr else ""
    rc1 = p1.wait()
    e2 = err2.decode(errors="replace") if err2 else ""
    lf.unlink(missing_ok=True)
    log(log_path, f"DONE {root} chunk {idx}/{total} rc1={rc1} rc2={p2.returncode} err1={err1[-180:]} err2={e2[-180:]}")
    if args.summary_every and idx % args.summary_every == 0:
        remote_summary(remote, dest)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True, type=Path)
    ap.add_argument("--remote", required=True)
    ap.add_argument("--dest", required=True)
    ap.add_argument("--roots", nargs="+", default=["Code", "Codex"])
    ap.add_argument("--chunk-size", type=int, default=50)
    ap.add_argument("--start-chunk", type=int, default=1, help="Apply to first listed root; use for resuming one root")
    ap.add_argument("--hydrate-wait", type=int, default=3)
    ap.add_argument("--chunk-timeout", type=int, default=240)
    ap.add_argument("--find-timeout", type=int, default=300)
    ap.add_argument("--tmp-dir", default="/tmp")
    ap.add_argument("--log", type=Path, default=Path("/tmp/icloud_chunked_remote_salvage.log"))
    ap.add_argument("--summary-every", type=int, default=25)
    args = ap.parse_args()

    src = args.src.expanduser()
    args.log.write_text(f"chunked remote salvage {time.ctime()}\n", encoding="utf-8")
    subprocess.run(["ssh", args.remote, f"mkdir -p {args.dest!r}"], timeout=60)
    for r_i, root in enumerate(args.roots):
        items = collect(src, root, args.find_timeout)
        total = math.ceil(len(items) / args.chunk_size)
        start = args.start_chunk if r_i == 0 else 1
        log(args.log, f"COLLECT {root} entries={len(items)} chunks={total} start={start}")
        for chunk_idx in range(start, total + 1):
            batch = items[(chunk_idx - 1) * args.chunk_size:chunk_idx * args.chunk_size]
            run_chunk(src, args.remote, args.dest, batch, chunk_idx, total, root, args, args.log)
    remote_summary(args.remote, args.dest)
    log(args.log, "COMPLETE")


if __name__ == "__main__":
    main()
