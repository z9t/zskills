# Hermes Plugin Tool Registration — Quirks & Pitfalls

Condensed from building and debugging the `job-split-n-soop` plugin that
registers a custom tool via the Hermes plugin system.

## Registering a Tool from a Plugin

Plugins can register tools using `ctx.register_tool()` in the plugin's
`register(ctx)` function:

```python
def register(ctx):
    ctx.register_tool(
        name="my_tool",           # Tool name (lowercase, underscores ok)
        toolset="kanban",         # Which toolset it belongs to
        schema=TOOL_SCHEMA,       # OpenAI function-calling schema dict
        handler=handle_my_tool,   # Callable: handler(args, **kwargs) -> JSON str
        description="What it does",
        emoji="🔧",               # Optional: emoji for spinner display
    )
```

The `handler` receives `args` (dict of parameter values) and `**kwargs`
(which may include `task_id`, `messages`, etc.). It MUST return a JSON string.

## Tool Schema Format

```python
TOOL_SCHEMA = {
    "type": "function",
    "function": {
        "name": "my_tool",
        "description": "What the tool does",
        "parameters": {
            "type": "object",
            "properties": {
                "param1": {
                    "type": "string",
                    "description": "Description of param1",
                },
            },
            "required": ["param1"],
        },
    },
}
```

## Tool Handler Signature

```python
def handle_my_tool(param1: str, **kwargs) -> str:
    """Handle the tool call. MUST return a JSON string."""
    result = {"output": f"Got: {param1}"}
    return json.dumps(result)
```

The `task_id` kwarg is automatically injected by Hermes. Do not declare it
in the schema — it's a runtime parameter.

## Plugin Discovery Quirks

These are the things that went wrong during development:

1. **`hermes plugins enable` alone is not enough.** The plugin must be in
   `~/.hermes/plugins/<name>/` AND listed in `config.yaml` under
   `plugins.enabled`. The `hermes config set` command writes the list,
   but discovery requires BOTH the files AND the config entry.

2. **Gateway restart required.** New plugins are discovered at Hermes startup.
   After adding a plugin, run `hermes gateway restart` (or start a new CLI
   session) for it to be picked up.

3. **Plugin files structure:**
   ```
   ~/.hermes/plugins/<name>/
   ├── plugin.yaml     # REQUIRED: name, version, description, provides_hooks
   └── __init__.py     # REQUIRED: def register(ctx)
   ```

4. **`plugin.yaml` must declare hooks** even if the plugin's primary purpose
   is tool registration. Use `provides_hooks: [pre_llm_call]` as a minimal
   placeholder — without it, the plugin manager may skip the plugin.

5. **Profile-scoped plugins.** The `get_hermes_home()` function returns the
   profile's home directory when a profile is active. User plugins at
   `~/.hermes/plugins/` are shared across profiles. Profile-specific plugins
   go in `~/.hermes/profiles/<name>/plugins/`.

6. **Toolset matters.** The `toolset` parameter in `register_tool()` determines
   which toolset the tool belongs to. Use an existing toolset ("kanban",
   "terminal", "web") or create a new one. The tool only appears when that
   toolset is enabled.

7. **Debugging discovery:** set `HERMES_PLUGINS_DEBUG=1` before running Hermes
   to see verbose plugin discovery logs. Scan stderr for "Scanning user plugins"
   and your plugin name.

## Verifying the Tool Is Available

After gateway restart, the tool should appear in the agent's tool list.
Test with `hermes tools list` or ask the agent "what tools are available to you?"

If the tool doesn't appear:
- Check `HERMES_PLUGINS_DEBUG=1 hermes plugins list` for errors
- Verify `plugin.yaml` is valid YAML
- Verify `__init__.py` has no import errors at module level
- Verify the plugin name is in `config.yaml` → `plugins.enabled`
- Restart the gateway

## Bundling Plugins with Profiles

For profile distributions that include custom plugins:

1. Keep the plugin source in the distribution repo
2. Document the copy step in README: `cp -r plugins/* ~/.hermes/plugins/`
3. Include `hermes gateway restart` in the setup instructions
4. List the plugin in the distribution's `config.yaml` under `plugins.enabled`
