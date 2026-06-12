# iCloud recovery: healthy-Mac per-file materialisation

Session lesson: when an old Mac can see iCloud placeholders but FileProvider materialisation fails, another Mac signed into the same iCloud account may still materialise the same paths successfully.

## Pattern

1. On the failing Mac, preserve path metadata and priority lists; do not keep hammering broad `brctl` pulls.
2. On a healthy signed-in Mac, inspect the matching `~/Library/Mobile Documents/...` containers.
3. Broad folder `brctl download <large-folder>` may be accepted but produce no dataless delta.
4. Per-file `brctl download <dataless-file>` can succeed where broad folder pulls do not.
5. Batch per-file materialisation in bounded chunks, wait, then count `-flags +dataless` again.
6. Copy only files that are no longer dataless into a clearly named salvage directory with a JSONL manifest.

## Commands / checks

Classify resident vs placeholders:

```bash
find "$PATH" -xdev -type f -flags +dataless -print
find "$PATH" -xdev -type f ! -flags +dataless -print
```

Request one file:

```bash
brctl download "$FILE"
sleep 60
stat -f '%Sf %z %N' "$FILE"
```

## Copy pitfall

`shutil.copy2()` can fail on iCloud/FileProvider files with `OSError(22, 'Invalid argument')` due to metadata/xattr preservation even after the file is materialised. For salvage, copy file bytes (`open(..., 'rb')` to `open(..., 'wb')`) and then apply basic `os.utime`; record source flags in the manifest. Preserve useful bytes over perfect metadata.

## Interpretation

- A successful `brctl` exit code means only that the request was accepted.
- The useful metric is dataless delta plus successfully copied byte count.
- `size 0` after dataless clears may be legitimate for some files; verify by flags, not just size.
- If a large folder has tens of thousands of dataless files, recover in batches and report partial completion rather than waiting for a single exhaustive pass.
