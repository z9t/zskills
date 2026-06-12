---
name: session-file-analysis
description: Parse Claude/Codex/Hermes session files from external sources (not your own
---
name: session-file-analysis
description: "Parse Claude/Codex/Hermes session files from external sources (not your own $HOME) and generate knowledge/eval digests with SOOP classification. Use when you need to analyse another agent's or another machine's session data. Also covers querying the local Hermes state.db for session retrieval."
---

# Session File Analysis

Analyze session files from Claude, Codex, and Hermes agents — both JSON files and the SQLite state.db store.

## Data Sources

### Claude Code — Three Storage Locations

Claude Code stores session data in THREE separate directories under `~/Library/Application Support/Claude/`:

**1. `claude-code-sessions/<account>/<device>/local_*.json`** — Session metadata (NOT full transcripts). Each file is a JSON dict with: `sessionId`, `title`, `model`, `cwd`, `createdAt`, `lastActivityAt`. Models found in the wild: `claude-sonnet-4-6`, `claude-opus-4-7`. This is the best source for per-session model attribution — the JSONL transcripts lack it.

**2. `local-agent-mode-sessions/<account>/<device>/local_*.json`** — Same format as claude-code-sessions. Agent-mode sessions have an `initialMessage` field and `hostLoopMode` set. They also have `.jsonl` project transcripts under `.claude/projects/<encoded-path>/`.

**3. `IndexedDB/https_claude.ai_0.indexeddb.leveldb/`** — LevelDB store for the Claude web app. Contains DRAFT messages (unsent) as JSON blobs in the `state.tipTapEditorState` field. Extractable with `strings` on the `.log` and `.ldb` files. The `.log` file is the write-ahead log (most recent data); `.ldb` files are compacted tables. Valuable for understanding user intent even when messages were never sent.

Extraction technique for LevelDB when `plyvel` isn't available:
```bash
# Extract draft messages from IndexedDB LevelDB
strings ~/Library/Application\ Support/Claude/IndexedDB/https_claude.ai_0.indexeddb.leveldb/000146.log | grep -oE '"text":"[^"]{30,300}"' | sed 's/"text":"//;s/"$//' | sort -u
```

**4. `Local Storage/leveldb/`** — Additional LevelDB store (can be 60MB+) with conversation metadata and project file paths (e.g., `~/Dropbox/!Master_home_energy`).

### Hermes state.db (SQLite — primary store)
- Location: `~/.hermes/profiles/<name>/state.db`
- Table: `sessions` (one per conversation), `messages` (one per turn)
- FTS5 table: `messages_fts` for full-text search
- Column schema for sessions: `id`, `source`, `user_id`, `model`, `title`, `message_count`, `started_at` (epoch), `ended_at`, `end_reason`, plus cost tracking columns
- Column schema for messages: `session_id`, `role`, `content`, `tool_calls`

### Hermes JSON session files (secondary)
- Location: `~/.hermes/sessions/session_<id>.json`
- Written when `sessions.write_json_snapshots: true`
- Human-readable, good for external processing

## Querying the state.db

```sql
-- Find sessions by topic (FTS5)
SELECT DISTINCT s.id, s.title, s.message_count
FROM sessions s
JOIN messages m ON s.id = m.session_id
JOIN messages_fts ON messages_fts.rowid = m.rowid
WHERE messages_fts MATCH 'keyword'
ORDER BY s.started_at DESC
LIMIT 10;

-- Get last N messages from a session
SELECT m.rowid, m.role, substr(m.content, 1, 200)
FROM messages m
WHERE m.session_id = '<session-id>'
ORDER BY m.rowid DESC
LIMIT 30;

-- Find sessions with no proper close
SELECT id, message_count FROM sessions WHERE end_reason IS NULL ORDER BY started_at DESC;
```

## Resume vs Search

- `hermes chat --resume <id>` resumes a session (reads from state.db)
- `hermes sessions browse` — interactive picker
- `hermes-session-search` — CLI tool at ~/.local/bin/hermes-session-search for keyword search
— another user's `~/.claude`, a backup tarball, a copied `~/.codex/sessions/`
directory. Classify sessions as SOOP/no-SOOP/unknown, extract tool usage,
token consumption, and project associations.

## When to use

- Analysing another user's/agent's session history
- Auditing a fleet of agents from exported session files
- Ingesting external session data for cross-user comparison
- "What was agent X doing on machine Y?" — any external session forensics

## When NOT to use

- Analysing your own sessions — use the cron-based `session_files_parse run` pipeline instead
- Live session monitoring — this is offline/forensic

## Approach

### 1. Use `telemetry_extract` adapters directly (not CLI)

The `telemetry_extract` package at `~/Documents/SessionFiles/telemetry_extract/` has
adapters for Claude, Codex, and Hermes session formats. Import them programmatically
to point at arbitrary directories:

```python
from telemetry_extract.adapters.stubs import ClaudeCodeAdapter
from telemetry_extract.models import ExtractionRoots, SourceArtifact

adapter = ClaudeCodeAdapter()
roots = ExtractionRoots(roots=(Path("/external/.claude/projects"),))
for artifact in adapter.discover(roots):
    for event in adapter.parse(artifact):
        # event is a TelemetryEvent dict
```

### 2. Session formats

- **Claude Code**: Project sessions are `.jsonl` files under `.claude/projects/<encoded-path>/`.
  Each line is a JSON record with `type`, `message`, `attachment`, `sessionId`, `cwd`, `timestamp`.
  Standalone session stubs are `.json` files under `.claude/sessions/` (metadata only).
  Pitfall: model info is NOT stored in the JSONL records — it's in system messages or absent.

- **Codex**: `.jsonl` files under `.codex/sessions/`. Records have `type` (`session_meta`, `event_msg`)
  with `payload` containing `id`, `cwd`, `timestamp`.

- **Hermes**: `session*.json` files or SQLite `.db` files under `.hermes/sessions/`.

### 3. Classify sessions

Use the standard SOOP/task detection patterns:

```python
SOOP_RE = re.compile(r'(?i)(?:#(?:eval|know|dev|ops|mail|design)?_?soop\b|...)')
TASK_RE = re.compile(r'(?i)\b(?:add|build|check|create|fix|implement|review|...)\b')
```

A session is SOOP if any user message matches SOOP_RE, no-SOOP if task-like but no SOOP markers,
unknown otherwise.

### 4. Output shape

Generate three files in the run directory:

| File | Purpose |
|------|---------|
| `know.md` | Human-readable knowledge digest — session summaries grouped by classification |
| `eval.md` | Evaluation digest — bucket counts, throughput stats, top tools/models, most active sessions |
| `summary.json` | Structured JSON with all session data for programmatic consumption |

### 5. Discover and merge standalone stubs

Claude stores session metadata in `.claude/sessions/<pid>.json` (no messages, just `sessionId`, `cwd`,
`kind`, `status`). Match these to project sessions by `cwd` to enrich with version/kind info.

## Deployment to remote hosts

The `telemetry_extract` package and this skill can be deployed to remote Hermes
instances (e.g., z9t-hub via scp) so agents like zscout and Noel can parse
session files without accessing the local filesystem directly.

```bash
# Deploy telemetry_extract package
scp -r ~/Documents/SessionFiles/telemetry_extract z9t-hub:/home/z9t-hub/Documents/SessionFiles/

# Deploy this skill
scp -r ~/.hermes/profiles/seek/skills/session-file-analysis z9t-hub:/home/z9t-hub/.hermes/skills-synced/
```

Then update the remote profile's config:
```yaml
skills:
  external_dirs:
    - /home/z9t-hub/.hermes/skills-synced
  assigned:
    - session-file-analysis
```

## Pitfalls

- **Model info is often absent** in Claude JSONL format. The `usage.model` field the adapter extracts
  is frequently null. Don't rely on it for per-session model attribution.
- **Session IDs are UUIDs**, not the PID from the stub file. Claude sessions use `sessionId`
  (UUID) in the JSONL; the PID is just an OS process ID in the stub.
- **Encoded project paths**: Claude encodes project paths as `-Users-redkey-Documents-...`
  (slashes replaced with hyphens, prepended with `-`). The adapter's `_decode_claude_project_path()`
  handles this.
- **Subagent sessions** live under `<session>.jsonl/subagents/agent-*.jsonl`. These are separate
  artifacts discovered by `rglob("*.jsonl")` and typically have fork-boilerplate system messages.
- **hook_success attachments** are noise — filter these out or don't let them inflate message counts.
- **`/clear` sessions produce false user messages**: When a user runs `/clear` in Claude Code,
  the first user message in the session becomes `<local-command-caveat>...<command-name>/clear</command-name>`
  boilerplate. These contain zero user intent but still match `role=user`. In external data,
  ~40% of `unknown`-classified sessions may be `/clear` restarts. Consider skipping user
  messages that contain `<local-command-caveat>` or `<command-name>` before classification.
- **Image-paste sessions**: Sessions where the user's first meaningful input is an image paste
  (e.g., `[Image: source: /Users/.../image-cache/...]`) produce no matchable text. These
  land in `unknown` but may contain real tasks. Flag them for separate review rather than
  dismissing.
- **Non-code business questions defeat action-verb regex**: Questions like "whats the best way
  to use X?" or "can you look through my bank statements?" contain zero TASK_RE action verbs
  (`add|build|create|fix|...`) but are genuine task-bearing sessions. The regex classifier
  will classify them as `unknown`. An LLM pass on `unknown` sessions would collapse this
  bucket by 50-80%.
- **External data yields comparative insights**: After parsing external sessions, pull
  equivalent stats from your own ledger (`agentlog_active/ledger.sqlite`) to build a
  side-by-side comparison. See `references/comparative-analysis-pattern.md` for the
  workflow (parse → classify → ledger query → memory scan → comparative report).

## Script

The reference script `scripts/parse_external_sessions.py` is a reusable template. Copy it,
set `DATA_BASE` and `OUT_DIR`, and run. It handles Claude Code sessions out of the box.

## References

- `references/claude-jsonl-format.md` — detailed format analysis of Claude Code session JSONL
- `references/claude-leveldb-extraction.md` — extracting draft messages and conversation fragments from Claude's IndexedDB LevelDB store (no plyvel needed)
- `references/claude-mitm-capture.md` — real-time Claude Desktop conversation capture via MITM proxy with `--ignore-certificate-errors`
- `references/noel-knowledge-pipeline.md` — integrating session file analysis into a knowledge keeper's maintenance workflow (Noel on z9t-hub: spot-check → classify → index → surface issues),
  including record shapes, pitfalls (model info absence), hook_success noise, and session stub format.
- `references/redkey-memory-architecture.md` — best-in-class agent memory system observed in
  wild session data: `type` taxonomy, `originSessionId` provenance, wikilinks, living documentation.
- `references/comparative-analysis-pattern.md` — workflow for building side-by-side comparisons:
  parse external → query local ledger → scan memory files → write comparative report.
