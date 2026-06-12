# Plugin load verification

After modifying the deletion-safety-hook plugin or config, verify it's loaded:

```bash
# Check plugin is in enabled list
grep "deletion-safety-hook" ~/.hermes/config.yaml

# Check the hook is registered
hermes hooks test pre_tool_call --payload '{"tool_name": "delete", "tool_args": {"name": "test-profile"}}'
```

Expected: blocks with a warning about destructive operation + auto-backup.

## Common failures

- **Plugin not firing**: plugin.yaml missing `hooks: [pre_tool_call]` section.
- **ImportError on startup**: check `__init__.py` has `def register(ctx)` (not `plugin_manager`).
- **Hooks test fails silently**: verify `hermes` was restarted after plugin was enabled.

## Related

- Plugin source: `~/.hermes/plugins/deletion-safety-hook/__init__.py`
- Plugin metadata: `~/.hermes/plugins/deletion-safety-hook/plugin.yaml`
- Config entry: `~/.hermes/config.yaml` → `plugins.enabled` array
