# Session Database Forensics

When the built-in `session_search` tool returns sparse results, check the
full session database directly at:
`/Users/max/Documents/SessionFiles/agentlog_active/ledger.sqlite`

413K messages, 4,800 sessions, 499K tool calls, FTS5-indexed.

Use `execute_code` with sqlite3. FTS5 breaks on hyphens — use `LIKE` for
terms like `t-shirt`, `print-on-demand`.
