# Localiser Light standalone distribution session (2026-05)

Context: full Regionaliser/localiser already existed with rich datasets, MCP/plugin surfaces, and optional Stanza protection. The user wanted the lite capability separable so others could install only the compact localiser without pulling the full repo.

Durable pattern:

1. Split lite into a separate repo/package only when its runtime contract is genuinely small and dependency-free.
2. Keep full localiser as the rich/context/NLP surface; keep lite as conservative rewrite/detect/analyse only.
3. Make install paths explicit:
   - package install: `python3 -m pip install --user git+https://github.com/<owner>/localiser-light.git`
   - skill install: `localiser-light install-skill --all`
   - one-shot bootstrap: `python3 -c "$(curl -fsSL https://raw.githubusercontent.com/<owner>/localiser-light/main/install.py)"`
4. Bundle the agent skill inside the Python package (`package/SKILL.md`) and expose a CLI subcommand that copies it into Hermes/Claude/Codex skill dirs.
5. Avoid optional/heavy NLP in lite. Stanza and richer cultural/context logic stay in full localiser.
6. After creating the standalone repo, update the original umbrella repo and SkillMD template so `localiser-light` points users to the standalone package rather than local machine paths.

Verification used:

- `python3 -m py_compile src/localiser_light/*.py install.py`
- `PYTHONPATH=src python3 -m unittest discover -s tests -q`
- JSON rewrite smoke via module CLI piped into `python3 -m json.tool`
- JSON detect smoke via module CLI piped into `python3 -m json.tool`
- temp-dir skill install smoke checking `localiser-light/SKILL.md`
- fresh venv install from GitHub, then CLI + skill install smoke

Pitfalls:

- Argparse subcommands conflict with positional text if added naively. For a text-first CLI, dispatch `install-skill` manually before parsing normal rewrite args, or use a separate executable.
- Do not leave generated lite skill docs pointing at `/Users/.../regionaliser`; portable installs should point at the standalone package/repo.
- Do not publish lite as an npm package unless there is a real JS runtime need. Python stdlib + pip is enough for a one-command install in this case.
