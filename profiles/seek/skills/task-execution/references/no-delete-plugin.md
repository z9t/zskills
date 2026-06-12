# no-delete plugin

Path: `~/.hermes/profiles/seek/plugins/no-delete/`
Files: `plugin.yaml`, `__init__.py`

Blocks destructive terminal commands at the Hermes tool-execution layer using the `pre_tool_call` hook. When a `terminal()` call contains a destructive pattern, the hook returns `{"action": "block", "message": "..."}` and the command never reaches the shell.

## Blocked patterns

- `rm`, `rm -rf`, `rm -r`, `rmdir`
- `delete`, `uninstall`, `Remove-Item`, `del /f`
- `hermes profile delete`
- `shred`, `wipe`
- `DROP TABLE`
- `trash`

## Allowlist (not blocked)

- `git branch -d` (safe, only deletes merged branches)
- `docker rm` (container cleanup)
- `brew cleanup`, `pip uninstall` (package management)
- `kill`, `pkill` (process management)
- Anything under `/tmp/`, `/private/tmp/`, `/var/folders/`

## Enabling

```bash
hermes plugins enable no-delete
hermes gateway restart
```

## Hook mechanism

Uses `pre_tool_call` — an undocumented hook that fires BEFORE every tool execution. Not listed in the plugin-authoring reference docs but implemented in `hermes_cli/plugins.py::get_pre_tool_call_block_message()` and called from `model_tools.py::handle_function_call()`.

Hook signature:
```python
def _on_pre_tool_call(tool_name, args, **kwargs):
    if tool_name != "terminal":
        return None
    command = args.get("command", "")
    if destructive_pattern_matches(command):
        return {"action": "block", "message": "BLOCKED: ..."}
    return None
```

The `pre_tool_call` hook also supports a thread-local allowlist (`_thread_tool_whitelist`) for fine-grained control.
