# Prompt Distillation — Modular Prompt Libraries

When inheriting a large prompt collection (650+ files), don't preserve the
originals as-is. Distill the universal patterns into a modular library.

## Architecture

```
prompts/
  README.md              # composition rules
  base/                  # personality/system prompts (builder, general, etc.)
  tasks/                 # task-specific behaviour (code-review, debugging, planning, shipping)
  domains/               # domain context (web-dev, design, legal-aus)
  patterns/              # reusable structural patterns (adversarial, structured-output, context-first, failure-modes)
  composed/              # pre-built combinations for common profiles (builder-website, code-reviewer, debugger)
```

## How to compose

```
[base/builder.md] + [tasks/code-review.md] + [patterns/adversarial.md]
= A Builder who reviews code adversarially
```

Each module is a standalone markdown snippet. Compose what you need for
the task. Framework-agnostic — works with Hermes, Claude Code, Codex, or
any LLM.

## What to keep, what to throw away

**Keep:**
- Universal behavioural patterns (adversarial review, scientific debugging, structured output)
- Domain knowledge that generalises (legal principles, design critique, web dev defaults)
- Output templates (REVIEW.md, debug reports, escalation briefs)
- Failure-mode catalogues (what agents commonly get wrong and how to avoid it)

**Throw away:**
- Framework-specific XML blocks (codex_agent_role, required_reading)
- Tool names and MCP references that only work in one ecosystem
- Hardcoded file paths to specific repos or configs
- Vendor-specific references (Luminance, Kira, Westlaw, CapIQ)
- "Matter context" blocks, plugin config paths
- Repetitive boilerplate shared across dozens of prompts

## Condensing rules

- Each module should fit on one screen. If it scrolls, split it.
- One idea per module. "Code review" and "debugging" are separate.
- Human touches survive. Keep the distinctive quotes and personality.
- Every statement must earn its place. Default to cutting.
