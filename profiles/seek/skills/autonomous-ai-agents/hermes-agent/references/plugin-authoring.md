# Hermes Plugin Authoring — Quick Reference

Condensed from building the `idiot-check` plugin end-to-end.

## Minimal Plugin Structure

```
~/.hermes/plugins/<name>/
├── plugin.yaml      # manifest
├── __init__.py      # register(ctx) — wires hooks
└── checks.py        # optional: business logic
```

## plugin.yaml

```yaml
name: my-plugin
version: 1.0.0
description: What it does
provides_hooks:
  - pre_llm_call
  - transform_llm_output
```

## __init__.py — Registration

```python
from . import checks

def _on_pre_llm_call(session_id, user_message, conversation_history, **kwargs):
    """Before LLM call: can inject persistent context."""
    ctx_text = checks.build_context(user_message, conversation_history)
    if ctx_text:
        return {"context": ctx_text}  # injected into user message
    return None

def _on_transform_llm_output(response_text, session_id, **kwargs):
    """After LLM output: can modify the final response."""
    warnings = checks.validate(response_text)
    if warnings:
        return response_text + checks.format_warnings(warnings)
    return None  # pass through unchanged

def register(ctx):
    ctx.register_hook("pre_llm_call", _on_pre_llm_call)
    ctx.register_hook("transform_llm_output", _on_transform_llm_output)
```

## Key Hook Events

| Hook | When | Can Modify Output? |
|---|---|---|
| `pre_llm_call` | Once per turn, before LLM loop | Injects context (returns `{"context": "..."}`) |
| `post_llm_call` | Once per turn, after LLM loop | No (observer only) |
| `transform_llm_output` | After response produced | Yes (returns modified string or None) |
| `post_tool_call` | After every tool call | No (observer only) |
| `on_session_start` | First turn of new session | No |
| `on_session_reset` | `/new` or session rotation | No |

## Tool Registration (Plugin-Provided Tools)

Plugins can also register new tools via `ctx.register_tool()`:

```python
def register(ctx):
    ctx.register_tool(
        name="my_tool_name",
        toolset="custom",           # which toolset group
        schema={...},               # OpenAI function-calling schema
        handler=my_handler,         # callable
        description="What it does",
        emoji="🔧",                 # optional
    )
```

The handler receives `(args, **kwargs)` where `args` is the tool call arguments
dict. Must return a JSON string. The tool is auto-discovered by the agent when
the toolset is enabled.

For slash commands, use `ctx.register_cli_command()`.

Note: user plugins must be enabled in `config.yaml` under `plugins.enabled` AND
copied to `~/.hermes/plugins/<name>/`. Restart gateway after installing.

## Enabling

1. Drop files in `~/.hermes/plugins/<name>/`
2. Enable in config: `hermes config set plugins.enabled '["plugin-a","plugin-b"]'`
   or `hermes config set plugins.enabled '["plugin-a","plugin-b"]' --profile <name>`
   for profile-specific plugins.
3. Restart gateway: `hermes gateway restart`

Canonical plugin storage: `~/Code/skillmd/plugins/<name>/` with a `sync.sh` that
copies to `~/.hermes/plugins/`. Each plugin should have a companion SKILL.md in
the SkillMD library at `library/skills/<category>/<name>/SKILL.md`.

## Pitfalls

- **`pre_llm_call` is the only hook where context persists for the whole session.**
  Other hooks are per-turn or per-tool only.
- **Plugin discovery is cached** — new plugins need a gateway restart.
- **`transform_llm_output` fires ONLY on successful turns** — not on interrupts or errors.
- **Use `_session_context_injected: set` pattern** to avoid re-injecting context
  every turn. Track session IDs and clear on `on_session_reset`.
- **Keep hooks fast.** They run synchronously in the agent loop. Heavy work
  belongs in background threads or external services.
- **`Path.home()` in tests resolves to sandbox.** When running plugin tests via
  pytest in the hermes-agent venv, `Path.home()` returns the profile sandbox home
  (`~/.hermes/profiles/<name>/home/`), not `/Users/<user>/`. Use absolute paths
  to locate the plugin directory: `Path(\"/Users/max/.hermes/plugins/my-plugin\")`.
- **Relative imports in `__init__.py` need namespace setup in tests.** Plugins use
  `from . import checks`, which requires `importlib.util.spec_from_file_location`
  with `submodule_search_locations` and a proper `__package__` set. Follow the
  `_load_plugin_init()` pattern below.
- **`Path.home()` in plugin code also resolves to sandbox.** When a plugin's
  `__init__.py` or `checks.py` runs inside Hermes, `Path.home()` returns the
  profile sandbox. Use `os.path.expanduser(\"~/Library/Caches/...\")` with
  `os.environ.setdefault(\"STANZA_RESOURCES_DIR\", ...)` set to the real user
  home before any library that reads `$HOME` initialises.

## Testing Pattern — Loading Plugin Code in Tests

Place tests in `tests/plugins/test_<name>.py` and run from the hermes-agent root:

```bash
cd ~/.hermes/hermes-agent && venv/bin/python -m pytest tests/plugins/test_my_plugin.py -v
```

### Helper: Load checks.py (no relative imports)

```python
import importlib.util

PLUGIN_DIR = Path(\"/Users/max/.hermes/plugins/my-plugin\")

def _load_checks():
    spec = importlib.util.spec_from_file_location(
        \"my_plugin_checks\", PLUGIN_DIR / \"checks.py\"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
```

### Helper: Load __init__.py (has `from . import checks`)

```python
def _load_plugin_init():
    import types

    pkg = \"hermes_plugins.my_plugin\"
    ns = types.ModuleType(pkg)
    ns.__path__ = [str(PLUGIN_DIR)]
    sys.modules[pkg] = ns

    spec = importlib.util.spec_from_file_location(
        pkg,
        PLUGIN_DIR / \"__init__.py\",
        submodule_search_locations=[str(PLUGIN_DIR)],
    )
    mod = importlib.util.module_from_spec(spec)
    mod.__package__ = pkg
    mod.__path__ = [str(PLUGIN_DIR)]
    sys.modules[pkg] = mod
    spec.loader.exec_module(mod)
    return mod
```

The `hermes_plugins.<name>` namespace is what the Hermes PluginManager creates
at runtime. Mirror it in tests so relative imports resolve.

## Adding ML/NLP Models (Stanza NER Pattern)

For plugins that use heavy ML models, lazy-load at first use:

```python
_stanza_nlp = None
_stanza_available = None

def _get_stanza_nlp():
    global _stanza_nlp, _stanza_available
    if _stanza_available is not None:
        return _stanza_nlp

    try:
        import stanza
        import os
        # Point to real home, not Hermes sandbox
        os.environ.setdefault(\"STANZA_RESOURCES_DIR\",
                              os.path.expanduser(\"~/Library/Caches/stanza\"))
        _stanza_nlp = stanza.Pipeline(
            \"en\", processors=\"tokenize,ner\",
            verbose=False, logging_level=\"WARNING\"
        )
        _stanza_available = True
    except Exception as e:
        _stanza_available = False
        _stanza_nlp = None

    return _stanza_nlp
```

Install: `pip install stanza` + `stanza.download('en', processors='tokenize,ner')`.
Models download to `$STANZA_RESOURCES_DIR` (default: `~/stanza_resources/`).
The pipeline is ~200MB loaded — lazy-init prevents it from loading at import
time when the plugin may never be used in a non-legal context.

Always provide a regex fallback for when the model is unavailable:

```python
def _entity_persons_regex(text: str) -> list[str]:
    \"\"\"Fallback when Stanza unavailable.\"\"\"
    patterns = [
        r'(?:Mr|Ms|Mrs|Miss|Dr|Prof|Professor|Justice|Judge|Hon\\.?)\\s+[A-Z][a-z]+(?:\\s+[A-Z][a-z]+)?',
    ]
    persons = set()
    for pat in patterns:
        persons.update(re.findall(pat, text))
    # Filter known false positives
    skip = {\"Under Australian\", \"High Court\", \"Federal Court\", \"Supreme Court\", \"Copyright Act\", \"Trade Marks\"}
    return [p for p in persons if p not in skip]
```

## Plugin Discovery — `provides_hooks` Required

Plugins must declare their hooks in `plugin.yaml`'s `provides_hooks` field
for the PluginManager to register them. Without this, `ctx.register_hook()`
calls in `__init__.py` are silently ignored:

```yaml
provides_hooks:
  - pre_llm_call
  - transform_llm_output
  - on_session_reset
```

The `hermes plugins list` table only shows bundles. User plugins at
`~/.hermes/plugins/` appear in the list after a gateway restart.
Use `HERMES_PLUGINS_DEBUG=1` for verbose discovery logs on stderr.
