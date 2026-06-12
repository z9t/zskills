# Project ecosystem inventory workflow

Use this when the user asks to survey local project folders, connect them to chat/session history, and summarize each project's purpose, dependencies, and relationships.

## Goal

Produce an ecosystem map, not a flat directory listing. Group projects into roles and systems when the user's work is clearly interconnected.

## First-pass folder triage

Scan the named roots only. Common roots in Max's setup include:

- `/Users/max/Documents/Code`
- `/Users/max/Documents/projects`
- `/Users/max/Documents/Code/utilities`
- `/Users/max/know/max_knowall/AI_Research/Papers`

Treat these as project-shaped signals:

- `.git`
- `README.md`
- `package.json`
- `pyproject.toml`
- `Package.swift`
- `go.mod`
- `Cargo.toml`
- `requirements.txt`
- `Makefile`
- `Dockerfile`
- `AGENTS.md` / `CLAUDE.md`
- nontrivial `Sources/`, `src/`, `tests/`, `eval/`, `docs/`, `plans/`

Avoid recursing into dependency/build folders: `.git`, `node_modules`, `.venv`, `venv`, `__pycache__`, `dist`, `build`, `.next`, `.cache`, `DerivedData`, `.swiftpm`.

## Stop point before deep research

Before searching chats, GitHub, papers, or external sources, return the candidate project list and ask the user to confirm scope. Include:

- strong project candidates
- umbrella/workspace folders
- nested project candidates
- ambiguous folders that need a user decision

This prevents spending time researching folders the user does not consider projects.

## Chat/context pass

After scope confirmation, use semantic/session search around project names and aliases. Prefer concept groups over single keywords so related projects are not missed. Capture references in per-project `info/chat_refs.md` rather than dumping transcripts.

Useful project-summary fields:

- purpose / intention
- role in the larger ecosystem
- current state from repo/docs
- spawned from / spawned projects
- supports / supported by
- dependencies and external services
- relevant chats/session IDs
- relevant local docs and papers
- comparable GitHub projects, if requested
- open questions / ambiguous identity

## Output shape

Prefer creating or updating an `info/` directory under each confirmed project:

- `info/PROJECT_SUMMARY.md`
- `info/chat_refs.md`
- `info/dependencies.md`
- `info/related_projects.md`
- `info/research_refs.md`

For umbrella ecosystems, create one ecosystem-level summary plus links to child projects.

## Current ecosystem model from Max's diagrams

Max's current project ecosystem is a closed-loop production system:

- SOOP is the human-facing intake/control layer for intent from Apple Reminders, Apple Notes hashtags, email to SOOP domains, web UI, future iPhone/Mac apps, and a menu bar helper.
- AOK.dev is the public/project umbrella.
- LLMIA is the execution/workbench layer with parallel lanes. Do not call it LIMA.
- A-Eyes verifies visual output.
- Pidge is the agent routing/bus layer.
- Whiffer/Whiffler provides web-tech intelligence.
- Rizz/Fizz/Rizz-Fizz provide style, color, and design helpers.
- DNSdish/Authdish/keychain/API provider layers support deployable local/dev/live infrastructure.
- Iteration loop: UX → Dev → QA → Design → UX, feeding back into SOOP/project context.

Map projects by their role in this production loop rather than treating each as isolated.
