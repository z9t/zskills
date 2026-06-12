# M2 Documents → attached HDD salvage, May 2026

Session-specific reference for a time-critical Mac return/wipe where iCloud Drive Documents existed mostly as CloudDocs/dataless placeholders.

## Topology

- Remote Mac to wipe/return: `m2.local`, user `z9t`.
- Attached destination disk on that Mac: `/Volumes/MAC` (HFS+, ~932 GiB, plenty free).
- iCloud Documents path on both Macs: `~/Library/Mobile Documents/com~apple~CloudDocs/Documents`.
- Priority roots: `Code`, `Codex`, and then broader Documents/deep folder skeletons.

## What worked

Best final result came from the current Mac after freeing local space, streamed over SSH to the HDD attached to m2:

- Destination root: `/Volumes/MAC/M2_Documents_Salvage_20260520_191213`.
- Main successful folder: `AFTER_FREE_SPACE_Code_Codex_from_current_mac`.
- Final verified size: 8.1G main Code/Codex salvage; 9.7G total salvage root.
- Main counts: 55,909 files, 12,269 dirs.
- Breakdown: Code 937M, Codex 7.1G.

Why it worked: freeing current-Mac space from ~11G to ~57G made CloudDocs enumeration/hydration much healthier. Chunked remote tar continued through many CloudDocs timeouts and preserved partial landed files.

## What did not work well

Direct m2 → attached HDD was theoretically ideal but low-yield because m2's CloudDocs client exposed mostly `compressed,dataless` placeholders and did not hydrate promptly. A `ditto --rsrc --extattr --nocache` pass stayed around 64K / 8 files after hours.

One huge rsync/tar or alphabetical Documents pass was bad for the deadline:

- stock macOS rsync lacks some modern flags such as `--protect-args`;
- monolithic traversal can block on CloudDocs before saving much;
- alphabetical full Documents spent time on Books before Code/Codex.

## Effective workflow

1. Verify source/destination/free-space:

```bash
df -h / "$HOME/Library/Mobile Documents/com~apple~CloudDocs"
ssh z9t@m2.local 'df -h /Volumes/MAC; du -sh /Volumes/MAC/M2_Documents_Salvage_* 2>/dev/null || true'
```

2. Prioritise Code/Codex explicitly, not full Documents alphabetical order.

3. Free tens of GB on the Mac doing hydration if it is near full. Do not delete iCloud Drive content; delete local non-iCloud junk or remove downloads only.

4. Run chunked current-Mac → remote-HDD transfer. Use `scripts/icloud_chunked_remote_salvage.py`:

```bash
python3 ~/.hermes/skills/icloud-indexer/scripts/icloud_chunked_remote_salvage.py \
  --src "$HOME/Library/Mobile Documents/com~apple~CloudDocs/Documents" \
  --remote z9t@m2.local \
  --dest /Volumes/MAC/M2_Documents_Salvage_YYYYMMDD_HHMMSS/AFTER_FREE_SPACE_Code_Codex_from_current_mac \
  --roots Code Codex \
  --chunk-size 50 \
  --hydrate-wait 3 \
  --chunk-timeout 240
```

5. Resume after crashes from the next chunk:

```bash
python3 ~/.hermes/skills/icloud-indexer/scripts/icloud_chunked_remote_salvage.py \
  --src "$HOME/Library/Mobile Documents/com~apple~CloudDocs/Documents" \
  --remote z9t@m2.local \
  --dest /Volumes/MAC/M2_Documents_Salvage_YYYYMMDD_HHMMSS/AFTER_FREE_SPACE_Code_Codex_from_current_mac \
  --roots Codex \
  --start-chunk 481 \
  --chunk-size 50
```

6. Keep a parallel low-risk resident/skeleton pass if useful, but judge by actual growth (`du`, file counts). Stop low-yield jobs before ejecting.

7. Final verify/eject:

```bash
ssh z9t@m2.local 'sync; du -sh /Volumes/MAC/M2_Documents_Salvage_YYYYMMDD_HHMMSS; diskutil eject /Volumes/MAC'
```

## Pitfalls captured

- Destination disk free space does not solve hydration if the source Mac's CloudDocs cache is disk-starved.
- Direct local-to-HDD copy on the return Mac is not automatically best; it depends on that Mac's iCloud client hydrating files.
- Keep temp chunk-list files tiny and delete them; a near-full `/tmp` can crash an otherwise successful run with `Errno 28 No space left on device`.
- Treat `tar: lseek(SEEK_HOLE) failed: Operation timed out` as a chunk failure, not a reason to abandon the whole run.
- Final report should separate main successful Code/Codex copy from earlier duplicate/partial folders so the user knows what to trust.
