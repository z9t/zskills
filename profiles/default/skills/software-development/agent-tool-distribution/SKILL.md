---
name: agent-tool-distribution
description: "Build and ship local Python capabilities as agent-friendly surfaces: CLI, Hermes plugin, lightweight MCP server, PyPI package, and GitHub release."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [cli, mcp, hermes-plugin, pypi, packaging, github, agent-tools]
    related_skills: [hermes-agent, native-mcp, github-pr-workflow]
---

# Agent Tool Distribution

Use this skill when a local project or reusable utility needs to become usable by humans and multiple AI agents through stable interfaces.

Typical asks:

- "add a Hermes plugin"
- "make an MCP server for Claude Code/Codex/Hermes"
- "make a CLI"
- "package this for pip/PyPI"
- "upload this utility to GitHub"
- "make it self contained"
- "make the lite version a separate repo/package"
- "one-command install for just this subset"

Core principle: build one shared, importable tool contract first; put CLI, Hermes plugin, MCP server, and packaging wrappers on top of it. Do not duplicate business logic across surfaces. If a lite subset has a stable small contract, split it into its own repo/package and bundle its agent skill there; keep rich/heavy optional dependencies in the full project. See `references/standalone-lite-package-pattern.md`.

## Default architecture

For a Python project, prefer:

```text
core/<package>/
  engine.py              # domain logic
  tool_api.py            # JSON-friendly handlers
  tool_schemas.py        # shared tool schemas
  cli.py                 # argparse adapter
  mcp_server.py          # stdio MCP adapter
core/scripts/
  <command>.py           # repo-local CLI wrapper
  <command>_mcp.py       # repo-local MCP wrapper
  install_hermes_plugin.py
plugins/hermes-<name>/
  plugin.yaml
  __init__.py            # register(ctx)
  README.md
pyproject.toml           # console scripts + optional deps
docs/PACKAGE_TRACKING.md # release state, if publishing
```

The reusable contract lives in `tool_api.py` and `tool_schemas.py`. Every interface calls that contract.

## Step 1 — Create shared schemas

Create schemas once and reuse them everywhere.

Rules:

- Prefix tool names with the project/capability, e.g. `localiser_detect_region`.
- Keep tools small and composable.
- Descriptions are model-routing instructions; make them explicit.
- Use JSON-schema-like `parameters`.
- Include optional config/path fields explicitly instead of hidden globals.

## Step 2 — Create shared JSON handlers

Handlers should accept an args dict and return a JSON string. This works for Hermes plugins, MCP tools, and CLI internals.

Rules:

- Return JSON strings, not Python dicts, at plugin/MCP boundaries.
- Catch exceptions and return `{"error": "..."}`.
- Do not print from handlers.
- Do not assume current working directory.
- Lazy-import heavy optional dependencies inside the specific handler path.

## Step 3 — CLI adapter

The CLI should be thin and scriptable.

Required properties:

- `--json` machine output.
- stdin support for long text.
- `--output` only when writing files.
- logs/progress to stderr, never stdout in JSON mode.
- non-zero exit on user-facing errors.
- repo-local wrapper so checkout use does not require install.

Verify:

```bash
python3 -m py_compile core/<package>/cli.py core/scripts/<command>.py
python3 core/scripts/<command>.py --help >/dev/null
python3 core/scripts/<command>.py --json "smoke" | python3 -m json.tool >/dev/null
```

## Step 4 — Hermes plugin adapter

Plugin directory:

```text
plugins/hermes-<name>/
  plugin.yaml
  __init__.py
  README.md
```

`__init__.py` should:

1. Locate the project root via env var, installer-written root file, or nearby checkout.
2. Add the root to `sys.path`.
3. Import `tool_api` and `tool_schemas`.
4. Register each schema/handler with `ctx.register_tool(...)`.

Install via a deterministic script that copies the plugin to `~/.hermes/plugins/<name>` and writes `<name>_root.txt` pointing back to the checkout. Then enable with:

```bash
hermes plugins enable <name>
# restart Hermes or start a new session
```

Do not edit bundled or hub-installed Hermes skills/plugins as a substitute for a project plugin.

## Step 5 — Lightweight MCP stdio adapter

For local agent interoperability, a dependency-free stdio MCP subset is often enough.

Implement:

- `initialize`
- `notifications/initialized` no-op
- `tools/list`
- `tools/call`
- `ping`

`tools/list` maps shared schemas to MCP `inputSchema`. `tools/call` invokes `tool_api.HANDLERS[name](arguments)` and wraps the JSON string as text content.

Keep stdout pure JSON-RPC, one object per line. Write diagnostics to stderr.

Smoke:

```bash
python3 core/scripts/<command>_mcp.py <<'EOF'
{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05"}}
{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}
{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"mytool_action","arguments":{"text":"hello"}}}
EOF
```

Hermes config shape:

```yaml
mcp_servers:
  mytool:
    command: "python3"
    args: ["/absolute/path/to/project/core/scripts/mytool_mcp.py"]
```

Claude/Codex-style MCP shape:

```json
{
  "mcpServers": {
    "mytool": {
      "command": "python3",
      "args": ["/absolute/path/to/project/core/scripts/mytool_mcp.py"]
    }
  }
}
```

## Step 6 — PyPI packaging and tracking

Use `pyproject.toml` for build metadata, console scripts, optional dependencies, and URLs.

Include:

```toml
[project.scripts]
mytool = "core.mytool.cli:main"
mytool-mcp = "core.mytool.mcp_server:main"

[project.optional-dependencies]
dev = ["build", "twine", "pytest"]
```

Before upload:

```bash
rm -rf dist/ build/ *.egg-info
python3 -m build
python3 -m twine check dist/*
```

Always test install from a fresh venv before PyPI upload.

Create `docs/PACKAGE_TRACKING.md` with current version, TestPyPI/PyPI status, git tag, and release checklist. Future agents should never have to guess what version was uploaded.

## Step 7 — GitHub upload discipline

When uploading a focused artifact such as generic guides:

1. Inspect repo status and remotes.
2. Avoid staging unrelated dirty/untracked files.
3. Branch from current main, e.g. `docs/add-agent-build-guides`.
4. `git add` only the target paths.
5. Commit with a conventional message.
6. Push branch and create PR.
7. Verify PR files are only the intended paths.
8. Merge when appropriate.

If the user says "make sure it's self contained", verify:

- no machine-specific absolute paths unless intentionally documented as placeholders
- code fences balanced
- examples are generic or fully explained
- no dependence on prior chat context
- install/use commands are included
- no secrets, tokens, private URLs, or unstated local assumptions

## Verification checklist

Run the checks relevant to the surfaces you added:

```bash
python3 -m py_compile core/<package>/*.py core/scripts/*.py plugins/hermes-<name>/__init__.py
python3 -m unittest discover -s tests -q
python3 core/scripts/<command>.py --json "smoke" | python3 -m json.tool >/dev/null
python3 core/scripts/install_hermes_plugin.py --target "$(mktemp -d)/<name>"
```

For docs-only uploads:

```bash
python3 - <<'PY'
from pathlib import Path
for p in Path('guides').glob('*.md'):
    text = p.read_text(encoding='utf-8')
    assert text.count('```') % 2 == 0, p
    assert '/Users/' not in text or '<' in text, p
PY
```

## Standalone lite packages

When a larger agent tool has a compact subset that should be easy for others to install, split the lite capability into its own repo/package rather than making users fetch the whole rich system. Keep it dependency-free or minimal, ship a CLI plus bundled skill, provide `install-skill --all`, and verify with a fresh venv install from GitHub. Keep heavyweight NLP, large datasets, and context banks in the full package. See `references/standalone-lite-tool-distribution.md`.

## Pitfalls

- Do not build separate logic for CLI, plugin, and MCP. Use shared handlers.
- Do not import optional heavy packages at module import time.
- Do not let MCP logs contaminate stdout.
- Do not stage unrelated local files when uploading to GitHub.
- Do not rely on installed package paths for repo-local smokes; use wrapper scripts.
- Do not publish to PyPI without a fresh venv install test.
- Do not re-upload the same PyPI version; bump version instead.
- Do not capture transient local setup failures as durable rules.

## References

- `references/localiser-distribution-session.md` — condensed notes from the localiser/Regionaliser session that produced the reusable pattern.
