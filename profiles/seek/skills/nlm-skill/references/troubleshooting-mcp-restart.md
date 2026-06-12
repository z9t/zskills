# NotebookLM MCP — Troubleshooting Reference

## "Could not add source" — All Methods Failing

**Symptom:** Both `nlm source add` CLI and MCP tools (`mcp_notebooklm_source_add`) suddenly reject all source types — text, file, and URL. Error: "Could not add X source."

**Root cause:** The stateless MCP server process on z9t-hub (port 8028, proxied through :18028) has stalled or exhausted its connection pool after extended uptime.

**Fix:**
1. SSH to z9t-hub: `ssh Z`
2. Kill the stale process: `kill $(ps aux | grep notebooklm-mcp | grep -v grep | awk '{print $1}')`
3. Restart: `nohup /home/z9t-hub/.local/bin/notebooklm-mcp --transport http --host 127.0.0.1 --port 8028 --path /mcp --stateless > /dev/null 2>&1 &`
4. Refresh auth: Call `mcp_notebooklm_refresh_auth` or run `nlm login`
5. Verify with a test source add to the most recently working notebook

**Known caveats:**
- Some existing notebooks may still reject source adds after restart — likely per-notebook rate limits from Google's side
- Newer notebooks tend to accept sources more reliably than older ones with 50+ sources
- **Partial failure pattern:** When SOME notebooks accept sources but others reject, the MCP process is partially stalled — not completely dead. Restart fixes both.
- The `auth_status` check is LOCAL (token presence on disk) — doesn't validate against Google's servers
- Updating nlm CLI (`pip install --upgrade notebooklm-mcp-cli`) may resolve version-specific issues but doesn't fix server-side stalls