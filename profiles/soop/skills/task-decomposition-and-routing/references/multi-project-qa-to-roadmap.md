# Multi-Project QA Review To Roadmap

Use when a user provides a QA/evaluation report spanning multiple project folders and asks for verification, decomposition, future phases, role allocation, or Kanban prep.

## Workflow

1. Confirm execution boundary first.
   - If the user says not to start Kanban or implementation, do not create boards/cards and do not assign workers.
   - It is OK to write requested planning/eval artifacts if explicitly asked.

2. Preserve the QA report per project.
   - For each referenced project, create or reuse `<project>/eval/`.
   - Write the project-specific section into a dated or clearly named markdown file.
   - If `eval/` already contains files, treat it as prior QA-eval output; avoid overwriting unless requested.

3. Verify before decomposing.
   - Re-run only safe checks named in the report when practical.
   - Inspect repo status, test scripts, and manifests enough to confirm or qualify each finding.
   - Label findings as verified, partially verified, not reproducible, or not checked, with exact commands/evidence.

4. Build a forward plan without execution side effects.
   - Create `<project>/plans/` and phase subfolders, or a shared `plans/<phase>/<project>.md` if the user requested centralised staging.
   - Near-term phases need specific task cards, acceptance checks, likely roles/agent types, and stop conditions.
   - Far-future phases can remain higher-level, but must state unknowns and discovery needed.

5. Role allocation.
   - Prefer existing agent/team roles when known: builder for implementation, qa-eval for independent test/verification, soop for judgment/sign-off, research/knowall for docs and evidence synthesis, specialist agents only when the work is outside current capability.
   - If a capability is missing, call it out explicitly rather than silently assigning it.

6. Kanban handoff prompt.
   - Write a prompt that can later create cards from the plan, but do not run Kanban unless explicitly authorized.
   - Include dependencies, gates, verification commands, and artifact paths.

## Output Checklist

- Per-project `eval/` artifact with the relevant QA section.
- Verification summary covering every reported blocker/warning.
- Multi-phase roadmap per project.
- Next-phase task/role decomposition with acceptance checks.
- A future Kanban/action prompt that is safe to paste when the user approves execution.
- Clear list of human gates and missing skills/capabilities.
