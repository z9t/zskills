# Noel Pipeline — Session Files as Knowledge Base

How session file analysis feeds into a knowledge keeper's maintenance workflow.
Noel (noel_knowall on z9t-hub) maintains the canonical knowledge base at
`/home/z9t-hub/know/`. Session file analysis is one of his input pipelines.

## Pipeline

```
Session scanners produce files
    │
    ▼
Noel spot-checks incoming files (every 2h cron)
    │  └─ uses session_files_parse.py from telemetry_extract
    │  └─ classifies: SOOP / no-SOOP / unknown
    │  └─ flags issues: parse errors, missing data, stale sessions
    │
    ▼
Noel indexes into /home/z9t-hub/know/index/sessions.json
    │  └─ session_id, project, tool_calls, tokens, classification
    │  └─ trend tracking: are sessions getting longer? faster? more tool-heavy?
    │
    ▼
Noel surfaces issues
    │  └─ duplicate sessions across ledgers
    │  └─ stale data (no touch in 90+ days)
    │  └─ gaps in coverage (missing providers, missing date ranges)
    │
    ▼
Master index feeds other agents
       └─ Theo reads fleet session stats
       └─ qa-eval reads eval history
       └─ Supe reads coverage reports
```

## Tools Noel uses

| Tool | Purpose |
|---|---|
| `session_files_parse.py` (telemetry_extract) | Fast regex-based parsing of Claude/Codex/Hermes session files |
| `session-file-analysis` skill | Classification pipeline: SOOP/no-SOOP/unknown, tool usage, token stats |
| `session-deep-parse` skill | (Optional) Stanza NLP enrichment: NER, sentiment, coreference |

## What Noel does NOT do

- **Does not gather session files.** Theo or session scanners produce the
  files. Noel only analyses what he's given.
- **Does not run deep-parse by default.** The basic parser is fast and
  regex-based. Deep-parse (Stanza NLP) is for richer search when needed.
- **Does not modify session files.** Read-only analysis. The canonical
  session data stays where it is.

## Integration with the master index

Noel maintains 10 index categories at `/home/z9t-hub/know/index/`. Session
files are one of them:

```
/home/z9t-hub/know/index/
├── sessions.json    ← session file inventory (fed by session scanners)
├── fleet.json       ← fleet and service inventory (fed by Theo)
├── software.json    ← software inventory
├── docs.json        ← documentation and project knowledge
├── papers.json      ← scientific paper index
├── books.json       ← local + Google Drive books
├── music.json       ← music library locations
├── movies.json      ← Google Drive movies
├── clips.json       ← Google Drive video clips
├── qaeval.json      ← QA/eval run history
└── master-index.json ← cross-reference of all categories
```

## Cron cadence

- **Session archive watch** (every 2h): spot-check incoming session files
- **Weekly doc sweep** (Sun 2am): cross-reference all indexes, flag gaps
- **Weekly backup report** (Sun 9am): what to backup, what to delete
