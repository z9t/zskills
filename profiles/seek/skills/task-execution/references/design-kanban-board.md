# Design Kanban Board Pattern

## Purpose
Create a separate kanban board for visual design work (UI/UX, icons, branding, mockups) decoupled from development. Designers work ahead of features — designs connect later when features are ready.

## Why separate
- Design work has different cadence than development
- Designers (ava-design-z, emma-ui-z, designer) shouldn't be blocked by dev pipeline
- Design decisions feed into development, not the other way around
- Prevents kanban list pollution between design and engineering

## Setup

```bash
hermes kanban boards create "design" --description "Visual design, UI/UX, icons, branding, mockups"

# Also create on z9t-hub:
ssh Z 'hermes kanban boards create "design" --description "..."'
```

## Workflow
1. Design cards are created on the design board
2. Designers pick up cards, produce mockups/icons/decisions
3. Output goes to design references (NotebookLM, project docs)
4. When dev features are ready, designs are already waiting

## Assignees
- ava-design-z / ava — design review, brand decisions
- emma-ui-z / emma — UI agent, interfaces
- designer / desi — visual design (Swiss tradition)

## Notes
- Design board exists on both Max (local) and z9t-hub
- Default board is restored after design work: `hermes kanban boards switch default`
