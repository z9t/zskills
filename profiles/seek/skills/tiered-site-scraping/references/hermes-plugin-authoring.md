# Hermes Plugin Authoring Pattern

This reference documents the pattern for creating a Hermes plugin with `pre_tool_call` hooks,
as demonstrated by the `deletion-safety-hook` plugin created on 2026-05-24.

## Plugin Directory Structure

```
~/.hermes/plugins/<plugin-name>/
├── plugin.yaml       # Required: metadata + hook declarations
├── __init__.py       # Required: entry point with register(ctx) + hook callbacks
└── ...               # Supporting modules
```

No build step, no registration command — Hermes scans `~/.hermes/plugins/` at startup.

## plugin.yaml

```yaml
name: my-plugin
description: "Description of what the plugin does"
version: 0.1.0
hooks:
  - pre_tool_call
```

Available hooks (from `hermes_cli/plugins.py VALID_HOOKS`):
- `pre_tool_call` — fires before every tool execution
- `post_tool_call` — fires after every tool execution
- `transform_terminal_output` — modify terminal stdout before it reaches the LLM
- `transform_tool_result` — modify tool results before they enter context
- `transform_llm_output` — modify LLM response before showing to user
- `pre_llm_call` / `post_llm_call` — around LLM API calls
- `pre_api_request` / `post_api_request` — around any API request
- `on_session_start` / `on_session_end` / `on_session_reset` — lifecycle hooks
- `pre_gateway_dispatch` — before routing a message event
- Approval lifecycle hooks (observers only — cannot veto)

## __init__.py

```python
"""Plugin description."""

def register(ctx):
    """Called at plugin load time. ctx has register_hook(), etc."""
    ctx.register_hook("pre_tool_call", pre_tool_call)

def pre_tool_call(tool_name: str, tool_args: dict, **kwargs):
    """Called before every tool execution.
    
    Return None to allow the tool call through.
    Return {"action": "block", "reason": "..."} to block it.
    """
    # Check if this tool call is destructive
    is_destructive = tool_name in {"delete", "remove", "rm", "kill"}
    
    if is_destructive:
        return {
            "action": "block",
            "reason": f"Destructive operation blocked: {tool_name}({tool_args})",
        }
    
    return None  # Allow
```

## Enabling the Plugin

1. Create the directory with `plugin.yaml` and `__init__.py`
2. Add to `~/.hermes/config.yaml`:
```yaml
plugins:
  enabled:
    - my-plugin
    # ... other plugins
```
3. Restart Hermes (new session `/reset`)

## Limitations

- Plugins are loaded at startup only — changes require a restart
- `pre_tool_call` hooks cannot be added dynamically mid-session
- Blocking hooks return a dict, not raise an exception
- Only one non-None return value is consumed per hook event
- The `kwargs` dict varies by hook — check the call site in `plugins.py`

## Canonical Example

The `deletion-safety-hook` plugin at:
`/Users/max/.hermes/plugins/deletion-safety-hook/__init__.py`
