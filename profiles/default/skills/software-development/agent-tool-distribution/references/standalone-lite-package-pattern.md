# Standalone lite package distribution pattern (2026-05)

Use when a project has a rich/full tool and the user wants a small subset that others can install independently.

Pattern:

1. Separate the lite capability into its own repo if it has a stable small contract and no need for the full project's data/runtime.
2. Keep runtime dependency-free if possible. If Python stdlib suffices, prefer a pip-installable Python package over npm just for distribution.
3. Provide three install levels:
   - package/CLI: `python3 -m pip install --user git+https://github.com/<owner>/<repo>.git`
   - bundled agent skill: `<cli> install-skill --all`
   - one-shot: `python3 -c "$(curl -fsSL https://raw.githubusercontent.com/<owner>/<repo>/main/install.py)"`
4. Bundle `SKILL.md` inside the package with package-data, and make the CLI copy it to Hermes/Claude/Codex skill dirs.
5. Preserve a normal Python API for agents importing directly.
6. Update the original/full repo and any skill registry templates to point to the standalone lite repo so users do not depend on local checkout paths.

Verification checklist:

- module/unit tests with `PYTHONPATH=src`
- `py_compile` for package and installer
- CLI JSON smoke piped to `python3 -m json.tool`
- temp-dir skill install smoke checking `localiser-light/SKILL.md`
- fresh venv install from GitHub, then CLI smoke and skill install smoke

CLI design pitfall:

If the main CLI accepts free positional text, argparse subcommands can misinterpret text as a command. Either use a separate executable for installer commands or manually dispatch a reserved first token such as `install-skill` before normal text parsing.
