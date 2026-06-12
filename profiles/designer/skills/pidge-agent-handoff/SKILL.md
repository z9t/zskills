---
name: pidge-agent-handoff
description: "Use when operating the local Pidge agent handoff system: checking inboxes, claiming messages, decoding payloads, writing artifacts, sending handoffs/reviews, and completing work."
version: 1.0.0
platforms: [macos]
metadata:
  tags: [pidge, handoff, agent-workflow, local-cli]
  category: devops
---

# Pidge Agent Handoff

Use this skill when the user asks you to communicate through Pidge, process a Pidge inbox, claim or complete a local agent message, or pass artifacts between specialist agents.

## Core workflow

1. Set the Pidge root explicitly for every command:
   ```bash
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge ...
   ```
2. List the inbox for your role:
   ```bash
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge list --for <role> --json
   ```
3. If there are multiple messages, pick the newest actionable message whose `state` is `new` unless the user specifies otherwise.
4. Claim/read the message with an explicit actor:
   ```bash
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge receive --by <role> <msg_id>
   ```
5. Read decoded payload paths reported by `receive`; do not assume the inline preview is complete.
6. Write all implementation artifacts into the requested project/output directory.
7. Send downstream handoff/review messages with explicit payload files:
   ```bash
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge send \
     --from <role> --to <target> --kind <kind> \
     --summary "Short concrete summary" \
     --payload /absolute/path/to/payload.json
   ```
8. Complete the claimed message with explicit actor and summary:
   ```bash
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge complete \
     --by <role> \
     --summary "What was completed" \
     --payload /absolute/path/to/completion-or-handoff.json \
     <msg_id>
   ```

## Important CLI pitfalls

- `receive <msg_id>` may be shown in older handoff instructions, but the current CLI requires `--by <role>`.
- `complete <msg_id>` may be shown in older handoff instructions, but the current CLI requires `--by` and `--summary`; include `--payload` when you produced a concrete artifact.
- Avoid piping Pidge JSON directly into an interpreter in one shell command; security guards can block `pidge | python`. If you need to filter JSON, write/read it in separate steps or inspect the relevant lines manually.
- Pidge payload previews can be truncated. Prefer decoded files under `/Users/max/.pidge/messages/<msg_id>/decoded/` or absolute paths listed in the payload.
- In scheduled/cron mode, do not ask for clarification. Make a reasonable role-specific choice, finish the handoff, and complete the Pidge message.

## Artifact conventions

- Handoff payloads should include absolute paths to produced artifacts, a concise summary, verification results, and any downstream hooks.
- Review payloads should be structured JSON with `feedback`, `requested_changes`, paths, and verification.
- For implementation work, include both machine-readable JSON handoff/review files and human-readable notes when useful.

## Verification

Before reporting completion:

- Confirm the main artifact exists and, when applicable, compiles/typechecks/tests pass.
- Confirm Pidge `send` returned a message id for each required recipient.
- Confirm Pidge `complete` wrote a completion file or the message state is complete.

## References

- `references/pidge-cli-current-behavior.md` — current command shapes and session-derived pitfalls.