---
name: session-file-analysis
description: Parse Claude/Codex/Hermes session files from external sources (not your own
  $HOME) and generate knowledge/eval digests with SOOP classification. Use
  when you need to analyse another agent's or another machine's session data.
category: mlops
---

# Session File Analysis

Parse agent session files (Claude Code, Codex, Hermes) from _external_ sources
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

## Script

The reference script `scripts/parse_external_sessions.py` is a reusable template. Copy it,
set `DATA_BASE` and `OUT_DIR`, and run. It handles Claude Code sessions out of the box.

## References

- `references/claude-jsonl-format.md` — detailed format analysis of Claude Code session JSONL,
  including record shapes, pitfalls (model info absence), hook_success noise, and session stub format.
