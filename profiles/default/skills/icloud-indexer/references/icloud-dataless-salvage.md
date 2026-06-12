# iCloud dataless salvage to an attached disk

Use this when the user wants to recover or salvage `Documents`, `Code`, `Codex`, or other iCloud Drive folders and many entries are `compressed,dataless` placeholders.

## Core lesson

A visible iCloud Documents tree is not necessarily resident. macOS can show a deep, large apparent tree while only a small fraction is physically readable. Treat recovery as two separate jobs:

1. Salvage resident bytes immediately.
2. Preserve directory/symlink skeleton and manifest dataless placeholders so the user knows what still needs hydration.

Do not use one huge `rsync` or tar stream first. It can hang indefinitely on CloudDocs traversal/hydration. Use chunked, resumable passes.

## First checks

```bash
p="$HOME/Library/Mobile Documents/com~apple~CloudDocs/Documents"
/usr/bin/du -sh "$p"       # allocated local bytes
/usr/bin/du -sh -A "$p"    # apparent logical bytes
/bin/ls -lO "$p" | sed -n '1,80p'
```

Dataless detection:

```bash
find "$p/Code"  -type f -flags +dataless -print | sed -n '1,40p'
find "$p/Code"  -type f ! -flags +dataless -print | sed -n '1,40p'
find "$p/Codex" -type f -flags +dataless -print | sed -n '1,40p'
find "$p/Codex" -type f ! -flags +dataless -print | sed -n '1,40p'
```

## Remote/attached disk pattern

If salvaging from a remote Mac to an attached drive on that Mac:

- prefer running copy logic on the remote Mac itself when source and destination are both local there;
- write into a new timestamped destination under the attached disk;
- never overwrite or delete source files;
- use `--ignore-existing` / existence checks;
- keep logs and manifests on the destination disk.

Example destination:

```bash
/Volumes/MAC/M2_Documents_Salvage_YYYYMMDD_HHMMSS
```

## Priority order

When the user names priorities, do not let a lower-priority alphabetical folder consume the whole transfer window. Build explicit priority lists, e.g.:

```text
Code
Codex
projects
sites
SessionFiles
Documents remainder
```

## Avoid these pitfalls

- Do not rely on `rsync --protect-args` on stock macOS; the bundled rsync is old and may not support it.
- Do not run one monolithic `rsync -aE` across CloudDocs first; it may block while enumerating or hydrating dataless files and copy nothing.
- Do not stream the whole Documents tree alphabetically if Code/Codex are priority; Books or media can consume the time window first.
- Do not interpret `du -sh -A` as local recoverable bytes. It includes dataless placeholders.
- Do not assume Tailscale SSH reaches macOS `sshd`; Tailscale SSH can intercept port 22 and ACL-deny even when Remote Login is enabled. If LAN/Bonjour is available, try `host.local`.

## Salvage phases

1. Create destination and logs.
2. Copy directory skeleton and symlinks for priority roots.
3. Copy resident files only: `find root -type f ! -flags +dataless`.
4. Save dataless placeholder manifests: `find root -type f -flags +dataless`.
5. Request hydration for priority roots if approved/appropriate:

```bash
brctl download "$HOME/Library/Mobile Documents/com~apple~CloudDocs/Documents/Code"
brctl download "$HOME/Library/Mobile Documents/com~apple~CloudDocs/Documents/Codex"
```

6. Repeat resident copy later; the destination should be idempotent and skip existing files.

## Chunked transfer pattern from another Mac

When copying from the current Mac's iCloud view to a remote attached disk, make chunked file lists and send small tar batches:

```bash
find "$SRC/Code" -type d -print
find "$SRC/Code" -type l -print
find "$SRC/Code" -type f ! -flags +dataless -print
```

Convert to paths relative to `$SRC`, chunk to 100-250 entries, then:

```bash
tar -C "$SRC" -cf - -T chunk.txt | ssh user@host.local 'mkdir -p "$DEST" && tar -C "$DEST" -xf -'
```

If a chunk times out, keep partial landed files, then retry with smaller chunks or skip to the next chunk. Log rc/stdout/stderr per chunk.

## Time-critical wipe/return mode

If the user must wipe or return the Mac soon, stop trying for a perfect full-Documents recovery. Switch to best-effort, priority-root salvage:

1. Keep one fast resident/hydrate burst running on the Mac attached to the HDD.
2. If another Mac has the same iCloud account and more free space, run chunked priority-root transfers from that Mac to the HDD over SSH.
3. Use smaller chunks after timeouts; partial landed files are valuable.
4. Before wipe, stop salvage jobs, `sync`, record final `du -sh`, and eject the HDD with `diskutil eject`.

Free space matters on the Mac doing iCloud hydration, not just on the destination disk. If the current Mac is near full, freeing tens of GB can make CloudDocs enumeration/hydration noticeably healthier. In one recovery, freeing from ~11 GB to ~57 GB local free space changed a Code/Codex pass from low-yield/stalling to an 8.1 GB, 55k-file salvage.

If the Mac with the attached HDD has plenty of space but its CloudDocs client only exposes dataless placeholders, direct local copy to the HDD may still be low-yield. Run both paths when time-critical:

- source Mac with the richest resident/hydratable iCloud cache → remote attached HDD via chunked tar over SSH;
- attached-HDD Mac → local HDD via resident/dataless pass.

Prefer the path that is actually increasing byte/file counts, not the path that is theoretically cleaner.

## Resume and local-space pitfalls

- Small chunk list files can still crash on a nearly-full Mac if thousands accumulate in `/tmp`. Delete per-chunk list files immediately, or set `--tmp-dir` to a roomy location. The helper `scripts/icloud_chunked_remote_salvage.py` handles cleanup and supports `--start-chunk` resumes.
- Record the last completed chunk in logs. On crash, resume from the next chunk for that root; do not restart Code/Codex from the beginning unless time permits.
- Tar may report `lseek(SEEK_HOLE) failed: Operation timed out` on CloudDocs files. Treat it as a per-chunk failure/time-out; partial landed files are still useful, continue with later chunks.
- Chunk size 50 with a 3–8 second hydration wait worked better than 250-entry chunks in a deadline recovery. Increase only after the pipeline is consistently fast.

See `references/m2-documents-hdd-salvage-2026-05.md` for a concrete session pattern.

## Minimum final report

Report:

- destination path
- total allocated size copied
- file and dir counts
- per-priority-folder sizes, especially Code and Codex
- deepest copied/skeleton depth
- count or manifest path of dataless placeholders
- whether background/chunked process is still running
- clear caveat: resident bytes copied vs cloud-only placeholders still pending
