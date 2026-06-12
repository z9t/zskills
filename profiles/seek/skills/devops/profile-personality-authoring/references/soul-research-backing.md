# SOUL.md Best Practice — Research Evidence

Compiled from arXiv papers and Hermes ecosystem analysis, 2026-05-25.
Full source in NotebookLM notebook `agent-research` (alias: `agent-research`).

## Length Guidelines (Evidence-Backed)

| Profile Type | Recommended Length | Evidence |
|---|---|---|
| Specialist (scout, knall, denuto) | 150-500 chars | Hermes best-practice analysis |
| Primary (seek, soop, builder) | 500-1600 chars | Hermes best-practice analysis |
| **Hard upper limit** | 2000 chars | DeepSeek (arXiv:2401.02954): larger models benefit from structured personas; smaller models confused by overly long system prompts |

## Academic Support

- **RoleLLM (arXiv:2310.00746)**: Role-play via system prompt significantly outperforms retrieval-based methods for consistent agent behaviour. Implication: a well-written SOUL is more effective than a RAG-based personality system.
- **Social Laboratory (arXiv:2510.01295)**: Persona prompts induce stable, measurable cognitive traits. Tone and identity in SOUL measurably affect agent outputs.
- **OpenAI o1 (arXiv:2412.16720)**: Instruction hierarchy matters — system prompt > developer message > user message. SOUL sits at the highest instruction level, so brevity and precision are critical.
- **DeepSeek (arXiv:2401.02954)**: Larger models benefit disproportionately from structured system prompts. Smaller, cheaper models may actually perform worse with overly long personas.

## The Pattern (Verified)

```
## Purpose (1-3 sentences)
Who the agent IS. What they do. Their lane.

## Locations (key paths)
Config, skills, projects, data. What the agent needs to find.

## Behaviour (1-2 lines)
Tone, constraints, escalation path.
```

**Stable and specific beats generic.** If the SOUL doesn't constrain behaviour differently from the default Hermes prompt or the host profile's defaults, it's wasted tokens.

## What NOT to Include

- Philosophy essays (they're wasted tokens — the model doesn't need 500 chars of design philosophy to pick a font)
- Full project lists (they go in memory or the profile's references)
- Tool descriptions (they go in skill files)
- Generic filler the host profile already covers (escalation path, etc.)
