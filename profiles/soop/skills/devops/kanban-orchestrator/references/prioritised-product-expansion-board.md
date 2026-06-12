# Prioritised product-expansion board pattern

Use this when the user wants one project prioritised and also wants to expand or rename its product scope.

## Core rule

Do not let product expansion outrun blocker remediation. Create a dedicated board/workstream for the new product direction, but gate expansion cards behind the current red checks.

## Recommended task graph

1. `architect` — Stage 00 gate and product boundary
   - Defines canonical commands, cwd/env/runtime, green/red criteria, and what the new product name means for this phase.
   - Explicitly separates current repo/package names from product/workstream names.
   - Defines safety boundaries: secrets, live APIs, destructive writes, credentials, provider calls.

2. `research` — capability inventory in parallel
   - Inventories donor modules/tools/roles and safe integration seams.
   - Reads docs/code structure only; does not access real secrets or live credential stores.
   - Recommends synthetic fixtures for tests.

3. `builder` — blocker fix after Stage 00
   - Starts only after the architect's Stage 00 command spec is complete.
   - Fixes the nearest red gate first, with TDD and exact command evidence.

4. `architect` — product architecture/backlog after Stage 00 + inventory
   - Synthesizes package/product naming, role model, module boundaries, migration risks, threat model, and next builder-ready cards.

5. `qa-eval` — independent verification after builder
   - Re-runs the exact canonical commands in a clean shell.
   - Reports PASS/FAIL without implementation changes.

6. `knall` — phase-gate synthesis after architecture + QA
   - Classifies recommendations as CERTAIN/LIKELY/SPECULATIVE/DISCARD.
   - Decides whether the next cycle should be rename, donor integration, or more stabilization.

## Handoff details to include

- What needs doing, who is doing it, success criteria, and actual deadline.
- Board slug and default workdir.
- Source paths for current project and donor projects.
- Safety line: no real secrets, no live providers, no destructive credential writes unless the task explicitly approves them.
- Dependency links using parent IDs, not prose-only "wait for X" instructions.

## Example boundary language

"Near-term product/workstream name is `<new-name>`. Existing repo remains `<path>` for now. `<donor-a>` and `<donor-b>` are in scope as capability/role donors only via synthetic fixtures and explicit architecture/security gates. The current red gate comes first."
