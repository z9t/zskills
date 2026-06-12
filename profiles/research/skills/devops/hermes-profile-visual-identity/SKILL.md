---
name: hermes-profile-visual-identity
description: "Maintain Hermes profile visual identity: skins, icons, iTerm colours, legend grouping, and department colour doctrine without trampling manual edits."
category: devops
---

# Hermes Profile Visual Identity

Use this when creating, auditing, or correcting Hermes profile colours, skins, icons, iTerm tab colours, deck/legend mappings, or department visual identity.

## Core rules

1. Treat profile colour work as design-system work, not ad-hoc theming.
2. Inspect current files before changing anything:
   - `~/.hermes/profiles/<profile>/config.yaml`
   - `~/.hermes/profiles/<profile>/profile.yaml`
   - `~/.hermes/profiles/<profile>/skins/*.yaml`
   - `~/.hermes/profiles/<profile>/icons/*`
   - org docs under `/Users/max/org/**` when working on SOOP/departments.
3. If the user is still drafting colours, do not send Kanban messages, create cards, or patch files. Return a clean prompt/brief instead.
4. Before applying changes, make backups of edited skin/icon/config files.
5. Preserve manual/newer edits. If there is a conflict between a live file and an older doctrine card/doc, ask or produce a diff plan instead of overwriting.
6. Keep badge backgrounds transparent unless explicitly told otherwise.
7. Badge text/icon colour should match the profile highlight colour.
8. Group legends by department, not alphabetically, unless the user asks for an alphabetical inventory.
9. Exclude retired/test profiles from the main legend; optionally list them under a separate debug/test section.
10. Keep red free where possible for board warning/status indicators; avoid using bright red as a normal profile colour.

## Current department colour doctrine

See `references/current-profile-colour-doctrine.md` for the latest session-derived working map. Treat it as a working doctrine, not eternal law: direct newer user corrections win.

## SOOP/departments

- Main `soop` should stand out in yellow/amber.
- Department SOOPs are head/coordinator/orchestrator profiles, not ordinary workers.
- Department SOOPs use badge text `S` with transparent background.
- `arch` was erroneous/retired and should not be revived in legends or canonical maps.

## Workflow for safe updates

1. Produce an inventory: profile exists/absent, tags, skin name, highlight colours, icon colours.
2. Compare inventory to the requested doctrine.
3. Separate:
   - docs/legend changes
   - actual Hermes profile skin/icon/config changes
   - profile creation/rename/deletion
4. Apply only the requested layer. The user often wants to understand the state before changing it.
5. Verify YAML parses and `hermes profile show <profile>` works for any profile whose config was touched.
6. Summarise exactly what changed and exactly what was intentionally left alone.

## Pitfalls

- Do not infer that org/profile specs are active Hermes profiles. Check `~/.hermes/profiles` separately.
- Do not treat completed Kanban colour-doctrine cards as newer than the user's live corrections.
- Do not include `arch`, `seek-t002`, `schitzo`, `proofreader`, or `testy` in the main legend unless the user reverses that.
- Do not collapse adjacent departments into one colour just because a generated skin did so; the deck needs quick visual distinction.
