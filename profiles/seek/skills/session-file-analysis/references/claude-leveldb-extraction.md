# Claude IndexedDB LevelDB Extraction

When Claude Code `.jsonl` transcripts are sparse or absent, the Claude web app's
IndexedDB LevelDB store often contains rich draft messages and conversation fragments.

## Locations

| Store | Path | Contents |
|-------|------|----------|
| IndexedDB | `~/Library/Application Support/Claude/IndexedDB/https_claude.ai_0.indexeddb.leveldb/` | Draft messages (unsent), conversation state |
| Local Storage | `~/Library/Application Support/Claude/Local Storage/leveldb/` | Settings, project paths, metadata (~60MB typical) |
| Session Storage | `~/Library/Application Support/Claude/Session Storage/` | Active session data, smaller |

## Extraction Method (no plyvel required)

`plyvel` needs native compilation (LevelDB C++ lib) and often fails. Use `strings` instead:

### 1. Extract draft message text

```bash
# NOTE: .log and .ldb filenames (000146.log, 040076.ldb) are auto-incrementing
# and change between sessions. Always use shell globs:
DB=~/Library/Application\ Support/Claude/IndexedDB/https_claude.ai_0.indexeddb.leveldb
strings "$DB"/*.log \
  | grep -oE '"text":"[^"]{30,300}"' \
  | sed 's/"text":"//;s/"$//' \
  | sort -u
```

This pulls out the `tipTapEditorState` draft content. Each draft is a JSON blob with
`state.tipTapEditorState.content` — an array of paragraph nodes containing the draft text.

### 2. Extract structured data (titles, projects, models)

```bash
strings ~/Library/Application\ Support/Claude/Local\ Storage/leveldb/040076.ldb \
  | grep -oE '"(title|model|sessionId|projectName|cwd)":"[^"]*"' \
  | sort -u
```

### 3. Find project file paths

```bash
strings ~/Library/Application\ Support/Claude/Local\ Storage/leveldb/*.ldb \
  | grep -oE '/Users/[a-z]+/[^"]+' \
  | sort -u \
  | grep -v 'Library/'
```

## What you get from each store

### IndexedDB (.log file — most recent)
- Draft messages the user typed but DIDN'T send — voice dictation artifacts, half-finished thoughts
- Last-edited timestamp per draft (`updatedAt` in epoch ms)
- Rich context about user frustrations and preferences

### Local Storage (.ldb files)
- Project directory paths (e.g., `~/Dropbox/!Master_home_energy`)
- Recent conversation titles
- Model preferences

### Claude Code Sessions (.json metadata)
- Session titles, models, timestamps, working directories
- NO full transcripts — those are in separate `.jsonl` files under `.claude/projects/`

## When to use this

- External session analysis where `.jsonl` transcripts are missing or incomplete
- Understanding user intent from drafts they never sent
- Reconstructing project context when the user's working directory has clues but no session files

## Caveats

- LevelDB files are binary — `strings` output is lossy and can include binary artifacts
- Draft timestamps are in epoch milliseconds, not seconds
- The `.log` file is the write-ahead log — it contains the most recent writes
- `.ldb` files are compacted sorted tables — older but more stable data
- Delete markers in the log may cause duplicates in `strings` output (use `sort -u`)
- **Filenames are dynamic**: `.log` and `.ldb` filenames (e.g. `000146.log`, `040076.ldb`) auto-increment and change between sessions. Always use shell globs (`*.log`, `*.ldb`) — never hardcode specific numbers.

## Alternative: Live Capture via MITM Proxy

When post-hoc extraction is insufficient (conversations were never saved to IndexedDB, or
you need FULL transcripts with tool calls), use a local MITM proxy to capture Claude Desktop's
API traffic in real-time:

1. Install mitmproxy: `brew install mitmproxy`
2. Trust the CA cert in system keychain
3. Launch Claude Desktop with: `--ignore-certificate-errors --proxy-server=http://localhost:8080`
4. Filter for `api.anthropic.com/v1/messages` in the proxy addon
5. Store conversations as `.jsonl` files

Implementation template at `~/Documents/Code/claude-capture/` — plan.md, capture_proxy.py,
launch_capture.sh, extract_conversations.py. Same pattern works for ChatGPT/Codex
(filter for `api.openai.com/v1/chat/completions`).
