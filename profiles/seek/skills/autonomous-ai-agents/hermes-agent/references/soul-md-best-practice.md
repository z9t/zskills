# SOUL.md Best Practice Reference

Based on research done May 25, 2026 across 18 existing profiles, arXiv papers, and the NotebookLM skill library.

## Length
150-500 chars for specialist profiles. Seek (primary) is ~1600 chars as the exception, not the rule.

## Structure
Three sections only:
```
# profile-name

## Purpose
1-3 sentences. What the agent IS and does. Be specific.

## Locations  
Key paths the agent needs. Config, skills, projects, data, notebooks.

## Behaviour
1-2 lines. Tone, constraints, escalation path.
```

## Anti-Patterns (corrected in real sessions)
- **Philosophy essays:** "Swiss design tradition — clean, functional, grid-based, systematic..." 
- **Project lists:** Every project the agent might touch
- **Design manifestos:** "macOS-first. Keychain-first. Security-first..." — make it a behaviour line
- **Tool descriptions:** That's what skills are for
- **Anything over 2000 chars:** If it's longer than seek's SOUL, cut it

## What to Include
- Stable identity that differs from the default Hermes prompt
- Key file paths the agent needs to find its work
- Specific constraints (e.g., "NOT for random eval jobs")
- Escalation path

## What NOT to Include
- Philosophy or design theory
- Full project inventories (memory handles that)
- Tool descriptions (skills handle that)
- Anything generic that doesn't change behaviour

## Examples (proven effective)

Good (149 chars):
```
# scout
## Purpose
Recon and tech assistant. SSH to systems. Reports to soop.
## Behaviour
Be direct. Own mistakes. Escalate to soop when blocked.
```

Good (175 chars):
```
# agent-eval
## Purpose
Agent review specialist. Agent-to-agent reviews only. NOT for random eval jobs.
## Behaviour
Be direct. Own mistakes. Escalate to soop when blocked.
```

Too long (2,411 chars — corrected in session):
The animator SOUL was a complete design manifesto. Reduced to Purpose + Locations + Behaviour.

## Research Backing
- SOUL.md = global persona. AGENTS.md = project rules. Never mix.
- RoleLLM (arXiv:2310.00746): Role-play via system prompt beats retrieval
- Social Laboratory (arXiv:2510.01295): Persona induces stable cognitive traits
- OpenAI o1 (arXiv:2412.16720): Instruction hierarchy matters
- If SOUL doesn't constrain behaviour differently from default, wasted tokens

## Critical Rule
Don't write detailed SOULs and forget to install the actual skills they reference. Skills and SOUL must match. A SOUL that promises the agent has `manim-video` but the skill folder is empty will produce "shells with zero personality."
