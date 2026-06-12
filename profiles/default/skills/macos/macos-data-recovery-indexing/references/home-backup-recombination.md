# Home Backup Recombination Session Notes

## Scope

Recombine a fragmented home directory from root tarballs and extracted `Users X` directories produced during migration/archive workflows.

Sources usually include:

- Root tarballs named like `phase2_home_private__dot_hermes.tar`; extract directly to the target tree.
- Extracted directories named `Users`, `Users 2`, `Users 3`, etc.; each may contain partial user content under a subdirectory such as `z9t/`.

## Workflow

1. Assess archive structure and target free space.
2. Inventory `Users X` fragments to identify real directories versus sparse AppleDouble `._*` files.
3. Extract root tarballs into the restored root.
4. Overlay real extracted fragments with `rsync -av`.
5. Verify expected folders/dotdirs and compare manifests if possible.

Inventory helper:

```bash
for d in "/path/to/TAR_ARCHIVES/Users"*; do
  echo "=== $(basename "$d") ==="
  ls -la "$d/z9t/" 2>&1 | grep -v '^total\|^d\|^ls:'
done
```

Large extractions should run as tracked background jobs with completion notification; avoid waiting for multi-GB tarballs inline.

Overlay example:

```bash
rsync -av "/path/to/TAR_ARCHIVES/Users 14/z9t/.hermes/" "/path/to/restored/Users/max/.hermes/"
```

## iCloud/Documents salvage extension

When `~/Documents` is empty/partial but `~/Library/Mobile Documents/com~apple~CloudDocs/Documents` exposes paths, distinguish resident bytes from `compressed,dataless` placeholders. Copy resident files only, write a manifest, and report placeholders as not fully recovered.

For wider home recovery, inventory `~/Library` shallowly, preserve useful browser/app state where authorised, and rank large Application Support buckets before copying everything.

## Pitfalls

- Do not re-extract `Users X` directories as tar; they are already extracted fragments.
- Do not call iCloud-backed data intact without resident-byte proof.
- Do not use `cp` for overlay restores; `rsync -av` is safer and restartable.
- Limit parallel tar extractions to avoid I/O thrash.
- Verify target free space before extracting large home dirs.
