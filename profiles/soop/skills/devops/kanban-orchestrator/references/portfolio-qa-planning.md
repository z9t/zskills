# Portfolio QA planning before Kanban fan-out

Use this when a user brings a broad QA/eval report spanning several projects and asks how to decompose, allocate, action, test, and QA the work.

## Key lessons

- Do not create Kanban cards immediately if the user asks for planning or explicitly says not to start the board yet.
- First preserve the QA report in the affected project repos so future workers have local context.
- Re-run safe, existing checks to classify findings as CONFIRMED, STALE, RETEST, or ENV-CAVEAT. Do not implement fixes during verification.
- Prefer one portfolio board initially when projects are coupled by shared contracts, shared release gates, or common QA ownership. Use project labels/epics/lanes. Split into per-project boards later only when a project has an independent owner/release cadence and enough active work to justify it.
- Plan as staged gates, not as a giant flat backlog: triage/gates -> blocker fixes -> harness/schemas -> integration contracts -> product hardening -> release/ops.
- Fan out implementation only after the stage gates and acceptance criteria are written.

## Suggested workflow

1. Discover available profiles before proposing ownership.
2. For each project, write local context files:
   - `eval/qa-eval-section.md` — the project-specific QA report excerpt.
   - `eval/verification.md` — independently checked status, commands, exit codes, and caveats.
   - `eval/next-phase-prompt.md` — prompt/brief for the next owner agent.
   - `plans/<stage>/plan.md` — staged plan placeholders and near-term prompts.
3. Create a cross-project rollup with:
   - priority order,
   - board strategy recommendation,
   - verification summary,
   - role/profile mapping,
   - missing specialist gaps.
4. Only after user approval, create Kanban cards for the nearest stage. Use dependencies for review gates:
   - architect writes acceptance/check criteria,
   - builder implements the smallest tested fix,
   - qa-eval independently verifies,
   - knall synthesizes go/no-go.

## Board recommendation heuristic

Use one portfolio board when:
- projects share contracts or artifacts,
- project blockers affect each other,
- qa-eval/knall review is centralized,
- the user is asking about portfolio sequencing.

Use separate project boards when:
- each project has a separate release cadence,
- each project has a dedicated owner,
- cross-project dependencies are low,
- one project has more than ~15 active cards and board noise slows execution.

## Mid-flight portfolio lap

When the user asks for "another lap" after builders have started, do a read-only status pass rather than creating or rerouting work:

1. Check board state first, but use current Kanban status names: `ready`, `running`, `review`, `todo`, `blocked`, `done`, `scheduled`, `triage`, `archived`. Do not use stale names like `in_progress`.
2. Preserve the user's holdouts. If the user says some projects are not builder-started yet, mark them as HOLD even if checks are red; do not create cards for them.
3. Re-run only safe existing checks. If an initial command fails because of import path/runner shape, inspect local repo hints already in context (`AGENTS.md`, `pyproject.toml`, test paths) and retry with the repo's canonical shape before classifying the project as red. Common corrections seen in portfolio QA laps:
   - `PYTHONPATH=src python -m pytest ...` for src-layout Python packages.
   - `PYTHONPATH=. python -m unittest discover -s tests -q` for flat local packages.
   - `PYTHONPATH=src python -m unittest discover -s tests -q` for src-layout unittest packages.
4. Separate status classes in the rollup: green on current checks, red on current checks, hold/donor/insufficient-test, and user-declared holdouts.
5. If the lap uncovers a flaw in the QA scaffolding or script-library material that the orchestrator introduced, fix that narrow scaffold issue immediately, then report it explicitly. Do not turn that into broad project implementation.
6. Write a machine-readable status JSON and a short markdown rollup so qa-eval/knall or future operators can consume the lap without re-running everything.

## Handoff format

Every eventual Kanban handoff should include:
- what needs doing in one sentence,
- exact assignee profile,
- success criteria with command/output expectations,
- deadline,
- safety boundaries: no live credentials/destructive writes unless explicitly approved.
