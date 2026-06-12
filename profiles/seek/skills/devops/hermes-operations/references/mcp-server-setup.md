# MCP Server Setup Quirks

Pitfalls from setting up MCP servers in Hermes Agent's config.yaml.

## `hermes mcp add` Args Formatting

**WRONG** — wraps args in a JSON array string that gets saved literally:
```bash
hermes mcp add qmd --command qmd --args '["mcp"]'
```
Result in config.yaml:
```yaml
  qmd:
    command: qmd
    args:
    - '["mcp"]'   # ← single string, broken
```

**RIGHT** — pass the bare argument:
```bash
hermes mcp add qmd --command qmd --args 'mcp'
```
Result in config.yaml:
```yaml
  qmd:
    command: qmd
    args:
    - mcp         # ← correct
```

## Interactive Prompts

`hermes mcp add` is interactive — it tests the connection and asks yes/no:

1. **Connection test** — may fail if the server needs model downloads or dependencies
2. **Tool enablement** — asks "Enable all N tools? [Y/n/select]"
3. **Config save** — if connection fails, asks "Save config anyway? [y/N]"

Pipe answers for automation:
```bash
# Save even if connection fails
echo "y" | hermes mcp add qmd --command qmd --args 'mcp'

# Enable all tools (prompt happens on successful connect)
echo "y" | hermes mcp add qmd --command qmd --args 'mcp'
```

## Failed Connection = Disabled by Default

If the initial connection test fails, the server gets saved as `enabled: false`. Fix the issue (missing models, wrong command path, etc.) then run:
```bash
hermes mcp test qmd
```

If the server was saved disabled, either re-add or manually edit `config.yaml` to set `enabled: true`.

## PATH Issues in Background Processes

When Hermes spawns an MCP subprocess (stdio transport), the subprocess inherits Hermes's environment — NOT the user's shell profile. This means:

- `~/.npm-global/bin/` is NOT in PATH unless you added it to Hermes's env
- `nvm`-managed node versions are NOT available
- `~/.local/bin/` scripts may not resolve

Fix by using absolute paths in the MCP config, or ensuring the binary is on Hermes's PATH:
```yaml
  qmd:
    command: /Users/max/.npm-global/bin/qmd   # absolute path
    args:
    - mcp
```

## Remove and Re-add

If the config gets mangled (wrong args format, wrong state), clean it up:
```bash
hermes mcp remove qmd
# Confirm interactive prompt, then re-add properly
```

`hermes mcp remove` also cleans up stored OAuth tokens if any were associated.
