---
name: memory-distillation
description: "Distill bloated agent memory into topic-centered reference files. Use when memory is near capacity (85%+), has duplicate or contradictory entries, or the user asks to clean up / reorganize memory."
version: 1.0.0
author: seek
metadata:
  hermes:
    tags: [memory, organization, knowledge, cleanup]
    related_skills: [plan, project-documentation]
---

# Memory Distillation

When memory files (memory.md, user.md) are bloated, near capacity, or have accumulated duplicates/contradictions/stale data, distill them into a topic-centered reference structure.

## Trigger conditions
- Memory >85% capacity (check: wc -c on memory.md / user.md)
- User asks to "clean up memory", "distill memory", "organize memory"
- Multiple duplicate entries found across memory + user stores
- Contradictory information (e.g., SOUL.md length 150-2000 in one store, 150-500 in another)
- Stale timestamps (dates from weeks/months ago that are no longer relevant)

## Workflow

### Phase 1: Analysis
1. Read both memory stores with `read_file`: `~/.hermes/profiles/<profile>/memories/memory.md` and `user.md`
2. Identify:
   - **Duplicates**: same fact in both stores, or repeated in one store
   - **Contradictions**: differing values for the same fact (resolve: newer/more specific wins)
   - **Stale entries**: timestamps over a week old, resolved issues, completed tasks
   - **Critical rules**: entries that MUST be injected every turn (safety rules, infrastructure details)
   - **Reference material**: entries useful but not needed every turn (project details, person profiles, historical notes)

### Phase 2: Proposal
1. Propose topic-centered reorganization BEFORE making changes
2. Present: which entries move where, which stay, which get removed
3. Present estimated capacity reduction
4. WAIT FOR USER APPROVAL — do not modify memory without it

### Phase 3: Execution
1. Create topic-centered reference files (in profile's memories/ or org-ref/ directory)
2. Trim core memory files to critical-only
3. Add pointer to reference files from memory so future sessions can find them
4. Verify capacity reduction

## Topic categories for reference files
- **max.md**: User identity, preferences, hardware, credentials, communication style
- **drtim.md**: Dr Tim — personal, family, tech setup, profiles, projects
- **ops.md**: Infrastructure — servers, networks, VPN, backups
- **soops.md**: Soop hierarchy — naming, colours, roles
- **design.md** / **dev.md** etc.: Department-specific projects and profiles
- **profiles.md**: Complete profile → department mapping table

## Pitfalls

### Voice-to-text user
Max uses voice-to-text. Garbled output is the dictation system, not the user. When feedback arrives in big batches with apparent contradictions, PAUSE before assuming error — ask for clarification on ambiguous items. Don't overcorrect based on garbled input.

### Don't over-trim
Critical rules (never delete, certainty rule, stay in your lane, correction style) MUST stay in memory — they're injected every turn. Infrastructure details used frequently (z9t-hub SSH, macdaddy quirks) should also stay. Only move reference material.

### Resolve contradictions carefully
When the same fact appears differently across stores:
- Newer entry wins (timestamp or position)
- More specific entry wins (e.g., "150-500 chars" > "150-2000 chars")
- User's explicit correction wins over agent-inferred data
- Flag the contradiction and your resolution reasoning in the proposal

### Clean separation
Dr Tim content, z9t-hub content — isolate in their own sections. Main tree links to them briefly, doesn't inline them. "Don't pollute the map."

## Verification
After distilling:
1. wc -c on memory.md and user.md — confirm reduction
2. All critical rules still present in memory
3. Reference files exist and contain the moved content
4. Memory has pointer to reference files
