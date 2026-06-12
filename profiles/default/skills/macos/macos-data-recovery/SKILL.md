---
name: macos-data-recovery
description: Recover and verify macOS home-directory data, iCloud Documents placeholders, and high-value Library/Application Support state during migrations or salvage jobs.
tags:
  - macos
  - data-recovery
  - icloud
  - migration
  - backup
---

# macOS Data Recovery

Use this skill when recovering or salvaging a macOS home directory, external-disk backup, iCloud Documents tree, browser state, app state, or fragmented migration/archive output.

## Core principles

1. Inspect read-only first: report sizes, file counts, top-level depth, and obvious sparse/placeholder state before bulk copying.
2. Preserve useful state over neatness when the user is in recovery mode, but mark sensitive copied areas plainly.
3. Prefer `rsync -a` for restartable directory copies and manifest every copy.
4. Treat iCloud paths as metadata until resident bytes are proven.
5. Never call an iCloud-backed tree “complete” unless relative-path comparison plus dataless classification proves it.

## iCloud Documents salvage

Source is usually:

```bash
SRC="$HOME/Library/Mobile Documents/com~apple~CloudDocs/Documents"
```

Classify files with BSD flags:

```bash
find "$SRC" -type f ! -flags +dataless -print   # resident/downloadable now
find "$SRC" -type f  -flags +dataless -print   # placeholders/risk
```

Copy only resident files into clearly named folders such as:

```text
Documents_iCloud_remaining_resident_YYYYMMDD
ICLOUD_NEWLY_RESIDENT_YYYYMMDD_HHMMSS
ICLOUD_DELTA_FAST_YYYYMMDD_HHMMSS
```

Always report:

- destination
- manifest path
- copied size and file count
- resident vs dataless counts
- timeout status
- copy errors
- whether result is “not certified exhaustive”

See `references/icloud-delta-salvage.md` for the delta-check pattern after the user frees cloud space.

### Broad Home/Library iCloud pull assessment

If the user asks for a home-wide or Library-wide pull, do not assume `brctl download "$HOME"` or `brctl download "$HOME/Library"` is valid. Those roots may fail with “outside of any CloudDocs app library”. The practical broad Library approach is:

1. Enumerate `~/Library/Mobile Documents/*` app-library containers.
2. Count dataless files per container before the pull.
3. Run `brctl download` on each container root with bounded timeouts.
4. Count dataless files again and report positive deltas, not just whether `brctl` accepted commands.
5. Inspect recent `bird`, `cloudd`, and `fileproviderd` logs for `NSURLErrorDomain Code=-1003`, `NSURLErrorDomain/-1001`, `downloadCancelled(byUser: false)`, `libfssync.MaterializationError`, and `materializationFailed`.

Use `scripts/mobile-documents-appwide-pull-assess.sh` for this assessment and see `references/icloud-broad-pull-assessment.md` for interpretation notes.

### Alternate signed-in Mac materialisation

If the source Mac can list iCloud placeholders but materialisation fails, do not keep hammering that same FileProvider state. Check another Mac signed into the same iCloud account:

1. Verify the same `~/Library/Mobile Documents/...` paths exist on the alternate Mac.
2. Count dataless vs resident files on that Mac before acting.
3. For small priority containers, request each dataless file individually with `brctl download "$file"` rather than only requesting the folder root.
4. Wait, then copy resident file contents to the salvage volume with a manifest. For FileProvider/iCloud files, content-stream copying can work where `copy2` metadata-preserving copy fails with `EINVAL`; preserve mtime after writing, but do not let xattr/flag preservation block data salvage.
5. For very large folders, process in bounded batches and do delayed rechecks of files that were still dataless at first copy time.

Use `scripts/icloud-priority-content-copy.py` for small priority containers, `scripts/icloud-batch-materialize-copy.py` for large per-file batches, and `scripts/icloud-delayed-recheck-copy.py` for delayed materialisations. See `references/icloud-alternate-mac-materialization.md` for the recovery pattern and interpretation notes.

#### Large placeholder backlogs that partially materialise

When a large iCloud subtree such as Codex has thousands of dataless placeholders, repeated bounded batches can make progress even if each batch only materialises a fraction:

- Keep a JSONL manifest per batch with selected paths, `brctl` results, copied files, `still_dataless`, errors, and summary bytes.
- Prefer per-file `brctl download` requests over folder pulls; process in bounded batches (for example 5,000 paths) with a long enough wait window for CloudDocs/FileProvider to catch up.
- Track and optionally skip previously stubborn `still_dataless` paths so later batches probe fresh candidates first; if fewer fresh candidates remain, allow the script to fall back to old paths.
- After each batch, run a delayed recheck against that batch’s manifest before declaring those paths unrecovered. Some files become resident after the first copy pass.
- Always recount live dataless placeholders after the batch, because the total may drop more than the number copied immediately.
- Report destination, manifest, selected/copied/still/error counts, bytes copied, remaining dataless concentration by top-level folder/date, free space on the salvage volume, and whether another background batch is running.
- Do not call the recovered tree complete until the live dataless count is zero or the remaining placeholders are explicitly accepted as lost/deprioritised.

### Healthy signed-in Mac fallback

If the old/source Mac can see iCloud placeholders but materialisation fails after basic network reachability is fixed, switch to another healthy Mac signed into the same iCloud account before trying destructive FileProvider resets. On the healthy Mac:

1. Inspect the same `~/Library/Mobile Documents/...` paths.
2. Try targeted per-file `brctl download` on dataless files; broad folder pulls may no-op even when accepted.
3. Batch per-file requests, wait, then count dataless delta.
4. Copy recovered bytes to a salvage volume with a JSONL manifest.
5. For FileProvider/iCloud files, content-copy bytes instead of relying on metadata-preserving copy if `copy2`/xattr preservation raises `OSError(22)`.

Use `scripts/icloud_per_file_materialise_copy.py` for repeatable batched recovery and see `references/icloud-healthy-mac-per-file-materialisation.md` for details.

## High-value Library/Application Support pass

When `~/Library/Application Support` is huge, do not blindly copy everything first. Rank top-level folders by size and select high-value state:

- AI/dev agents: `Claude`, `Codex`, `Claude-3p`, conductor app bins
- editor/terminal state: `Sublime Text`, `iTerm2`, `Alfred`
- cloud/app state: `CloudDocs`, `Google`, `Microsoft`, `Slack`, `discord`, `BraveSoftware`
- user-specific apps the user names explicitly

Use timestamped destination groups and verify each copied folder with `du -sh` and `find ... -type f | wc -l`.

## Remote recovery over SSH

For an old Mac reachable over Tailscale/SSH:

- run discovery commands remotely
- keep copies on the attached salvage volume if present
- use tracked background jobs for very large copies
- verify from the remote machine against the mounted destination volume

## Pitfalls

- `compressed,dataless` files may show names, timestamps, and apparent sizes without bytes. A successful resident-file copy is not a full clone.
- iCloud can hang indefinitely during `find`, `du`, or copy. Use per-folder timeouts and keep partial deltas.
- Fresh macOS may not have GNU `timeout`; if relying on timeouts, prefer Python `subprocess.run(..., timeout=...)` around the whole command.
- A shell pipeline like `timeout find ... | wc -l` can produce misleading zero counts if the timeout command is missing or only part of the pipeline is killed.
- iCloud can expose a file path that disappears before copy. Record the error and keep successful files.
- FileProvider/iCloud content can materialise successfully on one signed-in Mac while another signed-in Mac still fails with `MaterializationError` or MMCS/CloudKit asset errors. Treat the failing Mac as useful for paths/metadata, then try another signed-in Mac for bytes.
- `brctl download <folder>` can return success but materialise nothing; per-file `brctl download <file>` may work, especially when paired with bounded batches and delayed rechecks.
- Metadata-preserving copy APIs can fail on FileProvider files with `OSError(22, Invalid argument)` even when file contents are readable. Fall back to streaming bytes (`open(src,'rb')` → `open(dst,'wb')`) and then restore timestamps.
- `.DS_Store` files often become resident before useful payloads; say when a delta is mostly metadata.

## Good final wording

Use terms like:

- “resident/downloadable files copied”
- “dataless placeholders remain”
- “not certified complete”
- “timed out while scanning, so not exhaustive”
- “got what was visible/resident/downloadable under the circumstances”
