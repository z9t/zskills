# NotebookLM MCP Troubleshooting

## Source add failures (all methods)
If `nlm source add` and MCP source_add fail for all types (text, file, URL):
1. SSH to z9t-hub: `ssh Z 'ps aux | grep notebooklm | grep -v grep'`
2. Kill the stale process (PID from above)
3. Restart: `nohup /home/z9t-hub/.local/bin/notebooklm-mcp --transport http --host 127.0.0.1 --port 8028 --path /mcp --stateless > /dev/null 2>&1 &`
4. Verify: `nlm server info` shows auth_status=configured
5. Retry source add

Root cause: the MCP process runs stateless but can go stale over 24h+. The proxy at 100.123.250.84:18028 forwards to localhost:8028.

## Version mismatches
Check version: `nlm --version` or `mcp_notebooklm_server_info`
Update: `pip install --upgrade notebooklm-mcp-cli`
Latest tested: 0.6.12

## Auth refresh
If auth looks "configured" but still fails: `nlm login` for fresh tokens, then `mcp_notebooklm_refresh_auth`
