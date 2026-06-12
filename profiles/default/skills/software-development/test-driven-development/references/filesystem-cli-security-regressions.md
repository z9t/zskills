# Filesystem CLI security regression recipes

Use these when testing local CLIs that store manifests, inbox pointers, decoded payloads, attachments, or content-addressed blobs. These are regression patterns, not project-specific requirements.

## Inbox/index pointers are untrusted

Risk: a listing command reads an inbox pointer like `{ "manifest_path": "/tmp/evil.json" }` and loads arbitrary JSON outside the canonical store.

Test shape:

```sh
mkdir -p "$ROOT/inbox/victim"
printf '{"id":"msg_20260101_000000_deadbeef","manifest_path":"%s"}\n' "$ROOT/outside.json" \
  > "$ROOT/inbox/victim/msg_20260101_000000_deadbeef.json"
printf '{"id":"msg_20260101_000000_deadbeef","summary":"EXTERNALLEAK"}\n' > "$ROOT/outside.json"
if cli --root "$ROOT" list --for victim | grep -q EXTERNALLEAK; then
  echo "FAIL: list trusted unsafe inbox manifest_path" >&2
  exit 1
fi
```

Expected implementation: validate the pointer filename/id, ignore stored paths for lookup, and derive the manifest path from `root/messages/<id>/manifest.json`.

## Content-addressed store poisoning

Risk: a pre-existing object at `store/sha256/<digest>` is a symlink or wrong file. The CLI computes digest from the submitted source but copies/links the poisoned store object into the message.

Test shape:

```sh
digest=$(sha256sum "$ARTIFACT" | awk '{print $1}')
store="$ROOT/artifact_store/sha256/${digest:0:2}/${digest:2:2}/$digest"
mkdir -p "$(dirname "$store")"
printf 'secret\n' > "$ROOT/secret.txt"
ln -s "$ROOT/secret.txt" "$store"
if cli --root "$ROOT" send --attach "$ARTIFACT" >/tmp/out 2>&1; then
  echo "FAIL: poisoned store object was accepted" >&2
  exit 1
fi
```

Expected implementation: refuse symlinks, verify existing objects are regular files, verify their sha256 equals the address, and avoid following symlinked parent paths.

## Hardlink mutability in evidence stores

Risk: hardlinking per-message artifacts to a canonical content store makes the supposedly immutable store writable through any message artifact path; editing one message corrupts the store and sibling messages.

Test shape:

1. Send the same attachment twice with link mode.
2. Modify the first message's artifact path.
3. Assert the second message artifact and canonical store did not change.

Safer implementation: use regular copies, copy-on-write/reflinks where supported and verified, or mark link mode as copy-fallback. Do not use writable hardlinks for canonical evidence.

## Terminal safety still applies

For every manifest-controlled field printed to a terminal, include tests with CR/LF/TAB/control characters and long strings. Fail only on injected line starts (e.g. `^INJECTED-`) so sanitized inline text is allowed.
