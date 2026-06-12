# iCloud delta salvage after cloud-space changes

Use this when the user frees iCloud storage and asks whether `compressed,dataless` files have “come down from heaven”.

## Goal

Run an incremental resident-byte check over the iCloud Documents tree, copy only newly resident files into a clearly named delta folder, and report remaining dataless placeholders separately. Do not claim completeness if `find` times out or iCloud stalls.

## Pattern

1. Source is usually:

```bash
SRC="$HOME/Library/Mobile Documents/com~apple~CloudDocs/Documents"
```

2. Compare against prior salvage roots before copying, especially:

- `ICLOUD_NEWLY_RESIDENT_*`
- `Documents_iCloud_remaining_resident_*`
- `Documents_from_current_mac_iCloud_resident`
- `AFTER_FREE_SPACE_Code_Codex_from_current_mac`
- `Priority_Code_Codex_from_current_mac_iCloud_*`
- `Documents`

3. Copy into a new timestamped delta folder, never overwrite a previous attempt:

```text
$SALVAGE_ROOT/ICLOUD_DELTA_FAST_YYYYMMDD_HHMMSS
```

4. For each important top-level folder, count resident and dataless separately:

```bash
find "$SRC/Books" -type f ! -flags +dataless -print
find "$SRC/Books" -type f  -flags +dataless -print
```

5. Use timeouts around per-folder scans. iCloud can hang indefinitely on placeholders. If a folder times out, preserve any files already copied and report the scan as not exhaustive.

## Useful target order

When time is short, check the historically high-value/churn-heavy folders first:

- `Books`
- `Codex`
- `Code`

## Reporting language

Use short, explicit status lines:

- “newly copied: N files / X MB”
- “still dataless: N”
- “timed out while scanning: yes/no”
- “not certified exhaustive” when any timeout happened

## Pitfalls from the recovery session

- A broad all-tree delta checker can spend most of its time building comparison sets or hanging on iCloud. Keep a fast path for selected top-level folders.
- A pipeline like `timeout find ... | wc -l` may only time out the `find` process depending on shell/platform; prefer a Python subprocess timeout around the entire command, or avoid relying on `timeout` because fresh macOS may not have GNU `timeout`.
- `find` may return zero lines if interrupted or killed; do not interpret that alone as “nothing exists”. Spot-check with `ls -ldO` samples when counts look suspicious.
- iCloud can expose a path and then fail at copy time because the file vanished or was not actually fetchable. Record copy errors but keep the successful delta.
- `.DS_Store` files often become resident before useful payloads. Report if a delta is mostly metadata/noise.

## Minimal verification

After copy:

```bash
du -sh "$DEST"
find "$DEST" -type f | wc -l
find "$DEST" -type f | sed "s#^$DEST/##" | sort > "$MANIFEST"
```

The final answer should include destination, manifest, total copied, top-level breakdown, remaining dataless counts, timeout status, and copy errors.
