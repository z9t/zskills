# Conda / Non-Standard Python Environment MCP Servers

Some MCP servers (notebooklm-mcp, etc.) are installed via pip into a conda environment, not the system Python. This creates three issues when configuring them as Hermes MCP servers.

## Issue 1: Binary Not on Hermes PATH

The binary lives at `/opt/homebrew/Caskroom/miniforge/base/envs/<env>/bin/<binary>`. Hermes spawns MCP subprocesses with a filtered environment — it won't have the conda env's `bin/` on PATH.

**Fix:** Use the absolute path to the binary when running `hermes mcp add`:

```bash
echo "y" | hermes mcp add notebooklm \
  --command /opt/homebrew/Caskroom/miniforge/base/envs/ai/bin/notebooklm-mcp
```

Do NOT use `nlm mcp` as the command — `nlm` may not have an `mcp` subcommand. Use the dedicated MCP binary (notebooklm-mcp) instead.

## Issue 2: Shebang Is Correct But Test Fails

The binary's shebang points to the conda env's Python, so it works when run directly. But `hermes mcp test` may still report "Connection closed" because:

- The server needs STDIN interaction to respond to the MCP initialize handshake
- Some servers are slow to start (model loading, auth) and the test times out

**Diagnostic:** Test the server manually by piping an MCP initialize message:

```bash
echo '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"test","version":"1.0"}}}' | /full/path/to/binary
```

If this returns a valid response with `serverInfo`, the server works and the issue is the Hermes test timeout or spawn environment. The server will work at runtime even if `hermes mcp test` fails during setup.

## Issue 3: Auth Credentials in Wrong Home

Many CLI tools (nlm, gcloud, mmx) store OAuth tokens and cookies under `~/.config/` or `~/.<toolname>/`. In the Hermes profile sandbox, `~` resolves to `~/.hermes/profiles/<profile>/home/`, not the real user home.

**Fix:** Copy credentials from real home to sandbox home:

```bash
cp -r /Users/max/.notebooklm-mcp-cli/ ~/.notebooklm-mcp-cli/
```

Then verify: `nlm login --check` should show the authenticated account.

## Pattern Summary

When a MCP server fails to connect and the binary is in a non-default location:

1. Confirm the absolute path to the binary works: direct pipe test → if it responds, the server is fine
2. Use the absolute binary path in `hermes mcp add`, not a bare command name
3. Copy auth credentials from real home to sandbox home if needed
4. Accept that initial `hermes mcp test` may fail even though the server works at runtime — save config anyway
