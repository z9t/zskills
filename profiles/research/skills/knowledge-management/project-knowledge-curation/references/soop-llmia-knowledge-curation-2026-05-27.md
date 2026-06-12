# SOOP / LLMIA Knowledge Curation Pass — 2026-05-27

This reference captures session-specific detail from a project knowledge curation pass. Use it as an example pattern, not as a universal fixed project list.

## User Goal

The user asked to curate and maintain knowledge sources for active projects, use the Hermes `code-wiki` documentation process, and create NotebookLM notebooks for each project plus additional technology notebooks where helpful.

Important user framing:

- Treat this as persistent project knowledge infrastructure.
- Use code-wiki style architecture/source summaries.
- Create project-level notebooks and technology-level notebooks.
- Keep local durable artifacts so future agents can reconstruct the work.

## Local Artifact Root

Created source packs under:

```text
/Users/max/know/projects/knowledge-sources/
```

Main files:

```text
/Users/max/know/projects/knowledge-sources/PROJECT_KNOWLEDGE_CURATION_REPORT.md
/Users/max/know/projects/knowledge-sources/knowledge-source-manifest.json
/Users/max/know/projects/knowledge-sources/notebooklm-upload-results.json
```

Each project/technology directory contained:

```text
SOURCE_INDEX.md
CODE_WIKI.md
CONTEXT_EXCERPTS.md
```

## NotebookLM Notebooks Created

Project notebooks:

- Project: SOOP Control Surface — `982a84c3-3600-4ade-b76d-d1959eb70b84`
- Project: LLMIA Inherent Ability — `e8cf7f62-2d50-4f45-ab42-9b99edda8cdb`
- Project: AOK.dev & Public Sites — `de6eda59-693b-4d79-9fef-4fafa3dbef28`
- Project: A-Eyes Visual Verification — `2219252f-48be-464e-b6a6-975255dd83f5`
- Project: Pidge Agent Bus — `f974ac31-aab5-4453-a3a8-079ba5a026bf`
- Project: Whiffler Web Intelligence — `829a11c2-6078-4808-aa08-67dcace8f3e7`
- Project: Rizz/Fizz/Rizzfizz Design Intelligence — `1623e800-d92b-4a21-82b3-e018cb3fa15f`
- Project: DNSdish/Authdish Deployment Infrastructure — `0299a623-ae50-4b1c-99d3-287ec2322dfa`
- Project: Brief Weaver — `615613ff-2a24-4274-bd60-9c459b884a0c`
- Project: 200ok Web/Scrape Nucleus — `1bfabad6-3a80-458e-9f0a-418576ca0710`
- Project: Utilities & Developer Tooling — `3d45c0e4-80fb-4dd8-b546-295989d9b514`

Technology notebooks:

- Technology: Agent Harnesses, Evaluation & Baselines — `068042a4-995d-40e3-84f7-674735868124`
- Technology: Mac/Apple Local Intake & Menu Bar Apps — `0b7498b6-a1f4-473a-bc7d-9e9444808775`
- Technology: Visual QA, Web Intelligence & Design Systems — `71b52f40-49fd-4a5f-8b97-d1d34a0c8bb0`
- Technology: DNS/Auth/Provider Operations — `a3ce1e46-fe41-4228-b6bf-92d1dd1adee0`

Each notebook received three initial sources: `SOURCE_INDEX.md`, `CODE_WIKI.md`, `CONTEXT_EXCERPTS.md`.

## Local Project Grouping Used

The pass grouped folders into project systems:

- SOOP: human-facing intake/control layer for Reminders, Notes/#soop, email/web/app/menu-bar, routing, skills, boops.
- LLMIA: LLM Inherent Ability evaluation ecosystem across llmia.dev, llmia.online, llmia.live.
- AOK.dev/public sites: public/project umbrella and website layer.
- A-Eyes: visual feedback, screenshot/video evidence, UI/animation QA, workbench verification.
- Pidge: agent bus, routing, receipts, task transport.
- Whiffler: web technology intelligence and external signal collection.
- Rizz/Fizz/Rizzfizz: design/style/colour intelligence.
- DNSdish/Authdish: DNS/auth/keychain/provider/API substrate.
- Brief Weaver: design/context-to-brief generation.
- 200ok: web scrape/check/site intelligence nucleus.
- Utilities: reusable developer tooling and starter shells.

## QMD Collection

Added a QMD collection for the curated source packs:

```bash
qmd collection add /Users/max/know/projects/knowledge-sources knowledge-sources --pattern '**/*.md'
qmd search 'SOOP LLMIA A-Eyes Pidge' -c knowledge-sources -n 5
```

The collection indexed 45 markdown source files during this session.

## Technique Lessons

- A bounded Code Wiki pass is appropriate for first-stage NotebookLM seeding; exhaustive module-by-module documentation should be reserved for priority repos.
- NotebookLM notebooks benefit from small curated source packs rather than raw repo dumps.
- Technology notebooks are useful when a stack cuts across multiple project repos.
- Always write a durable local report/manifest before final response so a future agent can recover the notebook IDs and source structure.

## Recommended Next Expansion

- Generate full code-wiki docs for priority repos only: SOOP, A-Eyes/a-eyes_mk2, Pidge, DNSdish/Authdish, LLMIA.
- Add external comparables/papers after local source packs settle.
- Add a refresh job later: regenerate source packs, update QMD, upload NotebookLM sources, emit changes.
