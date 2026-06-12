# iCloud alternate-Mac materialisation pattern

Use when a source Mac shows iCloud/FileProvider placeholders but cannot materialise bytes reliably.

## When to switch away from the source Mac

Signals that the source Mac is not the best byte source:

- `brctl download` accepts paths but dataless counts do not fall.
- Logs show FileProvider/CloudKit materialisation failures such as:
  - `libfssync.MaterializationError`
  - `materializationFailed`
  - `downloadCancelled(byUser: false)`
  - CloudKit/MMCS asset errors after DNS/HTTPS reachability is fixed.
- Another signed-in Mac can see the same iCloud containers.

Treat the failing Mac as a metadata/path index. Use the healthier signed-in Mac as the downloader.

## Network blocker first

Before blaming FileProvider state, verify CloudKit reachability:

```bash
scutil --dns
dscacheutil -q host -a name gateway.icloud.com
curl -Iv https://gateway.icloud.com/
curl -Iv https://setup.icloud.com/
route get gateway.icloud.com
```

VPNs can route iCloud through `utun*` and break DNS/HTTPS. If DNS/HTTPS is broken, fix that first; then retest one targeted file.

## Small priority containers

For priority app containers under `~/Library/Mobile Documents`, prefer per-file materialisation:

```bash
find "$container" -xdev -type f -flags +dataless -print > dataless.txt
while IFS= read -r f; do brctl download "$f"; done < dataless.txt
sleep 60
find "$container" -xdev -type f -flags +dataless -print | wc -l
```

After files become resident, copy file contents to the salvage volume with a manifest. Do not rely on metadata-preserving copy if it fails; stream bytes instead and preserve timestamps.

## Large folders

For tens of thousands of files (for example a large Codex/iCloud Documents folder):

1. Count dataless files.
2. Select a bounded batch (1k–5k is usually more stable than 10k+).
3. Run `brctl download` per selected file.
4. Wait 2–4 minutes.
5. Copy only files that are no longer dataless.
6. Record still-dataless selected files.
7. Recheck the still-dataless list later; some files materialise after the first copy pass.
8. For subsequent passes, skip previously stubborn files until easier files are exhausted.

Interpretation: a successful batch is measured by dataless count delta and copied bytes/files, not by `brctl` exit status.

## Copy caveat

FileProvider files may be readable but fail with metadata-preserving copy operations, e.g. `OSError(22, 'Invalid argument')` from `shutil.copy2`. Use a content-stream copy:

```python
with open(src, 'rb') as fsrc, open(dst, 'wb') as fdst:
    shutil.copyfileobj(fsrc, fdst, length=1024 * 1024)
os.utime(dst, (os.stat(src).st_atime, os.stat(src).st_mtime))
```

This preserves useful bytes and timestamps without letting xattrs/flags block recovery.

## Reporting

Always report:

- source Mac and alternate Mac roles
- destination and manifest paths
- pre/post dataless counts
- copied files and bytes
- still-dataless counts
- whether the output is resident-byte salvage, not a certified complete iCloud clone
