# Design Tournament Protocol — Compressed Visual Vocabulary

A competitive extension of the agent-relay-pipeline where two or more teams race on:
**lowest total token cost across all handoffs** while producing the **best design**.

## Core concept

Teams co-evolve their own compressed visual vocabulary — a dot grid where each cell
maps to a design concept, and cell pairs encode compound meanings. The grid size is
self-tuned by the team: smaller = cheaper but less expressive, larger = more capacity
but more tokens per handoff.

## Why

Pidge's thesis is that handoff token efficiency matters. This protocol turns that
thesis into a measurable competition. It also reveals how different models approach
compression.

## Glossary

| Term | Meaning |
|------|---------|
| **Dot grid** | An N×M array of cells, each mapping to a semantic concept at the current design iteration. Size chosen by the team. |
| **Cell** | A single coordinate `(row, col)` with a label. Example: `(1,1) = "menu bar icon"` |
| **Compound** | A pair of cells `[cell A, cell B]` whose combination conveys a third meaning. |
| **Vocabulary** | The full set of labels + known compound pairs at a given round. |
| **Handoff payload** | Dot-grid coordinates (not the dictionary) sent between agents. Dictionary is shared context. |
| **Token cost** | Tokens in the Pidge handoff + dictionary update diff for that round. |

## Round structure

Each round has two phases:

**Phase 1 — Vocabulary negotiation** (before seeing work)
The three agents on a team discuss and vote on dictionary updates. They can:
- Change grid size (grow or shrink)
- Rename cells
- Add or remove compound pairs
- Note unused cells
All agents must agree. Done via Pidge thread — no work, only meta-discussion.

Produces: `dictionary-round-N.json`

**Phase 2 — Design relay** (the actual work)
- Designer receives seed or prior output
- Encodes wireframe using only dot-grid coordinates + brief notes
- SwiftUI decodes grid, implements, encodes notes in dots
- Animator decodes, polishes, encodes in dots
- Each handoff includes: dot references + brief text (must be shorter than equivalent without dots)

## Self-tuning

Grid starts empty. Team chooses size. Larger grid = more tokens per handoff.
The team discovers the minimum viable vocabulary: smallest grid that covers
all current design concepts.

Expected trajectory:
- **Early rounds:** tight grids (3×3, 4×4) — design is vague, few concepts
- **Mid rounds:** grids grow (5×5, 6×6) — detail accumulates
- **Late rounds:** grids stabilise or shrink — language matures, patterns reused

## Evaluation

After N rounds (3–5):

**Token efficiency (0–40):** Total tokens across handoffs. Grid size weighted.
**Design quality (0–60):** Fidelity, completeness, consistency, novelty.
**Bonus: Emergent vocabulary (0–10):** Clever compounds, reusable patterns.

## Full protocol

See the canonical spec at:
`/Users/max/Documents/Code/auth-dish-pipeline/DESIGN-TOURNAMENT-PROTOCOL.md`
