---
name: project-knowledge-curation
description: "Curate durable project knowledge sources across local docs, code-wiki summaries, QMD/search indexes, and NotebookLM notebooks."
version: 0.1.0
author: Hermes Agent
license: MIT
platforms: [macos, linux]
metadata:
  hermes:
    tags: [knowledge-management, projects, notebooklm, qmd, code-wiki, documentation]
    related_skills: [code-wiki, graphify, obsidian, deep-research]
---

# Project Knowledge Curation

Use this skill when the user asks to curate, maintain, organize, index, or preserve knowledge sources for active projects, especially when the output should feed NotebookLM, QMD, code-wiki docs, Obsidian, or another long-lived research/workbench system.

This skill is for **class-level knowledge infrastructure**, not a one-off summary. The goal is to make future agents able to answer: "What is this project, where are its sources, what changed, and what should I consult first?"

## Trigger Phrases

- "curate knowledge sources for projects"
- "create NotebookLM notebooks for each project"
- "use code wiki to help with this process"
- "maintain sources for projects we are working on"
- "make a project knowledge base"
- "index our project docs"
- "organize project reference material"
- "add/update project notebooks"

## Core Principle

Build a layered map, not a dump.

Treat project knowledge as **rotation**, not accumulation. The archive/library can be broad, but the active NotebookLM/QMD/context set should stay small, sharp, and high-reference-value. Rotate out stale, duplicate, overly broad, or low-reference-value active sources into the archive/library; rotate in current, authoritative, high-signal sources as the project evolves. Never delete original source chats, sessions, transcripts, exports, or unknown-purpose files.

For org/profile knowledge, prefer **subject-matter notebooks** over one notebook per profile. Profiles should route to subjects; subject notebooks should hold source matter. If a profile-notebook batch creates empty clutter, save a manifest first and delete only explicitly approved zero-source notebooks matching the intended title pattern.

Each project should get a small, deliberate source pack before any giant upload:

1. **Source index** — what paths/files matter and why.
2. **Code-wiki view** — architecture, directory map, manifests, diagrams.
3. **Context excerpts** — org vision, project vision, roadmap/spec/eval excerpts.
4. **External references** — only after the local scaffold is clear.
5. **NotebookLM/QMD registration** — so the material is usable by humans and agents.
6. **Rotation judgement** — keep active, rotate in, rotate out, archive-only, or split notebook.

See `references/knowledge-rotation.md` for the detailed rotation model and research prompts.

## Org / Department Map Curation

When curating `/Users/max/org`, treat it as a browsable map of projects, profiles, departments, skills, and knowledge bases — not as the place where projects, papers, knowledge-bank originals, source packs, or secrets live.

Rules:

- Use the folder hierarchy to express organisation hierarchy: `departments/<dept>/profiles/<profile>/`, `skills/`, `knowledge/`, `interfaces/`.
- Canonical root is lowercase `/Users/max/know/...`, but it is **not a flat bucket**. Keep each artifact in its proper library class:
  - scientific papers in `/Users/max/know/max_knowall/AI_Research/Papers/`
  - paper drops in `/Users/max/know/max_knowall/AI_Research/Papers/00_Workflow/Inbox/Hermes_Drops/`
  - books in `/Users/max/know/Books/`
  - principles in `/Users/max/know/principles/`
  - org/profile source banks, overlays, distillations, and NotebookLM seed packs in `/Users/max/know/org/` or `/Users/max/know/org-profile-notebooks/`
- Do **not** flatten PDFs/books into `/Users/max/know/org` merely because they relate to org/profile work.
- `/Users/max/org/...` should point or symlink outward to `/Users/max/know/...` for knowledge docs. Before replacing an org copy with a symlink, preserve a backup beside it, e.g. `file.md.pre-know-canonical`.
- Prefer markdown paths/links to live project/profile locations. Do not symlink `.env` or secret-bearing files into org docs.
- Seed plans are archaeological hints, not gospel. Merge them with current conversation context, current profile lists, and real repo/profile inspection.
- Evaluation stays horizontal. Do not bury QA as a tiny sub-bullet inside Dev/Design/Marketing; document local self-checks separately from Eval-owned gates.
- For SOOP work, point agents to `/Users/max/org/departments/ops/profiles/soop/prompts/soop-master-org-delegation.md` when a routable multi-agent task needs delegation prompts.

See `references/know-source-of-truth-and-notebooklm-profile-packs.md` for the symlink/manifest pattern and NotebookLM profile-pack caveats.

## Default Source Pack Shape

For each project or technology area, create a directory like:

```text
/Users/max/know/projects/knowledge-sources/<slug>/
  SOURCE_INDEX.md
  CODE_WIKI.md
  CONTEXT_EXCERPTS.md
```

### `SOURCE_INDEX.md`

Include:

- project title and role in the ecosystem
- local source paths
- curated docs/files selected for upload
- QMD/search hits if available
- pointers to org-level vision docs
- missing-source warnings
- recommended next sources

### `CODE_WIKI.md`

Use the `code-wiki` skill pattern, but keep the first pass bounded unless the user explicitly asks for exhaustive module docs.

Include:

- directory map, capped and noise-filtered
- manifests/dependency excerpts: `package.json`, `pyproject.toml`, `Package.swift`, `go.mod`, Docker files, etc.
- entry points and important modules if obvious
- one Mermaid sketch showing how the project fits the ecosystem
- note whether a deeper per-module wiki should be generated later

Default output should remain outside the repo unless the user asks to commit docs into the project.

### `CONTEXT_EXCERPTS.md`

Include concise excerpts from:

- org vision docs
- `PROJECT_VISION.md`
- README/ROADMAP/START-HERE/BRIEF docs
- Stage 00/eval/spec docs
- relevant session-search context if needed

Avoid mirroring whole repositories. The notebook seed should be curated, not archival sludge.

## Project Discovery Workflow

1. Reconstruct scope from the user prompt and recent/session context.
2. Check known project roots before inventing a taxonomy:
   - `/Users/max/Documents/Code/`
   - `/Users/max/Code/`
   - `/Users/max/Documents/projects/`
   - `/Users/max/know/`
3. Prefer existing `PROJECT_VISION.md`, README, ROADMAP, eval, and planning docs as anchors.
4. Group by real project systems, not just folders. If a capability spans repos, create a technology notebook.
5. Keep project notebooks focused. Use technology notebooks for shared stacks and methods.

## NotebookLM Workflow

Use NotebookLM when the user asks for notebooks or when the curated source pack will benefit from human exploration.

Typical CLI pattern:

```bash
nlm notebook list --json
nlm notebook create "Project: <Name>"
nlm source add <notebook-id> --file /path/to/SOURCE_INDEX.md --title SOURCE_INDEX
nlm source add <notebook-id> --file /path/to/CODE_WIKI.md --title CODE_WIKI
nlm source add <notebook-id> --file /path/to/CONTEXT_EXCERPTS.md --title CONTEXT_EXCERPTS
```

For profile notebooks, keep the seed/source-pack documents central under `/Users/max/know/...`, then attach those canonical files to NotebookLM. Do not treat `/Users/max/org` as the source-of-truth location for uploaded knowledge.

Batch-create caveat: avoid comma-separated notebook titles that themselves contain commas. Some NotebookLM batch-create paths split titles on commas, so a title like `Profile: designer — Design Systems, UI, Visual QA` may create unintended notebooks (`UI`, `Visual QA`). Prefer individual creation or sanitize titles to avoid internal commas.

If a notebook is created but source upload fails, report it as created-but-unseeded and try a fallback: add the pack as a text source, use the `nlm` CLI/browser workflow, or leave a clear pending upload log. A zero-source notebook is not complete. For profile notebook batches, seed high-signal notebooks first (department notebooks, `soop`, `builder`, `architect`, `qa-eval`, `know-skill`, `soop-design`, `soop-marketing`, ads/analytics, `macsec`, `swiftui`, `ui-design`) and keep a manifest of IDs/source counts under `/Users/max/know/org-profile-notebooks/`.

After upload, save a durable upload log:

```text
/Users/max/know/projects/knowledge-sources/notebooklm-upload-results.json
```

Verify notebook IDs and source counts with `nlm notebook list --json` before reporting success.

## QMD / Local Search Workflow

If QMD is available, add or update a collection for the source packs:

```bash
qmd collection add /Users/max/know/projects/knowledge-sources knowledge-sources --pattern '**/*.md'
qmd collection list
qmd search "SOOP LLMIA A-Eyes Pidge" -c knowledge-sources -n 10
```

Use QMD/search results to seed `SOURCE_INDEX.md`, but do not treat search hits as authoritative without checking the source files.

## Suggested Notebook Taxonomy

Start with one notebook per major project:

- SOOP / control surface
- LLMIA / evaluation ecosystem
- A-Eyes / visual verification
- Pidge / routing and agent bus
- Whiffler / web intelligence
- Rizz/Fizz / design intelligence
- DNSdish/Authdish / deployment/auth/provider substrate
- Brief Weaver / brief generation
- public sites / AOK.dev / project websites
- utility/tooling clusters where useful

Add technology notebooks for cross-cutting concerns:

- agent harnesses, evaluation, baselines
- Mac/local-first intake and menu bar apps
- visual QA, web intelligence, design systems
- DNS/auth/provider operations
- memory/RAG/knowledge management if the work grows

Do not artificially limit notebook count. More notebooks are fine when they reduce overload and have clear names/scope. The constraint is not notebook count; it is choice management and retrieval quality. If an exploratory notebook becomes too broad, split it into tighter notebooks and keep an index telling agents/humans which notebook to consult first.

## Reporting Format

The user prefers short, direct, terminal-friendly output. For this task class, final reports should include:

- paths created/updated
- notebooks created/updated with IDs
- source counts
- QMD collection status
- caveats and next recommended dig

Avoid heavy markdown tables. Use compact bullets.

## Pitfalls

- **QMD native module / Metal backend failures.** If `qmd` fails with `better-sqlite3` `NODE_MODULE_VERSION` mismatch after a Node change, rebuild the actual nested module: `cd /opt/homebrew/lib/node_modules/@tobilu/qmd/node_modules/better-sqlite3 && npm rebuild --build-from-source`. If `qmd query` aborts in `ggml-metal`, retry with `--no-gpu` and usually `--no-rerank` for stable retrieval.
- **Do not upload everything first.** Create a curated local source pack before dumping files into NotebookLM.
- **Do not confuse project folders with projects.** Some projects span multiple repos; some folders are just utilities.
- **Do not write exhaustive code wiki output for every repo by default.** First pass should be bounded. Generate deep module docs only for priority repos.
- **Do not overwrite project docs unless asked.** Keep curation artifacts in `/Users/max/know/projects/knowledge-sources/` by default.
- **Do not make a long flat list of one-off skills or notebooks.** Prefer class-level/project-level groupings and technology-level notebooks.
- **Do not treat curation as adding only.** Pruning/rotation is often the right answer when active context/notebooks get too broad. Preserve originals in the archive/library, but keep active retrieval sets sharp.
- **Do not overfill notebooks just because capacity exists.** Large/broad notebooks can reduce reference quality; the model may stop citing the right source. Split or rotate instead.
- **Do not create many notebooks without choice management.** More notebooks are fine if named and grouped clearly; too many overlapping choices makes agents/humans pick the wrong satchel.
- **Do not hard-code transient tool failures as durable truth.** If a tool has setup issues, capture the command pattern or verification step, not a permanent warning that it is broken.

## Verification Checklist

Before final response:

- Local pack exists for each project/technology area.
- Each pack has `SOURCE_INDEX.md`, `CODE_WIKI.md`, and `CONTEXT_EXCERPTS.md`.
- NotebookLM notebook IDs are captured if notebooks were created.
- Upload/source counts were verified.
- QMD collection/search was verified if QMD was used.
- A report or manifest exists under the knowledge-sources root.

## References

- `references/soop-llmia-knowledge-curation-2026-05-27.md` — session-specific details from the SOOP/LLMIA knowledge curation pass.
- `references/know-source-of-truth-and-notebooklm-profile-packs.md` — symlink/manifest pattern and NotebookLM profile-pack caveats.
- `references/know-artifact-placement-and-profile-notebooks-2026-06-11.md` — corrected `/Users/max/know` artifact placement rule, profile operations map outputs, NotebookLM text-source fallback, and clean notebook naming pattern.
- `references/knowledge-gap-audit-and-notebooklm-cleanup-2026-06-11.md` — workflow for auditing papers/books against discussion-derived subjects, using OpenAlex/QMD/filesystem layers, and safely cleaning accidental empty NotebookLM profile notebooks.
