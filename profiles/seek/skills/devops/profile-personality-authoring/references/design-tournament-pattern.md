# Design Tournament Pattern — Cross-Profile Creative Iteration

## When to Use

- Multiple creative profiles need to collaborate on a visual/UI project (e.g., designer, animator, swiftui developer)
- Kanban dispatch is too slow (single-sequence, dispatcher bottleneck)
- The work needs self-perpetuating iteration without constant manual nudging
- Each profile produces output that feeds the next one in a round-robin or specified order

## Protocol

### Directory Structure
```
~/Documents/Code/<project>-pipeline/
├── for-designer/       # designer reads from here
├── for-swiftui/        # swiftui reads from here
├── for-animator/       # animator reads from here
├── reviews/            # cross-profile review payloads
├── wireframe-roundN.excalidraw   # design output per round
├── implementation-roundN.swift   # code output per round
├── animation-notes-roundN.txt    # animation feedback per round
├── design-decisions-roundN.md    # design rationale per round
└── DESIGN-TOURNAMENT-PROTOCOL.md # shared protocol document
```

### Cron Setup
Each profile runs every 15 minutes with their specific prompt and handoff directory:
```
hermes cron create --name "auth-dish-designer" --schedule "every 15m" 
  --profile designer --workdir ~/Documents/Code/<project>-pipeline/
  --skills excalidraw sketch
```

### Pidge Handoff Pattern
Profiles communicate via Pidge — a local agent handoff system using JSON payloads:
- Each round, a profile reads the incoming payload from their `for-<profile>/` directory
- Produces their output (wireframe, animation notes, code)
- Writes a new payload to the next profile's `for-<profile>/` directory
- Includes a completed-round indicator to trigger the next cycle

### Round Structure
Each round contains:
1. **Previous output** — the artifact from the prior profile (wireframe, code, or notes)
2. **Review/critique** — focused feedback with specific suggestions
3. **New artifact** — the profile's contribution for this round
4. **Handoff note** — what the next profile should focus on

### Verification
- Check that all three profiles' cron jobs are running (`hermes cron list`)
- Verify each profile has the required skills installed
- Check the workdir exists and has the correct directory structure
- Monitor the pipeline directory for new round files appearing every 15-30 minutes

## Example: auth-dish Design Tournament

Three profiles iterated through 9 rounds:
- **designer**: Produced Excalidraw wireframes, design decisions, visual brief
- **animator**: Reviewed designs, produced animation notes and critiques
- **swiftui**: Built Swift implementations from wireframes and animation specs

Each round:
1. Designer produced wireframe → for-swiftui/
2. SwiftUI implemented → for-animator/
3. Animator reviewed with animation notes → for-designer/
4. Designer incorporated feedback → next wireframe

This produced 8 Swift implementations (17KB → 77KB), 9 Excalidraw wireframes, and 7 rounds of animation notes without any manual kanban nudging.

## Pitfalls
- Don't create cron jobs with the same interval as others if they contend for resources. Offset by 2-3 minutes.
- Ensure each profile has its workdir set to the pipeline directory for context injection.
- The Pidge payload must include a `completed_round` field to prevent double-processing.
- If a profile's cron fails silently, check its gateway logs — Hermes cron failures don't always surface in the main process.
