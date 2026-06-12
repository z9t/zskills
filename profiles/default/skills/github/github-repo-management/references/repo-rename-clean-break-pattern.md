# Repo rename clean-break pattern

Use when a GitHub repo has been renamed and the user wants the local checkout, package/API, CLI, plugin, skills, and docs to become canonical under the new name.

## Sequence

1. Move fast on the safe part first:
   - `git remote set-url origin git@github.com:OWNER/NEW.git`
   - verify with `gh repo view OWNER/NEW --json nameWithOwner,url,defaultBranchRef`
2. Separate rename scopes:
   - GitHub repo URL
   - local checkout folder path
   - internal package/module/API names
   - CLI script and installed console scripts
   - MCP/plugin/tool names
   - generated docs/skills/templates
3. Use an audit script before broad edits. On Max's machine, use:
   - `/Users/max/Code/skillmd/library/scripts/repo-rename-audit/repo-rename-audit.py`
4. If the project is pre-release or the user explicitly wants a clean break, remove compatibility aliases instead of preserving them:
   - old console script entry
   - legacy wrapper script
   - old env vars
   - old root marker files
   - old MCP/tool names
   - old class/function names exported only for compatibility
5. Regenerate generated artifacts after editing templates, not before:
   - build docs/skills/templates
   - reinstall local skills/plugins if the project provides installers
   - redeploy SkillMD or equivalent shared skill library if templates changed
6. Verify from three angles:
   - repo-local execution
   - fresh package install in a venv
   - integration surface smoke tests, e.g. MCP/plugin/tool schema
7. Final audit should search repo, skill templates, and installed plugin/skills for old canonical names. Ignore only historical transcripts or deliberate docs that discuss the old name.

## Pitfalls

- Do not assume compatibility aliases are required. Ask/decide based on release status and external dependants; for pre-release internal tools, a clean break is often better.
- Do not commit generated build directories unless they are intentionally tracked.
- A package rename can pass repo-local tests but fail fresh `pip install .` if package data such as SQLite files is not declared in `pyproject.toml`.
- If a tool/schema name changes, smoke the integration by listing tools and calling the new tool name. Also assert the old tool name is absent when doing a clean break.
- User may be impatient during rename work; update the remote/path first, then audit/migrate, rather than explaining the whole plan before acting.

## Minimal verification checklist

- `git status -sb`
- `python -m py_compile ...`
- project tests
- CLI smoke using the new command/script
- fresh venv `pip install .` smoke
- MCP/plugin/tool schema smoke if present
- final old-name grep/audit across repo + skill templates + installed integration
- commit and push
