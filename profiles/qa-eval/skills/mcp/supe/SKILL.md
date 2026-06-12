---
name: supe
description: Use when the user invokes /supe, asks Hermes to ask Supe, query the supervisor relay, check supervisor todos/workers/approvals, or route a status/triage prompt to the z9t-hub Hermes supe profile.
version: 1.0.0
author: z9t
license: MIT
metadata:
  hermes:
    tags: [supe, supervisor, mcp, z9t-hub, relay]
    related_skills: [native-mcp]
---

# Supe

## Overview

Supe is the operator-facing relay for the supervisor MCP federation on Z (`z9t-hub`). It is a Hermes profile, not a normal local skill:

- Z profile: `/home/z9t-hub/.hermes/profiles/supe`
- Z wrapper: `/home/z9t-hub/.local/bin/supe`
- Claude command reference: `/home/z9t-hub/.claude/commands/supe.md`
- Main MCPs: `supervisor` at `https://ops.z9t.me/mcp`, `agentic-inbox` at `https://m.z9t.me/mcp`
- SOOP mail namespace: prefer `soop.work` addresses for new SOOP references (`doop@soop.work`, `tasks@soop.work`, `dev@soop.work`, `ops@soop.work`, `design@soop.work`, `intel@soop.work`, `rend@soop.work`, `m2@soop.work`, `hub@soop.work`, `mm@soop.work`). Keep `z9t.me` addresses as fallback until external delivery to `soop.work` is verified. See `SOOP_AGENTIC_INBOX.md`.

Use it for status, triage, pending approvals, todos, workers, sessions, runner leaderboard, and short operator relay requests.

## When to Use

- User says `/supe ...`
- User asks to ask Supe, the supervisor, the supervisor relay, or the ops MCP
- User wants pending approvals, worker/session status, todos, triage, or runner leaderboard via the supervisor federation

Do not use this skill for general coding, long research, or repeated polling.

## Workflow

1. If no prompt was provided, ask the user what to send to Supe and stop.
2. If this session is already the Z `supe` profile, do not recurse through `supe`; answer using the loaded supervisor MCP tools when available.
3. Otherwise, read `~/Documents/Code/fleet/CANONICAL_FLEET.md` before making fleet/SSH claims.
4. Route to Z. As of 2026-05-04, the canonical target is `z9t-hub@100.123.250.84`.
5. Put the prompt in a temp file and transfer it to Z. Do not inline complex prompts through SSH.
6. Run Supe from a login shell so `~/.local/bin/hermes` is on `PATH`.
7. Report Supe's response verbatim, plus one line confirming it was routed through Hermes profile `supe` on Z.

## Run Pattern

For a prompt stored locally at `/tmp/supe-prompt.txt`:

```bash
scp /tmp/supe-prompt.txt z9t-hub@100.123.250.84:/tmp/supe-prompt.txt
ssh -o BatchMode=yes z9t-hub@100.123.250.84 'bash -lc '\''supe chat -Q -q "$(cat /tmp/supe-prompt.txt)"'\'''
```

If already on Z:

```bash
bash -lc 'supe chat -Q -q "$(cat /tmp/supe-prompt.txt)"'
```

Direct non-login SSH can fail with `exec: hermes: not found`; that is a PATH issue, not proof that Supe is missing.

## Common Pitfalls

1. Treating Supe as installed everywhere. It lives on Z.
2. Calling `supe` from non-login SSH and mistaking PATH failure for deletion.
3. Sending shell-sensitive prompts inline over SSH.
4. Auto-approving supervisor actions. Approvals require explicit operator instruction.

## Verification Checklist

- [ ] `ssh ... 'bash -lc "command -v supe; command -v hermes"'` finds both commands on Z.
- [ ] `/home/z9t-hub/.hermes/profiles/supe/SOUL.md` exists.
- [ ] `/home/z9t-hub/.hermes/profiles/supe/config.yaml` includes the supervisor MCP config.
- [ ] Response is reported verbatim, with routing method disclosed.
