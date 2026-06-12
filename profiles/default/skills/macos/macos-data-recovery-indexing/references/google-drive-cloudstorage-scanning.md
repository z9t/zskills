# Google Drive CloudStorage Scanning Session Notes

## Scope

Scan and index Google Drive on macOS through the CloudStorage FUSE mount without hydrating on-demand files.

Typical root:

```text
~/Library/CloudStorage/GoogleDrive-<account>/
  My Drive/
  Other computers/<hostname>/
  .Encrypted/
  .Trash/
```

## Safe traversal

Use `os.scandir()` and `entry.stat(follow_symlinks=False)`. Do **not** open files during inventory; content reads can trigger downloads.

Retry empty directory listings a few times because Drive FUSE can transiently return no entries for content dirs.

```python
import os, time
RETRY_DELAYS = (1, 3, 9)

def listdir_retry(p):
    for i, delay in enumerate((0,) + RETRY_DELAYS):
        if delay:
            time.sleep(delay)
        try:
            entries = list(os.scandir(p))
            if entries or i == len(RETRY_DELAYS):
                return entries
        except (FileNotFoundError, PermissionError, OSError):
            return []
    return []
```

## Manifest row fields

Write JSONL before SQLite ingestion:

- `path`
- `kind`: file, dir, link
- `size` for files
- `mtime` as UTC ISO8601
- `depth`
- `parent`
- `root` / workspace

Then insert into fleet SQLite table `entries(host, workspace, path, basename, parent, size, kind, mtime, depth)` with indexes on basename, basename+size, path, and size.

Generate timestamps in the shell before launching background jobs:

```bash
TS=$(date -u +%Y%m%dT%H%M%SZ)
```

## Edge cases

- `.Encrypted` may return zero entries when locked; accept/report rather than looping forever.
- `Other computers/My laptop` contains spaces; quote paths consistently.
- `Cache_Data` directories are low-signal and can dominate partial scans; skip by name.
- Old mounted instances with date suffixes may no longer exist; skip absent roots.
- Run serially per Drive instance; too much parallelism slows FUSE down.

## Verification

```bash
sqlite3 ~/manifests/fleet/latest/deep/fleet-index.sqlite \
  "SELECT workspace, COUNT(*) FROM entries WHERE workspace LIKE 'GoogleDrive-%' GROUP BY workspace;"
```
