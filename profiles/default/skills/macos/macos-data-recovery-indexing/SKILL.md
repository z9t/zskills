---
name: macos-data-recovery-indexing
description: "Use when recovering, recombining, scanning, or indexing macOS user data across local home folders, fragmented backups, iCloud placeholders, Google Drive CloudStorage mounts, tarballs, extracted Users directories, and fleet manifest SQLite indexes."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [macos, linux]
metadata:
  hermes:
    tags: [macos, data-recovery, filesystem, backup, icloud, google-drive, indexing, rsync]
    related_skills: [openclaw-migration, google-workspace, writing-plans]
---

# macOS Data Recovery and Indexing

## Overview

Use this umbrella when the task is to recover, recombine, inventory, or index user data from macOS-related storage surfaces: fragmented home-directory backups, root tarballs, extracted `Users X` directories, iCloud Drive placeholders, Google Drive CloudStorage FUSE mounts, or fleet manifest/SQLite indexes.

The shared class is not a single provider. It is **safe metadata-first traversal, resident-byte verification, conservative copy/recombination, and manifest-backed reporting** across unreliable local/cloud filesystems.

## When to Use

- Recombining home folder backups from phase tarballs plus extracted `Users`, `Users 2`, `Users 3`, etc.
- Salvaging macOS `~/Documents`, iCloud Drive, browser/app state, Keychains, LaunchAgents, or `~/Library/Application Support`.
- Scanning Google Drive under `~/Library/CloudStorage/GoogleDrive-<account>/` without triggering downloads.
- Creating JSONL manifests or appending recovered/scanned files into a fleet SQLite index.
- Distinguishing resident/downloaded files from `dataless` placeholders.
- Verifying that a restore/index is complete enough to report honestly.

Do not use this for ordinary file search inside a known local directory; use normal file tools unless recovery, cloud-FUSE, or manifest semantics matter.

## Core Principles

1. **Inventory before copying.** Map roots, tarballs, cloud mounts, sparse directories, and available disk space before making changes.
2. **Metadata first.** For cloud FUSE mounts, prefer `os.scandir()` and `stat(follow_symlinks=False)`; do not `open()` files just to inspect them because that can trigger on-demand downloads.
3. **Separate resident from placeholder.** iCloud and Drive can expose paths whose bytes are not local. Report resident/downloadable files separately from dataless placeholders.
4. **Use resumable operations.** Prefer `rsync -av` for directory overlays and background tracked processes for large tarball extraction.
5. **Manifest everything.** Write JSONL manifests before SQLite ingestion or final reporting, and keep workspace names stable and timestamped.
6. **Report best-effort honestly.** Avoid calling a restore “complete” unless a manifest proves source/destination equality.

## Workflow

### 1. Assess sources and target

Collect:

- Source roots: tar archives, extracted `Users X` directories, iCloud Mobile Documents, Google Drive CloudStorage roots, external volumes.
- Target root and free space.
- Whether the source is local, SMB, iCloud, Drive FUSE, or another on-demand backend.
- Expected account/user names and paths with spaces.

For fragmented home backups, identify root tarballs named like `phase*__<component>.tar` and extracted user fragments named `Users`, `Users 2`, etc.

For Google Drive, typical root:

```text
~/Library/CloudStorage/GoogleDrive-<account>/
  My Drive/
  Other computers/<hostname>/
  .Encrypted/
  .Trash/
```

### 2. Traverse safely

Use provider-aware traversal:

- Local/tar restore: list directories normally, but avoid following symlinks unless needed.
- CloudStorage/Drive: use `os.scandir()` + stat metadata only; retry empty directory listings a few times because FUSE can return transient empties.
- iCloud: inspect flags/metadata where possible and treat `dataless` placeholders as not recovered bytes.

Google Drive scanner pattern is preserved in `references/google-drive-cloudstorage-scanning.md`.

### 3. Restore or copy only selected data

For root tarballs:

```bash
cd /path/to/restored
tar -xvf "/path/to/TAR_ARCHIVES/phase2_home_private__dot_hermes.tar"
```

For large archives, use tracked background processes with `notify_on_complete=True` rather than waiting for terminal timeouts.

For extracted `Users X` fragments:

```bash
rsync -av "/path/to/TAR_ARCHIVES/Users 14/z9t/.hermes/" "/path/to/restored/Users/max/.hermes/"
```

Use `rsync`, not `cp`, so work is restartable and permissions/metadata are preserved.

### 4. Manifest and index

Write JSONL rows with at least:

- path
- basename
- kind (`file`, `dir`, `link`)
- size for files
- mtime in UTC ISO8601
- depth
- parent
- root/workspace

Then append to SQLite only after manifest creation succeeds. Generate timestamps in the shell before launching background scans so a workspace name is stable for the entire run:

```bash
TS=$(date -u +%Y%m%dT%H%M%SZ)
```

### 5. Verify

- Compare source and destination manifests where possible.
- Check row counts per workspace for index runs.
- Spot-check large directories and expected dotdirs.
- Confirm no accidental bulk cloud downloads were triggered.
- Report locked vaults, inaccessible paths, and dataless placeholders explicitly.

## Labeled Recipes

### Fragmented home backup recombination

Use when archives combine root tarballs with extracted `Users X` pieces. Assess archive inventory, extract root tarballs into the target, overlay real content directories from `Users X` via `rsync`, skip pure AppleDouble `._*` fragments unless needed, then verify expected dotdirs and user folders.

See `references/home-backup-recombination.md` for the original detailed recovery playbook.

### iCloud Documents and home-folder salvage

Use when native `~/Documents` is empty/partial but `~/Library/Mobile Documents/com~apple~CloudDocs/Documents` exposes metadata. Inventory resident vs dataless files, copy only resident bytes, and report placeholders separately. For browser/app state salvage, triage `~/Library` shallowly and rank Application Support buckets before copying all remaining state.

For stubborn iCloud Codex trees, retry materialisation deliberately: clear stale `find`/audit jobs, restart `bird`, run `brctl download`, inspect `brctl status` and `brctl log`, then run another resident-delta copy pass. If downloads remain at `0.0%`, direct `cp` hangs with a 0-byte destination, and logs show `NSCocoaErrorDomain` 4099/3072 or “finished downloading (cancelled)”, report the tree as currently wedged rather than merely waiting for space. See `references/icloud-codex-dataless-download-recovery.md`.

### Google Drive CloudStorage scanning

Use when indexing Drive without downloading everything. Scan under `~/Library/CloudStorage/GoogleDrive-<account>/`, quote paths with spaces such as `Other computers/My laptop`, retry transient empty FUSE listings, skip low-signal cache dirs, and write JSONL + SQLite entries.

See `references/google-drive-cloudstorage-scanning.md` for code skeletons and edge cases.

## Common Pitfalls

1. **Opening cloud files during inventory.** `open()` can hydrate Drive/iCloud placeholders and contaminate the local cache; metadata-only scans are safer.
2. **Calling dataless placeholders recovered.** A path is not proof of bytes. Report resident/downloadable files and placeholders separately.
3. **Inline extraction of very large tarballs.** Start tracked background jobs early for multi-GB archives.
4. **Unquoted paths with spaces.** Quote `My Drive`, `Other computers/My laptop`, and SMB mount paths.
5. **Over-parallelizing FUSE/cloud scans.** More workers can make Drive slower or trigger throttling; split roots but keep each root serial.
6. **Using `cp` for overlay restores.** Prefer `rsync -av` so interrupted work can be resumed safely.
7. **Treating locked vaults as empty data.** `.Encrypted` can return zero entries when locked; document and move on unless the user unlocks it.
8. **Leaving stale iCloud scans running.** Hung `find`/audit jobs against Mobile Documents can survive timeouts and keep later checks noisy or stuck. Before another iCloud attempt, list and kill only known stale recovery jobs from the current session.
9. **Assuming `brctl download` succeeded silently.** `brctl download` may return no useful output while materialisation remains stuck. Verify with `ls -ldO`, `brctl status`, logs, and a post-download resident-delta copy.

## Verification Checklist

- [ ] Source roots and target root were explicitly identified.
- [ ] Free space and path quoting risks were checked before large restores.
- [ ] Cloud/FUSE traversal avoided content reads unless copying was intended.
- [ ] Copies/restores are backed by rsync logs, tar exit status, or manifests.
- [ ] JSONL/SQLite row counts or source-vs-destination comparisons were checked.
- [ ] Dataless placeholders, locked vaults, permission failures, and skipped cache dirs were reported honestly.
