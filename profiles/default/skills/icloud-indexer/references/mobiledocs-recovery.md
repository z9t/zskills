# iCloud Mobile Documents recovery probes

Use this when checking whether a Mac's Documents folder exists in iCloud Drive / Mobile Documents, especially during recovery work.

## Paths to check

On modern macOS, the iCloud Drive Documents folder is usually:

```bash
$HOME/Library/Mobile Documents/com~apple~CloudDocs/Documents
```

Also inspect:

```bash
$HOME/Library/Mobile Documents/com~apple~CloudDocs
$HOME/Library/CloudStorage
```

On a remote Mac over SSH, quote the Mobile Documents path because of the space:

```bash
ssh user@host.local 'ls -ld "$HOME/Library/Mobile Documents/com~apple~CloudDocs/Documents"'
```

## Size: allocated vs apparent

iCloud often stores placeholders locally. Always report both:

```bash
p="$HOME/Library/Mobile Documents/com~apple~CloudDocs/Documents"
/usr/bin/du -sh "$p"       # allocated local disk usage
/usr/bin/du -sh -A "$p"    # apparent logical size, including dataless placeholders
/bin/ls -lO "$p" | sed -n '1,80p'
```

Interpretation:

- `compressed,dataless` files are cloud-only/offloaded placeholders.
- A folder can show tiny allocated size (e.g. MB) but large apparent size (e.g. GB) because most content is in iCloud.
- Do not download/evict/copy large cloud-only trees without user approval.

## Deep read-only completeness probe

Avoid shallow `maxdepth` scans for recovery. Use recursive counting with timeout/limits where needed and report depth:

```bash
python3 - <<'PY'
from pathlib import Path
import os
root=Path.home()/'Library/Mobile Documents/com~apple~CloudDocs/Documents'
files=dirs=bytes_=0; deepest=0; deepest_paths=[]
for dp, dns, fns in os.walk(root):
    dirs += len(dns); files += len(fns)
    rel=Path(dp).relative_to(root)
    depth=0 if str(rel)=='.' else len(rel.parts)
    if depth > deepest:
        deepest=depth; deepest_paths=[dp]
    elif depth == deepest and len(deepest_paths) < 5:
        deepest_paths.append(dp)
    for f in fns:
        try: bytes_ += (Path(dp)/f).lstat().st_size
        except Exception: pass
print('files', files)
print('dirs', dirs)
print('apparent_bytes', bytes_)
print('deepest_depth', deepest)
print('\n'.join(deepest_paths))
PY
```

## Reporting style

For recovery work, keep it read-only first and report:

- exact path found
- allocated size
- apparent size
- file count
- dir count
- deepest depth and examples
- whether files are dataless/cloud-only
