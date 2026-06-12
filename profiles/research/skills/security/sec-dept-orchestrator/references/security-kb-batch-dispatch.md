# Security KB Batch Dispatch Pattern

Use this when Max points at a directory of Security knowledge-base research prompts and says to dispatch agents, Kanban, or do them all.

## Pattern Proven In Session

- Treat the prompt directory as the dispatch source of truth. Read the master/README first, then dispatch one lane per profile prompt.
- Use parallel batches of three workers when using `delegate_task`; each worker gets only its profile prompt path, the canonical output folder, safety boundaries, and the required deliverables.
- Require every lane to create at minimum:
  - `sources/source-manifest.csv`
  - `docs/area-of-responsibility.md`
  - `docs/red-team.md`
  - `docs/blue-team.md`
  - `docs/SOUL.md`
  - `docs/skill-loadout-recommendation.md`
  - `notebooklm/import-plan.md`
- If a worker times out, do not assume failure. Inspect the profile output folder and verify required files and manifest rows before rerunning.
- After all lanes finish, run a deterministic verification pass across every profile folder: manifest row count, required-file presence, file count, NotebookLM status if available.
- Write a cross-profile synthesis at the knowledge-base root, covering total source counts, missing required files, overlap, weak source areas, NotebookLM/import cleanup, candidate shared skills, and Eval handoff.

## Quality Bar

The final answer should report real verification output, not just worker self-reports. Include:

- root output path;
- synthesis path;
- number of profile folders verified;
- total manifest rows;
- missing required files, if any;
- any lanes with notebooks vs import-plan-only;
- concrete next step for Eval.

## Common Follow-Up Work

- Eval source-quality scoring and NotebookLM import cleanup.
- Consolidating repeated patterns into class-level skills, especially adversarial-source safety, battle-report writing, NotebookLM security KB ingest, detection engineering, and shared AppSec/Web auth-boundary workflows.
- A second fresh-search pass if the search backend was degraded; capture the retry/alternate-search pattern, not a permanent negative claim about the tool.