---
name: codebase-inspection
description: "Inspect codebases w/ pygount: LOC, languages, ratios."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [LOC, Code Analysis, pygount, Codebase, Metrics, Repository]
    related_skills: [github-repo-management]
prerequisites:
  commands: [pygount]
---

# Codebase Inspection with pygount

Analyze repositories for lines of code, language breakdown, file counts, and code-vs-comment ratios using `pygount`.

## When to Use

- User asks for LOC (lines of code) count
- User wants a language breakdown of a repo
- User asks about codebase size or composition
- User wants code-vs-comment ratios
- General "how big is this repo" questions
- User asks whether a repository's implementation matches its README/marketing claims
- User asks to compare repositories for capability, security, functionality, speed, token efficiency, adoption/popularity, or recommendation
- User asks to examine research sources plus existing local apps/plugins/repos, then create a new research-informed version/fork in a target folder. See `references/research-informed-rewrite-workflow.md`.
- User asks to inventory local project folders and synthesize purpose, dependencies, chat references, related projects, and ecosystem roles. See `references/project-ecosystem-inventory.md`.

## Prerequisites

```bash
pip install --break-system-packages pygount 2>/dev/null || pip install pygount
```

## 1. Basic Summary (Most Common)

Get a full language breakdown with file counts, code lines, and comment lines:

```bash
cd /path/to/repo
pygount --format=summary \
  --folders-to-skip=".git,node_modules,venv,.venv,__pycache__,.cache,dist,build,.next,.tox,.eggs,*.egg-info" \
  .
```

**IMPORTANT:** Always use `--folders-to-skip` to exclude dependency/build directories, otherwise pygount will crawl them and take a very long time or hang.

## 2. Common Folder Exclusions

Adjust based on the project type:

```bash
# Python projects
--folders-to-skip=".git,venv,.venv,__pycache__,.cache,dist,build,.tox,.eggs,.mypy_cache"

# JavaScript/TypeScript projects
--folders-to-skip=".git,node_modules,dist,build,.next,.cache,.turbo,coverage"

# General catch-all
--folders-to-skip=".git,node_modules,venv,.venv,__pycache__,.cache,dist,build,.next,.tox,vendor,third_party"
```

## 3. Filter by Specific Language

```bash
# Only count Python files
pygount --suffix=py --format=summary .

# Only count Python and YAML
pygount --suffix=py,yaml,yml --format=summary .
```

## 4. Detailed File-by-File Output

```bash
# Default format shows per-file breakdown
pygount --folders-to-skip=".git,node_modules,venv" .

# Sort by code lines (pipe through sort)
pygount --folders-to-skip=".git,node_modules,venv" . | sort -t$'\t' -k1 -nr | head -20
```

## 5. Output Formats

```bash
# Summary table (default recommendation)
pygount --format=summary .

# JSON output for programmatic use
pygount --format=json .

# Pipe-friendly: Language, file count, code, docs, empty, string
pygount --format=summary . 2>/dev/null
```

## 6. Capability / Claim Review Workflow

Use this when the user asks whether a repo "does what it says", why it is popular/unpopular, or how two repos compare.

1. **Identify the canonical repo(s).** Use GitHub search/API when only a website or product name is given. Record `full_name`, stars, forks, issues, created/updated/pushed dates, default branch, license, homepage, language, and topics.
   ```bash
   python3 - <<'PY'
   import json, urllib.request
   for repo in ['owner/repo']:
       data=json.load(urllib.request.urlopen(f'https://api.github.com/repos/{repo}', timeout=20))
       keys=['full_name','description','stargazers_count','forks_count','open_issues_count','created_at','updated_at','pushed_at','default_branch','license','homepage','language','topics']
       print(json.dumps({k:data.get(k) for k in keys}, indent=2, default=str))
   PY
   ```
2. **Clone shallowly and inventory.** Use `git ls-files`, extension counts, and `pygount` when available. Always skip dependency/build folders.
3. **Read claims first.** Inspect README, docs, package metadata, examples, security policy, CI workflows, install scripts, and release notes. Extract concrete claims rather than judging from the tagline alone.
4. **Map claims to code.** Search for implementation points: routes/commands, providers, executors, auth, sandboxing, streaming, caching, tests, CI, Docker/Electron/web packaging, etc.
5. **Run tests/build only if prerequisites match.** If local Python/Node is below declared requirements, do not mutate the machine to force it; report that verification was static and cite the version mismatch.
6. **Security pass.** Search for `subprocess`, `shell=True`, `exec`, `eval`, `child_process`, `dangerouslySetInnerHTML`, auth middleware, path traversal guards, secret redaction, rate limits, and CSRF/content-type checks.
7. **Adoption pass.** Check stars/forks/releases/contributors/recent commits/docs/screenshots/homepage/topics/package distribution. Popularity is often discoverability + onboarding + visible product fit, not only technical merit.
8. **Deliver as evidence-backed comparison.** Separate: (a) claim fit, (b) missing improvements, (c) popularity reasons, (d) major differences, (e) recommendation, (f) whether best parts can combine.

## 7. Follow-up / Harness-Fit Review Workflow

Use this when the user asks follow-up questions after an earlier repo comparison, especially about whether a repo can serve as a harness, control plane, adapter layer, or workflow engine. See `references/harness-control-plane-followups.md` for a compact checklist on chat-vs-harness fit, state visibility, adaptation difficulty, and competing-tool buckets.

1. **Restate the active follow-up task first** when the user explicitly asks for it. Keep it short and do not infer/resume unrelated prior tasks.
2. **Treat prior reports as background, not the new task.** Read the report to avoid duplicating work, but answer the new questions directly.
3. **Inspect current repo/docs for the specific integration question.** Prefer README/API route/source inspection over speculation. Search for transport modes, APIs, adapters, sessions, event streams, state stores, CLI/PTY/tmux integration, persistence, and auth boundaries.
4. **Separate product modes clearly.** For example: full/enhanced integration vs portable/generic API mode vs terminal-only use. State which features unlock in each mode and which state remains invisible.
5. **Define visibility precisely.** Split into: visible to the reviewed tool, visible to the user's system, and not visible without adapters/instrumentation. Include concrete storage/API paths when found.
6. **Assess adaptation difficulty by layers.** Easy = config/endpoint change; moderate = adapter/interface layer; hard = new state model, PTY supervision, cancellation/resume, permissions, artifact capture, multi-host orchestration.
7. **Recommend the right class of solution, not just one of the reviewed repos.** If neither repo is a good fit, propose an agent-agnostic harness/event store and explain what each repo is still useful for.
8. **Compile competing tools with fresh metadata.** Use GitHub API for stars/forks/pushed dates when possible, and group candidates by role (workspaces, coding agents, agent frameworks, workflow automation, protocols). Include research questions for delegated follow-up rather than silently delegating.
9. **Write to the requested output path and verify readability** when the user specifies a file destination.

## 8. Research-Informed Rewrite / Fork Workflow

Use this when the user provides external research sources and existing app/plugin folders, then asks for a new version in a target folder. Follow the concise workflow in `references/research-informed-rewrite-workflow.md`: fetch/convert research, inspect source trees with dependency exclusions, identify data vs architecture sources, build an owned scaffold rather than blindly copying, preserve research provenance in features/design, then verify with tests/smoke checks.

## 9. Project Ecosystem Inventory Workflow

Use this when surveying local project folders and connecting them to chats, papers, dependencies, and adjacent repos. Start with folder triage and scope confirmation before deep research. See `references/project-ecosystem-inventory.md`.

## 10. Interpreting Results

The summary table columns:
- **Language** — detected programming language
- **Files** — number of files of that language
- **Code** — lines of actual code (executable/declarative)
- **Comment** — lines that are comments or documentation
- **%** — percentage of total

Special pseudo-languages:
- `__empty__` — empty files
- `__binary__` — binary files (images, compiled, etc.)
- `__generated__` — auto-generated files (detected heuristically)
- `__duplicate__` — files with identical content
- `__unknown__` — unrecognized file types

## Pitfalls

1. **Always exclude .git, node_modules, venv** — without `--folders-to-skip`, pygount will crawl everything and may take minutes or hang on large dependency trees.
2. **Markdown shows 0 code lines** — pygount classifies all Markdown content as comments, not code. This is expected behavior.
3. **JSON files show low code counts** — pygount may count JSON lines conservatively. For accurate JSON line counts, use `wc -l` directly.
4. **Large monorepos** — for very large repos, consider using `--suffix` to target specific languages rather than scanning everything.
