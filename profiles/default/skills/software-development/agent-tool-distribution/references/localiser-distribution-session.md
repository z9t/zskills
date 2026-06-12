# Localiser distribution session notes

Condensed from the Regionaliser/localiser session that produced reusable distribution patterns.

## What was built

A local Python project was exposed through four agent-friendly surfaces:

1. CLI: repo-local script and package console script.
2. Hermes plugin: `plugins/hermes-localiser` with `plugin.yaml`, `register(ctx)`, and installer.
3. Lightweight MCP stdio server: dependency-free JSON-RPC subset for Hermes, Claude Code, Codex, and similar clients.
4. PyPI/GitHub preparation: docs for package tracking and release verification.

The resulting generic utilities guides were placed under `utilities/guides/` and uploaded to GitHub after self-containment checks.

## Reusable architecture

The key pattern was extracting one shared contract:

- `tool_schemas.py`: model-facing tool names, descriptions, JSON-schema parameters.
- `tool_api.py`: JSON-string handlers keyed by tool name.

Then each external surface became a thin adapter:

- CLI parses args and calls engine/tool API.
- Hermes plugin imports schemas/handlers and calls `ctx.register_tool`.
- MCP server maps schemas to `tools/list` and handlers to `tools/call`.
- PyPI console scripts point to CLI and MCP `main()` functions.

## Hermes plugin details

A plugin copied to `~/.hermes/plugins/<name>` may no longer be inside the project checkout. The robust pattern is:

1. Installer copies plugin directory.
2. Installer writes `<name>_root.txt` containing the checkout root.
3. Plugin `__init__.py` tries env var first, root file second, nearby checkout/current directory last.
4. Plugin adds project root to `sys.path` before importing project modules.

This avoids hardcoded machine paths in plugin source while keeping local checkout development simple.

## Lightweight MCP server details

The dependency-free MCP subset implemented:

- `initialize`
- `notifications/initialized` no-op
- `tools/list`
- `tools/call`
- `ping`

Important constraints:

- stdout must contain only newline-delimited JSON-RPC responses.
- errors/diagnostics belong on stderr.
- tool call output should be MCP content blocks, usually `[{"type": "text", "text": json_string}]`.
- direct stdio smoke tests catch framing problems better than unit tests alone.

## GitHub upload discipline

The utilities repo had many unrelated dirty/untracked files. The safe upload pattern was:

1. Inspect status/remotes.
2. Branch from main.
3. Stage only the intended folder (`git add guides`).
4. Commit and push branch.
5. Create PR with `gh pr create`.
6. Verify PR file list contains only intended files.
7. Merge PR.

This prevents local workspace clutter from leaking into public commits.

## Self-containment checks

For generated reusable docs/guides, run checks before upload:

- markdown code fences are balanced.
- no project-specific absolute paths such as a local checkout path.
- examples use generic placeholders like `mytool` or fully explain concrete paths.
- docs include install/use commands and do not depend on prior conversation context.
- no secrets, tokens, private URLs, or unstated local assumptions.

## Commands worth reusing

Fence/path check:

```bash
python3 - <<'PY'
from pathlib import Path
base = Path('guides')
for p in sorted(base.glob('*.md')):
    text = p.read_text(encoding='utf-8')
    checks = {
        'balanced_fences': text.count('```') % 2 == 0,
        'no_project_abs_path': '/Users/max/Code/regionaliser' not in text,
        'nonempty': len(text.strip()) > 0,
    }
    print(p.name, checks)
    if not all(checks.values()):
        raise SystemExit(1)
PY
```

PR verification:

```bash
gh pr view <number> --json url,state,headRefName,baseRefName,files,commits,statusCheckRollup
```
