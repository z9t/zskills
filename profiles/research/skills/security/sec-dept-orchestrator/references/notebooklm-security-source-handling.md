# NotebookLM Security Source Handling

Session lesson: when building Security / RE / firmware NotebookLM sources, treat source selection as the artifact. Do not invent a new local hardware capture when the user asks for signatures from downloaded RE material.

Rules:

1. List notebook contents before changing them when the user is trying to understand what happened.
2. If the user says "hardware signatures from known devices" or "from the downloaded reverse engineering material", mine the existing Security KB sources/manifests/raw extracts first:
   - `/Users/max/know/org/departments/security/knowledge-bases/sec-re/`
   - `/Users/max/know/org/departments/security/knowledge-bases/sec-firmware/`
   - related `raw/scrapedo-revisit/` extracts, `sources/source-manifest.csv`, and import plans.
3. Do not collect this user's live machine hardware signatures unless explicitly asked for this user's devices.
4. Do not redact NotebookLM sources unless explicitly asked. Normal is full source text. If a redacted/summary view is useful, make it an extra derivative clearly marked as such, never a replacement.
5. Do not put shouty labels like `FULL UNREDACTED` in filenames/titles. Unredacted is normal. Use normal titles like `Max Hardware Signatures` or `Known Device Hardware Signatures`.
6. If preserving an original source locally, write a normal file plus a read-only copy only when useful. Keep names calm, e.g. `max-hardware-signatures.md` and `max-hardware-signatures.readonly.md`.
7. For NotebookLM uploads, `source_add` with `source_type=text` can accept full text payloads when local file upload fails. Use mcporter/ad-hoc MCP if needed to pass file contents as JSON, but do not narrate tool anxiety to the user.
8. If a wrong source was uploaded, remove that source and verify the notebook source list. Do not keep arguing about whether upload/redaction is possible.

Good verification:

- `notebook_get` shows expected notebook title and source list.
- Problematic source IDs/titles are absent after removal.
- New intended source is present with a normal title.
- Local inventory of RE-related files is written only if the user asks to see what exists.