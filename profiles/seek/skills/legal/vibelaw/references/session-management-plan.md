# Self-Contained Session Management for Denuto (Plan)

Date: 2026-05-20 | Status: Planning — Phase 1 buildable, Phase 2 aspirational

## Goal

Package denuto's session management entirely inside `~/Code/vibelaw/` — no
dependencies on external SessionFiles infrastructure. Raw logs stay in Hermes's
usual place; processed summaries live in a local SQLite DB inside vibelaw.

## Phase 1: Self-Contained Session DB + AI Summarization (Buildable Now)

### Architecture

```
~/Code/vibelaw/
├── session-mgmt/
│   ├── db/denuto_sessions.sqlite
│   ├── scripts/
│   │   ├── session-archiver      # on_session_end hook pipeline
│   │   ├── summarise-session     # LLM summarization (cheap model)
│   │   ├── topic-detect          # Stanza + keyword topic detection
│   │   ├── noise-filter          # Debug/noise identification
│   │   └── session-query         # DB query interface
│   └── config.yaml
```

### DB Schema

Sessions table (one row per Hermes session) + turns table (one row per
user↔assistant exchange). Tracks: session_id, profile, model, message_count,
tool_call_count, topics (JSON), is_noisy flag, summary, keywords, persons_mentioned,
legislation_cited, case_citations.

Turns table enables granular lookup: topic per turn, is_noise flag,
content_precis, token_count, tool_calls, error_count.

### Pipeline (on_session_end)

1. Receive Hermes stdin payload (session_id, model, etc.)
2. Read raw session transcript from `~/.hermes/sessions/`
3. Parse turns — split user/assistant, count tool calls, detect errors
4. Topic-detect each turn (Stanza NER + legal keyword matching)
5. Noise-filter — flag turns with >50% tool errors, debugging spirals
6. Summarise via cheap LLM (DeepSeek Chat, ~$0.01/day)
7. Store in denuto_sessions.sqlite
8. Optionally prune raw dumps after 30 days

### Model

DeepSeek Chat for summarization (cheap, fast). Configurable in config.yaml.
Fallback: Kimi K2.5 via OpenRouter.

### Query Interface

```bash
./session-mgmt/scripts/session-query --list --days 7
./session-mgmt/scripts/session-query --topic "employment law" --limit 10
./session-mgmt/scripts/session-query --session-id abc123 --full
./session-mgmt/scripts/session-query --session-id abc123 --export summary.md
```

## Phase 2: Active Context Management (Hermes Feature Proposal)

### The Problem

Hermes's current compression waits for the context window to fill, then summarises
oldest messages. This is reactive and topic-blind — it might summarise away key
legal reasoning while preserving a debugging spiral.

### Desired Behavior

1. Parse every N turns for topic changes
2. Detect debugging spirals, tool-call storms, file-search loops
3. Trim noise from active context immediately
4. Preserve everything in session DB for retrieval
5. Re-inject trimmed content on demand

### What Hermes Would Need

| Capability | Status | What's Needed |
|---|---|---|
| Delete messages from active context | Not exposed | `context:remove_messages` hook or API |
| Mid-session parsing trigger | Not available | `on_turn_complete` hook (every N turns) |
| Selective compression | All-or-nothing | Compress specific message ranges by topic |
| DB-backed memory | Key-value only | Structured conversation history + query |

### Workaround (Phase 1.5)

Even without message deletion:
1. Flag noise in session DB (post-hoc)
2. Inject condensed context via `pre_llm_call` — running summary of signal only
3. Warn on topic drift — if asked about employment law and now 20 turns into CSV parsing

## Hermes Hook Limitations (Discovered During Design)

- **Plugin hooks can't delete messages** from active conversation. `pre_llm_call`
  injects context, `transform_llm_output` modifies the response, but nothing reaches
  into the message list.
- **No mid-session turn hook** — `on_session_end` runs once at close, `pre_llm_call`
  runs once per turn before the LLM loop. No hook fires every N turns or on topic change.
- **Compression is opaque** — `compression.*` config is a black box; plugins can't
  influence what gets compressed or when.
