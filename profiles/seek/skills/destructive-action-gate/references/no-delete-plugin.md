# no-delete Hermes Plugin

## What it does

Blocks destructive terminal commands at the `pre_tool_call` hook level —
before the command executes. Unlike text-based rules in skills/memory,
this is a code gate that cannot be ignored by the LLM.

## Hook: pre_tool_call

Returns `{"action": "block", "message": "..."}` when the terminal command
contains destructive patterns. The first block wins — execution stops.

## Blocked patterns

- `rm -rf`, `rm -r`, `rmdir`
- `delete`, `uninstall`, `trash`
- `Remove-Item` (PowerShell), `del /f`
- `hermes profile delete`
- `git push --force --delete`
- `shred`, `wipe`
- `DROP TABLE`

## Allowlist (safe commands that look destructive)

- `git branch -d` (safe, only merged branches)
- `docker rm` (cleanup, not data loss)
- `brew cleanup`, `pip uninstall`
- `kill`, `pkill` (processes, not data)
- Temp file operations (`/tmp/`, `/private/tmp/`, `/var/folders/`)

## Installation

```bash
# Plugin files
~/.hermes/profiles/seek/plugins/no-delete/
├── plugin.yaml       # manifest with provides_hooks: [pre_tool_call]
└── __init__.py       # hook implementation

# Enable
hermes plugins enable no-delete
hermes gateway restart
```

## Source (__init__.py)

The hook receives `tool_name` and `args` (dict with `command` key). If
tool_name is "terminal", it extracts the command, checks against
destructive patterns, checks allowlist, and returns a block or None.

The allowlist check runs AFTER the destructive check — a command must
match a destructive pattern first, then can be rescued by the allowlist.
This prevents false negatives from allowlist patterns alone.

Full source is at `~/.hermes/profiles/seek/plugins/no-delete/__init__.py`.
