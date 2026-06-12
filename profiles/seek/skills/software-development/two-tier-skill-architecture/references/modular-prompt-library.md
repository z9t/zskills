# Modular Prompt Library Pattern

Distilled from 650+ prompts across Codex GSD, Anthropic legal plugins, and
custom profiles. Established 2026-05-19.

## The Rule

Don't write monolithic hard-coded prompts. Build a library of modular snippets
that compose based on the task. The user explicitly prefers this approach:
"rather than writing all these hard-coded ones, and just having little snippets
that come in. Or it better do task related."

## Library Structure

```
prompts/
  README.md              — composition guide
  base/                  — personality/system prompts (~150-900 chars each)
    builder.md           — ships working code
    general.md           — capable generalist
  tasks/                 — task-specific behavior snippets (~800-1000 chars)
    code-review.md       — adversarial review stance
    debugging.md         — scientific debugging method
    planning.md          — structured implementation planning
    shipping.md          — deployment/release checklist
    writing.md           — documentation and prose
    research.md          — research methodology
  domains/               — domain-specific context (~700-1000 chars)
    web-dev.md           — web development defaults
    design.md            — design critique principles
    legal-aus.md         — Australian legal context
  patterns/              — reusable structural patterns (~400-1000 chars)
    adversarial.md       — assume defects, prove otherwise
    structured-output.md — output templates (REVIEW.md, debug reports)
    context-first.md     — read before acting
    failure-modes.md     — common agent failures to avoid
  composed/              — pre-built combinations for common profiles
    builder-website.md   — Builder for website programs
    code-reviewer.md     — standalone adversarial reviewer
    debugger.md          — standalone scientific debugger
```

## Composition Method

```
[base/builder.md] + [tasks/code-review.md] + [patterns/adversarial.md]
= A Builder who reviews code adversarially
```

```
[base/general.md] + [tasks/research.md] + [domains/legal-aus.md]
= A general agent conducting Australian legal research
```

Each module is self-contained (150-1000 chars). They don't reference each
other — they're designed to stack without conflict. The composed/ directory
provides pre-built combinations for the most common profiles.

## Why Modular

- **Single monolithic prompts rot.** When the domain changes, the whole thing
  needs updating. Modular snippets can be updated independently.
- **Reuse across profiles.** The adversarial pattern works for code review,
  design critique, and legal analysis. Put it in patterns/, use it everywhere.
- **The "pit" use case.** The user wants a place to try different prompt
  combinations for different tasks. Mix and match base+task+domain for
  whatever comes up.
- **Compact = valuable.** "I just don't want them to be too full of heaps of
  stuff and then each thing you put in there has less value." Each snippet
  carries its weight. No filler.

## Sourcing Rules

- Every snippet must have traceable origin. The README states the source repos.
- Distill from existing prompts — don't invent from scratch.
- Strip framework-specific scaffolding (Codex XML blocks, GSD phase references,
  Claude plugin paths). Keep the universal pattern.
- Preserve the "vibe" — the conversational, principle-based voice that
  distinguishes these from generic AI system prompts.

## Canonical Location

`/Users/max/Code/skillmd/prompts/` — the prompt library lives alongside the
skills library. Backups at `/Volumes/T5/skills-prompts-backup-20260519/`.
