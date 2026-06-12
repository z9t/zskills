# NotebookLM MCP Stale Process Fix

## Symptom
All source additions fail with "Could not add file source" / "Could not add text source" / "Could not add url source" — across all three methods (MCP, nlm CLI, file, text, URL). Querying notebooks still works but adding sources is completely blocked.

## Root Cause
The NotebookLM MCP server process (`notebooklm-mcp`) on z9t-hub runs continuously and after ~24 hours of uptime, source additions fail. Authentication tokens are still valid — the process itself becomes stale. nlm CLI version and MCP server version don't matter (tested on 0.6.10 and 0.6.12).

## Fix
Restart the MCP server process on z9t-hub:

```bash
ssh Z 'kill $(pgrep -f notebooklm-mcp); sleep 2; nohup /home/z9t-hub/.local/bin/notebooklm-mcp --transport http --host 127.0.0.1 --port 8028 --path /mcp --stateless > /dev/null 2>&1 &'
```

Wait 5 seconds, then verify:
```bash
nlm source add <notebook-id> --text "test" --title "Connectivity test"
```

## Detection
If `nlm source add` fails for ALL source types (text, file, URL) while `nlm notebook list` still works, and an `nlm --version` update doesn't fix it, the MCP process is stale. Restart it.
