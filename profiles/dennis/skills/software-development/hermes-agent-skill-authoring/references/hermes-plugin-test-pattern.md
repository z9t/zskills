# Hermes Plugin Test Pattern

How to write tests for a Hermes plugin (user or bundled). Distilled from the
disk-cleanup plugin test suite and applied to the idiot-check plugin.

## Key Problem: Relative Imports

Plugin `__init__.py` files use `from . import checks` (relative imports).
Running `pytest plugin_dir/test_foo.py` fails because the plugin directory
isn't a proper Python package — `__init__.py` has no parent package.

## Solution: `spec_from_file_location` pattern

Never run tests from inside the plugin directory. Put tests in
`hermes-agent/tests/plugins/` and use `importlib.util.spec_from_file_location`
to load plugin modules with proper namespaces.

```python
import importlib.util
import sys
import types
from pathlib import Path

PLUGIN_DIR = Path("/Users/max/.hermes/plugins/my-plugin")

def _load_checks():
    """Load checks.py — NO relative imports, safe to load standalone."""
    spec = importlib.util.spec_from_file_location(
        "my_plugin_checks", PLUGIN_DIR / "checks.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def _load_plugin_init():
    """Load __init__.py WITH namespace so `from . import checks` works."""
    pkg = "hermes_plugins.my_plugin"
    ns = types.ModuleType(pkg)
    ns.__path__ = [str(PLUGIN_DIR)]
    sys.modules[pkg] = ns

    spec = importlib.util.spec_from_file_location(
        pkg,
        PLUGIN_DIR / "__init__.py",
        submodule_search_locations=[str(PLUGIN_DIR)],
    )
    mod = importlib.util.module_from_spec(spec)
    mod.__package__ = pkg
    mod.__path__ = [str(PLUGIN_DIR)]
    sys.modules[pkg] = mod
    spec.loader.exec_module(mod)
    return mod
```

## Two Loaders

- `_load_checks()` — for testing library logic (detection, checks, formatting).
  No relative imports, safe.
- `_load_plugin_init()` — for testing hooks and registration. Needs the
  `hermes_plugins.<name>` namespace so relative imports resolve.

## Test Classes

```python
class TestDetectContext:      # library logic — use _load_checks()
class TestCheckDefamation:     # library logic — use _load_checks()
class TestCheckCitations:      # library logic — use _load_checks()
class TestCheckClaims:         # library logic — use _load_checks()
class TestFormatWarnings:      # library logic — use _load_checks()
class TestCheckLegalOutput:    # full pipeline — use _load_checks()
class TestPreLlmCallHook:      # hook integration — use _load_plugin_init()
class TestTransformLlmOutputHook:  # hook integration — use _load_plugin_init()
class TestSessionReset:        # hook integration — use _load_plugin_init()
```

## Run Command

```bash
cd ~/.hermes/hermes-agent
venv/bin/python -m pytest tests/plugins/test_my_plugin.py -v
```

## Common Traps

1. **`Path.home()` in tests resolves to sandbox home** — use absolute paths:
   `Path("/Users/max/.hermes/plugins/my-plugin")` not `Path.home() / ".hermes" / "plugins" / ...`

2. **Test data must have enough signals** — if a context detector requires
   2+ matches, test text must contain at least 2 signals. Adjust test text
   to match real thresholds.

3. **NER models change entity text** — Stanza returns "John Smith" not
   "Mr John Smith". Assert against the NER output, not the raw text.

4. **`dict | None` type syntax fails on older Python** — use
   `from __future__ import annotations` or `Optional[dict]`.

5. **Citation check should not flag citations with AustLII links** — clean
   outputs with proper citations should pass through. Only flag bare
   citations without verification links.
