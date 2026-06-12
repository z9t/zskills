# Standalone lite agent-tool distribution pattern

Use this when a larger tool has a compact subset that should be public, easy to install, and dependency-light.

## Pattern

Split the lite capability into a separate repo/package when users only need the compact deterministic subset.

Good shape:

- dependency-free or minimal-dependency Python package when possible
- one canonical CLI, with alias spellings if useful
- bundled agent skill under `skills/<skill-name>/SKILL.md` or package resources
- `install-skill --all` command that copies the skill into common agent directories
- one-shot installer for non-experts, e.g. `python3 -c "$(curl -fsSL RAW/install.py)"`
- normal package install for developers, e.g. `python3 -m pip install --user git+https://github.com/ORG/NAME.git`
- tests covering CLI JSON output, transform behaviour, detection/analysis if present, and skill install into a temp target

## Boundary rule

Keep heavyweight NLP, large datasets, cultural/context banks, and specialist evidence systems in the full package. The lite package should be conservative and predictable, not a partial mirror of the full system.

## Verification

Before publishing:

```bash
python3 -m py_compile src/**/*.py install.py
PYTHONPATH=src python3 -m unittest discover -s tests -q
python3 -m venv /tmp/lite-venv
/tmp/lite-venv/bin/python -m pip install -q .
/tmp/lite-venv/bin/<cli> --json 'smoke text' | /tmp/lite-venv/bin/python -m json.tool >/dev/null
```

Then test install from GitHub after push:

```bash
python3 -m venv /tmp/lite-gh-venv
/tmp/lite-gh-venv/bin/python -m pip install -q git+https://github.com/ORG/NAME.git
/tmp/lite-gh-venv/bin/<cli> --json 'smoke text' | /tmp/lite-gh-venv/bin/python -m json.tool >/dev/null
```

## Naming note

For this project family, use Australian/British spelling consistently: `localiser`, not `localizer`.
