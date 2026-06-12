# Session Recovery — Recovering From Interrupted Sessions

When a user returns after their session was interrupted (SIGHUP, timeout, crash, network loss), DO NOT redo work. The previous session may have completed everything before dying. Recovery is a 3-phase check.

## Phase 1: Find the interrupted session

Use `session_search` to identify the most recent session. Look for one that started just before the user returned. The preview text often reveals what was being worked on.

```
session_search(limit=5)
```

If the preview shows a task in progress, click into that session's summary for details on what was done and what was pending.

## Phase 2: Check for artifacts on disk

The previous session may have written files that still exist. Check for them by searching for expected filenames or examining likely output directories. `write_file` results persist on disk even if the session process died mid-response.

Key places to check:
- The output path(s) mentioned in the session summary
- Temp directories like `/tmp/` for analysis artifacts
- The user's project directory for report files
- `~/.hermes/plans/` for plan files
- Any path mentioned in a `write_file` tool call in the session transcript

## Phase 3: Read the session JSON for full recovery

If session_search summaries are too brief, read the session JSON file directly:

```
~/.hermes/sessions/session_<id>.json
```

This file contains the full conversation — every user message, assistant response, tool call, and tool result. Extract the repository list, analysis data, and status of completed tool calls from it. Look for:

- **Repository lists** parsed by the assistant in their reasoning block
- **Analysis JSON** returned by subagents (stored as tool call results)
- **`write_file` calls** — these confirm files were written; the content argument shows what was written
- **`todo` state** — shows which tasks were completed vs pending at session end
- **`finish_reason`** on the last assistant message — `"stop"` means the session completed normally and the final response was rendered; `"tool_calls"` with no follow-up means it died mid-stream

## What to present

If artifacts exist on disk:
1. Verify they're complete (read the first/last few lines or check line count)
2. Present a summary of what was done and the file paths
3. Offer to make adjustments based on any new requirements the user provides
4. Do NOT re-clone repos, re-run analyses, or regenerate reports that already exist

If artifacts are missing or incomplete:
1. Recover context from the session JSON
2. Resume from the last completed step
3. Note to the user that the session was interrupted and work was partially lost
4. Continue without duplicating effort

## Pitfalls

- **Don't redo work without checking first.** session_search + file check takes 2 tool calls and saves huge amounts of work.
- **Session JSON can be large** (300KB+). Use `search_files` on the JSON file to find specific patterns (e.g., `github.com/`, `"repo"`, `write_file`) rather than reading the whole thing.
- **Temp files may be cleaned** by the system on reboot. Check `/tmp/` but don't rely on it.
- **The model in the interrupted session matters.** If the previous session used a different model/configuration, results may differ if re-run. Prefer using the existing output.
- **Don't trust `finish_reason` alone.** A session can have `"stop"` on the last visible message but die before the user could see the response. Always verify artifacts on disk.
