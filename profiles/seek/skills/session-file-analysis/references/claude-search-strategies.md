# Claude Desktop Search Strategies

Absorbed from the now-archived `claude-session-extraction` skill.

## Storage Locations Summary

Claude Desktop (macOS) stores data in FOUR separate locations under `~/Library/Application Support/Claude/`:

1. **claude-code-sessions/** — Electron app sessions (session metadata `.json` + project transcripts `.jsonl`)
2. **local-agent-mode-sessions/** — Agent mode sessions (same structure)
3. **IndexedDB/** — Web app conversation drafts (LevelDB, richest data)
4. **Local Storage/leveldb/** — Settings + project paths

## Search by Topic

```bash
# Search ALL Claude storage for keywords
for dir in "IndexedDB/https_claude.ai_0.indexeddb.leveldb" \
          "Local Storage/leveldb" \
          "claude-code-sessions" \
          "local-agent-mode-sessions"; do
  find "$HOME/Library/Application Support/Claude/$dir" -type f \
    -exec strings {} \; 2>/dev/null | grep -iE "keyword1|keyword2"
done
```

## Search by Conversation Title

Session metadata files (`.json`) in `claude-code-sessions/` contain titles.
Parse with Python to list all sessions:

```python
import os, json, glob
base = os.path.expanduser(
    '~/Library/Application Support/Claude/claude-code-sessions/'
    '<user-uuid>/<org-uuid>/'
)
for f in glob.glob(os.path.join(base, 'local_*.json')):
    with open(f) as fh:
        data = json.load(fh)
    if isinstance(data, dict):
        print(f"{data.get('createdAt','?')[:10]} | {data.get('title','?')}")
```

## For Full Conversation Export

The `.jsonl` files in `projects/` subdirectories contain the actual messages.
Each line is a JSON object with `type: user/assistant/tool_result`.
Parse and reconstruct conversation threads.

## Pitfalls

- **IndexedDB log file rotates.** Most recent data in `.log` file, not `.ldb` files
- **Conversation reconstruction is lossy.** Drafts in IndexedDB may not match final conversation. `.jsonl` files are more reliable.
- **User UUIDs change per install.** Use `find` to locate the right directories.
- **Don't assume conversations.json exists.** Claude doesn't export this way.
- **Claude Code sessions ≠ Claude Desktop sessions.** They live in different directories. Check both.
