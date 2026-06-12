# Portfolio QA session notes: manifest-loader fragility

Context: During a multi-project QA pass, a newly added SkillMD script-library manifest used legacy fields (`entrypoint`, `usage`, `inputs`, `outputs`) instead of the current `language` + `file` schema. Loading the real SkillMD library then crashed `Library()` and cascaded across render/use-case/health tests.

Durable lesson:
- When eval-project work creates or touches SkillMD `library/scripts/*/manifest.yaml`, validate against the current SkillMD manifest schema before reporting project health.
- A single malformed real-library manifest can make unrelated tests fail; separate this as a BLOCKER for the library loader/health gate, not as many independent feature failures.
- Prefer a focused repro first: run `uv run --frozen --extra dev python -m pytest -q -p no:cacheprovider server/tests/test_library.py server/tests/test_health.py` to confirm library load/health before interpreting broader cascades.

Known-good manifest shape observed in this session:

```yaml
name: project-qa-inventory
description: "Read-only inventory of local project folders for QA planning."
language: python
tags: [qa, inventory, projects, testing]
vars: {}
file:
  source: project-qa-inventory.py
  dest: project-qa-inventory/project-qa-inventory.py
  mode: 0o755
  raw: true
```

Report pattern:
- State the initial failing suite result.
- Identify the manifest path and schema mismatch.
- Fix only if the bad manifest is from this session or explicitly in scope.
- Re-run the targeted library/health tests, then the full suite if feasible.
