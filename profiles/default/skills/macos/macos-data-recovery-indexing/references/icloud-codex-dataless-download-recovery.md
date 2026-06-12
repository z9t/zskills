# iCloud Codex dataless download recovery notes

Use when `~/Library/Mobile Documents/com~apple~CloudDocs/Documents/Codex` exposes many paths but many files remain `compressed,dataless`, especially after freeing iCloud storage.

## Practical sequence

1. Clean up stale scanners before retrying iCloud downloads. Old `find ... -flags +dataless` processes can hang for hours and confuse later checks.

```bash
pgrep -fl 'find /Users/.*/Library/Mobile Documents|icloud_.*audit|ICLOUD_DOCUMENTS_CHECK'
# Kill only known stale recovery/audit jobs from the current session.
```

2. Restart the iCloud Drive daemon, then request downloads:

```bash
killall bird 2>/dev/null || true
sleep 5
SRC="$HOME/Library/Mobile Documents/com~apple~CloudDocs/Documents/Codex"
brctl download "$SRC"
brctl status | grep -A3 -B2 '/Documents/Codex'
```

3. Wait briefly and test a known dataless file with `ls -ldO`; do not assume `brctl download` succeeded just because it returned no output.

4. Run a resident-delta copy pass after every retry. Copy only files that are no longer `dataless`, preserve relative paths, and compare against earlier delta folders to avoid duplicate salvage.

5. If a direct `cp` from a dataless file creates a 0-byte destination and hangs, kill it and remove the partial destination. That indicates materialisation is stuck, not that a usable file was copied.

6. Use diagnostics to distinguish “waiting” from “wedged”:

```bash
brctl log --last 5m -b | grep -iE 'error|fail|download|Codex|CKError|3072|4099'
fileproviderctl check -a "$SRC" -P
fileproviderctl repair -a "$SRC" -P
```

## Interpretation

- `brctl status` showing Codex items queued at `downloading:0.0%` for minutes, with logs containing `NSCocoaErrorDomain Code=4099`, `NSCocoaErrorDomain Code=3072`, or “finished downloading (cancelled)”, usually means FileProvider/iCloud is wedged, not merely short of local/cloud space.
- `fileproviderctl check/repair` reporting disk/FSSnapshot/FPSnapshot mismatches is useful evidence, but repair may not restore materialisation.
- Continue to report results as “resident/downloadable files copied”; never certify the Codex tree complete while `dataless` files remain or scans time out.

## Reporting language

Say exactly what was copied and what remains, e.g.:

- “post-brctl delta copied: 0 files”
- “resident seen: N; dataless seen: M; scan timed out”
- “iCloud exposed the path but the file was not actually fetchable”
- “Codex iCloud appears wedged until a healthier iCloud session / GUI nudge / sign-in refresh”
