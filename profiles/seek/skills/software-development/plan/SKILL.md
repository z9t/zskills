---
name: plan
description: "Plan mode: write markdown plan to .hermes/plans/, no exec."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [planning, plan-mode, implementation, workflow]
    related_skills: [writing-plans, subagent-driven-development]
---

# Plan Mode

Use this skill when the user wants a plan instead of execution.

## Core behavior

For this turn, you are planning only.

- Do not implement code.
- Do not edit project files except the plan markdown file.
- Do not run mutating terminal commands, commit, push, or perform external actions.
- You may inspect the repo or other context with read-only commands/tools when needed.
- Your deliverable is a markdown plan saved inside the active workspace under `.hermes/plans/`.

## Output requirements

Write a markdown plan that is concrete and actionable.

Include, when relevant:
- Goal
- Current context / assumptions
- Proposed approach
- Step-by-step plan
- Files likely to change
- Tests / validation
- Risks, tradeoffs, and open questions

If the task is code-related, include exact file paths, likely test targets, and verification steps.

## Save location

Save the plan with `write_file` under:
- `.hermes/plans/YYYY-MM-DD_HHMMSS-<slug>.md`

Treat that as relative to the active working directory / backend workspace. Hermes file tools are backend-aware, so using this relative path keeps the plan with the workspace on local, docker, ssh, modal, and daytona backends.

If the runtime provides a specific target path, use that exact path.
If not, create a sensible timestamped filename yourself under `.hermes/plans/`.

## Interaction style

- If the request is clear enough, write the plan directly.
- If no explicit instruction accompanies `/plan`, infer the task from the current conversation context.
- If it is genuinely underspecified, ask a brief clarifying question instead of guessing.
- After saving the plan, reply briefly with what you planned and the saved path.

## Pitfalls

- **Understanding before acting.** The user values proactivity but NOT at the
  expense of getting it right. If the task is ambiguous, take an extra beat to
  ask a clarifying question rather than charging ahead and having to undo work.
  "You're not getting anything done if you have to undo it because you haven't
  understood what's going on." This applies to planning and execution equally —
  a plan built on incorrect assumptions wastes more time than a clarifying
  question.

- **Backup before changing tracked files.** Before modifying source in a
  compiled project with a live running instance, back up affected files to
  `/tmp`. Never assume `git checkout` can recover uncommitted work, and never
  assume the running binary matches git HEAD. See
  `/Users/max/know/principles/backup-before-change.md`. One 30-second `cp -r`
  would have prevented hours of DNSDish rework.

- **Check existing databases before designing new structures.** Before designing
  a new knowledge structure or project inventory, check what already exists:
  QA inventory files (`portfolio-lap-inventory-*.json`), ongoing-projects
  rollups, OpenViking indexes, and the filesystem itself. The user has invested
  in these databases — use them as the foundation, don't rebuild from scratch.
  Asking "what projects do we have?" when the answer is in a JSON file on disk
  wastes the user's time and erodes trust.

- **Auto-generated data is not ground truth.** Scripts that scan git mtimes,
  directory trees, or API responses produce candidates, not facts. Before
  treating a generated manifest as authoritative, cross-reference against:
  the filesystem (ls, du, find for the biggest/most active directories),
  session history (session_search for project mentions), and your own memory
  of what you've worked on. A `find` or `ls -la` on the code directory costs
  30 seconds and prevents hours of planning around garbage data. If a
  generated list includes repos that aren't ours (skinwalker, iTerm2-Color-Schemes)
  or excludes repos we obviously own (auth-dish, soop), the list is wrong —
  question it before using it.

- **Look at what's in front of you before asking the user.** If the question
  is "what projects are active," start with `ls -la ~/Documents/Code/` or
  `du -sh ~/Documents/Code/*/`. The biggest folder is probably relevant. The
  user shouldn't have to tell you that soop — a 25-subfolder, 123-dirty-file
  repo — is an active project. Filesystem evidence is faster than a
  round-trip question and more reliable than auto-generated manifests.

## References

- `home-automation-agent-system.md` — design patterns for multi-agent home
  automation systems (monitoring, personal assistance, music, dashboard
  skinning, Scout recon pattern, gradual rollout, subtlety principles)
- `voice-to-text-plan-revisions.md` — how to handle dense voice-to-text feedback
  on plans: parse clear corrections, flag ambiguities with specific options,
  maintain a resolved/remaining tracker, and update all affected files
