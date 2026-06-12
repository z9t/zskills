---
name: agent-usage-audit
description: Analyze AI agent command/tool history to identify waste patterns, estimate token costs, and recommend automation. Works with Claude Code, Codex, and Hermes session data.
---

# Agent Usage Audit

## What it is

Methodology for parsing another AI agent's command history and session
transcripts — identifying repetitive manual patterns, estimating token waste,
and recommending scripts/skills/hooks to automate the friction away.

Works on Claude Code, Codex CLI, and Hermes session archives.

## When to use

- User hands you a dump of agent command history and asks "what's wasting tokens?"
- Auditing an agent-oriented team for optimization opportunities
- Post-mortem on a project to find what should have been automated
- Building onboarding improvements for a non-technical operator

## File formats by agent

### Claude Code

**Command history** (`command-history.jsonl` or `history.jsonl`):
```json
{"display": "commit push everything", "pastedContents": {}, "timestamp": 1777114614423, "project": "/Users/redkey/path", "sessionId": "uuid"}
```
Fields: `display` (the user prompt), `pastedContents` (tool results and pasted text, keyed by integer index), `timestamp` (epoch ms), `project` (absolute path), `sessionId`.

`pastedContents` values are dicts:
- Full content: `{"id": N, "type": "text", "content": "..."}`
- Content hash only: `{"id": N, "type": "text", "contentHash": "abc123"}`

Note: command-history only captures user input. For tool usage, go to session transcripts.

**Session transcripts** (per-project `projects/<path>/<uuid>.jsonl`):
Message types: `user`, `assistant`, `attachment` (hooks), `system`, `last-prompt`, `file-history-snapshot`, `queue-operation`, `ai-title`.

User messages: `message.content` is a list of content blocks (text blocks, tool_result blocks, image blocks).

Assistant messages: `message.content` is a list of blocks. Tool calls are `{"type": "tool_use", "name": "Bash", "input": {...}}`. Text is `{"type": "text", "text": "..."}`.

Key extraction pattern:
```python
for obj in session_lines:
    if obj.get("type") == "assistant":
        for block in obj.get("message", {}).get("content", []):
            if isinstance(block, dict) and block.get("type") == "tool_use":
                tool_name = block["name"]  # e.g., "Bash", "Read", "Edit"
```

**Session index** (`sessions/<pid>.json`):
Metadata dict with `sessionId`, `cwd`, `startedAt`, `version`, `status`, `kind` (interactive/headless).

### Hermes

Session archives via `session_search` or `~/.hermes/profiles/<name>/sessions/`.
Message structure: `{role, content, tool_calls, timestamp}`.

## Analysis methodology

### Phase 1: Structural overview

From command-history JSONL:
- Count total commands, unique sessions, date range
- Group by `project` field to see work distribution
- Classify commands: slash commands vs natural language vs pastes vs confirms

### Phase 2: Tool usage

From session transcript JSONL:
- Extract all `tool_use` blocks from `assistant` messages
- Count per-tool frequency and per-project
- Identify MCP plugin usage (`mcp__plugin_<name>__<tool>`)
- Build tool sequences (ordered by turn) to find workflow patterns

### Phase 3: Waste detection

Look for:
1. **Repeated boilerplate** — same command appearing 10+ times (e.g., "commit push everything")
2. **One-word confirms** — "y", "yes", "ok", "go", "done" eating round-trips
3. **Context resets** — `/clear`, `/compact` frequency signaling context thrash
4. **Image pastes** — `[Image #N]` in user messages — could be automated screenshots
5. **Setup repetition** — same scaffolding steps across multiple projects
6. **Monolithic sessions** — 500+ tool calls in a single session, could be decomposed

### Phase 4: Token waste estimation

Rough formula:
- Boilerplate commands: count × ~700 tokens per round-trip
- Context resets: count × ~1,500 tokens (lost context + re-explanation)
- One-word confirms: count × ~200 tokens
- Image pastes: count × ~3,000 tokens (image encoding)

### Phase 5: Recommendations

For each waste pattern, propose:
1. **Script** — a deterministic CLI tool that replaces the manual step
2. **Slash command** — a Claude Code custom command (`/ship`, `/audit`)
3. **Hook** — auto-triggered action (pre-commit, context compaction)
4. **Config change** — permission allowlist, model selection, project file

## Pitfalls

- **command-history.jsonl ≠ full story** — it only has user inputs. Always cross-reference with session transcript JSONL for tool usage.
- **pastedContents may be hashed** — Claude Code v2.1+ stores content hashes instead of full content for privacy. Session transcripts have the actual tool results.
- **Session files use `type` not `role`** — Claude Code session JSONL uses `"type": "user"` and `"type": "assistant"`, not `"role": "user"`. The actual content is nested under `message.content`.
- **Project paths are encoded in directory names** — `-Users-redkey-Documents-NEXUS-RED-KEY-red-key-pm` means `/Users/redkey/Documents/NEXUS/RED-KEY/red-key_pm`. Colons in paths become something else.
- **NER is near-useless on command histories** — Stanza NER (ontonotes) finds almost nothing in technical commands. Use structural analysis (frequency, patterns, classification) instead.
- **Don't confuse command-history with session transcripts** — they're separate files with different schemas. Command history has `display`, session transcripts have `message.content` blocks.

## Supporting files

- `references/claude-code-file-formats.md` — detailed field reference for Claude Code data files
- `references/toolkit-packaging.md` — how to package audit findings into a distributable GitHub repo
- `references/deployment-pattern-redkey.md` — end-to-end example: audit findings → packaged toolkit → GitHub deploy for another operator

## Optimization Patterns

Absorbed from the now-archived `claude-code-optimization` skill. When you find mechanical repetition in agent usage, this is how to fix it.

### The Five-Step Audit (For Claude Code / Any Agent)

1. **Export data** — `~/.claude/command-history.jsonl`, session files, memory files
2. **Count everything** — repeated displays, slash commands, tool use by name, message roles
3. **Split judgment from mechanical** — ask "Does this need taste, or is it a fixed input → output contract?"
   | Mechanical (→ script) | Judgment (→ keep with agent) |
   |---|---|
   | commit + push | UI design feedback |
   | project scaffold | client email drafting |
   | report generation | strategy decisions |
   | screenshot capture | bug diagnosis |
   | context file generation | theme creation |
4. **Distill into scripts** — generic core → `~/Documents/Code/utilities/`, project skin → hardcoded paths
5. **Token savings** — threshold: if done identically 5+ times, scriptable. The redkey case study saved ~865K tokens/month.

### Common Script Targets

| Script | Replaces |
|--------|----------|
| `git-ship` | commit-all-and-push (107× in one 24-day audit) |
| `project-spinup` | webdev:spinup + implement (38×) |
| `report-runner` | manual SEO report CLI calls (30×) |
| `screenshot-harness` | Playwright screenshots (400+ MCP calls) |
| `context-primer` | /clear + re-explain context (93×) |

## Session File Analysis

Absorbed from the now-archived `session-file-analysis` skill. Parse session files from Claude, Codex, or Hermes — both JSON files and the SQLite state.db.

### Hermes state.db (SQLite)

Location: `~/.hermes/profiles/<name>/state.db`
Tables: `sessions` (one per conversation), `messages` (one per turn), `messages_fts` (FTS5 full-text search)

Key queries:

```sql
-- Find sessions by topic (FTS5)
SELECT DISTINCT s.id, s.title, s.message_count
FROM sessions s
JOIN messages m ON s.id = m.session_id
JOIN messages_fts ON messages_fts.rowid = m.rowid
WHERE messages_fts MATCH 'keyword'
ORDER BY s.started_at DESC
LIMIT 10;

-- Get last N messages
SELECT m.rowid, m.role, substr(m.content, 1, 200)
FROM messages m
WHERE m.session_id = '<session-id>'
ORDER BY m.rowid DESC
LIMIT 30;

-- Find open-ended sessions
SELECT id, message_count FROM sessions WHERE end_reason IS NULL;
```

### Hermes JSON session files

- Location: `~/.hermes/sessions/session_<id>.json`
- Written when `sessions.write_json_snapshots: true`
- Human-readable, good for external processing

### Session Classification (SOOP)

When analyzing another user's session data, classify as:
- **SOOP** — demonstrates a skill or technique worth preserving
- **No-SOOP** — mechanical, routine, or debugging session
- **Unknown** — insufficient data to judge

This helps the curator decide what to save and what to discard.
- `references/toolkit-packaging.md` — how to package audit findings as a distributable toolkit (scripts, configs, skills) for the subject to install
