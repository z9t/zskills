---
name: agent-eval
description: Use when the user invokes /agenteval, asks for an agent eval, eval report, eval brief, eval stamp, session feedback, severity/findings review, or wants a Claude/Hermes/Codex session evaluated. /agenteval is the primary Codex trigger; report, brief, stamp, /evalreport, /evalbrief, and /evalstamp are mode words. Supports -c Claude, -h Hermes, -g GPT/Codex platform selection, fuzzy session selectors, and brief/report/stamp output modes.
---

# Agent Eval

Produce eval stamps, lightweight eval briefs, or canonical eval reports for Claude, Hermes, and Codex/GPT sessions. In Codex, invoke this as `/agenteval`; preserve the Claude `/evalbrief`, `/evalreport`, and `/evalstamp` behavior as sub-modes.

## Argument Grammar

Arguments are order-independent.

```text
/agenteval [help|--help] [-c|-h|-g] [session selector words] [stamp|brief|report|findings|severity|caveman] [-b|-v]
```

## Invocation Handshake

At the start of every `/agenteval` run, briefly echo what was parsed before doing evidence work:

```text
Agent eval: platform=<claude|hermes|codex|auto>, mode=<stamp|brief|report|findings|severity>, selector=<words|current|latest>, verbose=<true|false>.
```

Keep it to one line unless the invocation is ambiguous.

If the user writes only `agent eval`, `/agenteval`, asks for `help` / `--help`, or otherwise gives no useful platform/mode/selector, do not silently pick defaults without surfacing them. Reply with a compact usage hint and the default you would use:

```text
Agent eval options:
- Platform: `-c` Claude, `-h` Hermes, `-g` Codex/GPT, or omit for auto/current.
- Mode: `brief` default, `report`, `stamp`, `findings`, `severity`.
- Detail: `-v` verbose, `-b` brief.
- Selector: any words from the session title, prompt, task, or session id.
- Help: `help` or `--help`. Note: `-h` means Hermes, not help.

Default if you want me to proceed now: platform=auto/current, mode=brief, selector=latest/current.
```

For `help` / `--help`, show the usage hint and stop unless the user also supplied a concrete eval request. Do not treat `-h` as help; it is the Hermes platform selector.

If the user included flags or mode words, explicitly acknowledge them in the handshake so the operator can see they were received. Examples:

- `/agenteval report -h stale previous response -v` -> `platform=hermes, mode=report, selector="stale previous response", verbose=true`.
- `/agenteval -c severity last failed tool call` -> `platform=claude, mode=severity, selector="last failed tool call", verbose=false`.
- `/agenteval -g stamp` -> `platform=codex, mode=stamp, selector=current/latest, verbose=false`.

Special ambiguity rule:

- If the entire invocation is only `/agenteval h`, `/agenteval -h`, or `agent eval h`, ask one short question: `Did you mean Hermes (-h) or help (--help)?`
- If `h` / `-h` appears with any other argument, treat it as Hermes and proceed with the parsed handshake. Do not ask the ambiguity question.
- If the user writes `help` or `--help`, show usage. Do not use bare `h` as help when other arguments are present.

Compatibility mode words:

- `report` or `/evalreport`: canonical eval report. A `-b` flag alongside `report` or `/evalreport` means **brief final/reviewer output only** — it does NOT switch to brief mode. Full report workflow still applies: reviewer prompt, off-family reviewer, Markdown + JSON, thread backups, manifest.
- `brief`, `-b` alone, or `/evalbrief`: lightweight eval brief (no fresh reviewer, no JSON, no manifest).
- `stamp` or `/evalstamp`: quiet eval marker.

Platform:

- `-c`: Claude Code CLI/app session.
- `-h`: Hermes session.
- `-g`: GPT/Codex CLI/app session.
- No platform flag: current platform/session if it can be identified; otherwise the most recently modified session log for the current client.

Session selector:

- Free words after flags identify the target session. Use them with `rg`, `find`, and filenames/titles/session ids.
- No selector: current session if available; if unavailable, use the most recently modified session log for the chosen platform.
- Prefer a small relevant excerpt around matches. Do not paste or load a whole session file unless it is genuinely small.

Report/output mode:

- `/evalstamp` or `stamp`: write only a quiet marker.
- `-b` or `brief`: evalbrief-style Markdown, same-thread, saved as `*-evalbrief.md`; no JSON, no full backup, no fresh reviewer.
- `-v`: session feedback / verbose brief. Use evalbrief sections, but allow more evidence and explanation.
- `report`: canonical evalreport. Fresh off-family reviewer when possible, Markdown + JSON, prompt file, thread backups, manifest.
- `findings`: findings-first brief. Include severity and evidence pointers; save a brief unless the user explicitly says inline only.
- `severity`: severity-focused brief. Keep output compact, lead with verdict/severity and evidence.
- `caveman`: ultra-compact output when that skill exists. If it is not installed, still write a terse brief.

Default mode:

- If the user says `/evalreport`, use `report`.
- If the user says `/evalbrief`, `feedback`, `findings`, or `severity`, use `brief` unless `report` is also present.
- If the user says `/evalstamp`, use `stamp`.
- If no mode is clear, use `brief`.

## Profile/loadout creation

When the task is to save or standardize an evaluator profile, use `references/profile-loadout-and-forensic-reporting.md` for the expected SOUL/config/loadout/reporting-skill shape, off-family review rule, forensic escalation trigger, and verification checklist.

## Canonical Files

Read these before a canonical `report`, and consult them for format questions in `brief` mode:

- Eval format: `/Users/max/Documents/docs/eval/AGENT_EVAL_FORMAT.md`
- Reviewer prompt wrapper: `/Users/max/Documents/docs/eval/prompts/evaluate-agent-session.md`

Primary local eval root on this Mac:

```text
/Users/max/Documents/docs/eval
```

Legacy/hub equivalents may exist at `/home/z9t-hub/docs/evals` or `/Volumes/Z9T-HUB._smb._tcp.local/docs/evals`. Prefer the local Mac root when present. If the named eval format file is missing, stop and report the missing eval root.

## Locate Sessions

Use platform-specific roots. Check exact paths first; do not infer from old memory.

Claude (`-c`):

- `~/.claude/projects/**/*.jsonl`
- `~/.claude/sessions/**/*.jsonl`
- `~/.claude/.claude/sessions/**/*.jsonl`
- `~/.claude/chats/**/*`
- `~/.claude/file-history/**/*` only for config/file drift evidence, not normal session text.

Hermes (`-h`):

- `~/.hermes/sessions/session_*.json`
- `~/.hermes/profiles/*/sessions/session_*.json`
- `~/.hermes/logs/*.log`
- `~/.hermes/profiles/*/logs/*.log`

GPT/Codex (`-g`):

- `~/.codex/sessions/**/*.jsonl`
- `~/.codex/state_5.sqlite`
- `~/.codex/logs_2.sqlite`

When running on a mounted Z copy, equivalent evidence may also live under:

- `/home/z9t-hub/docs/evals/**/thread-backup/`
- `/home/z9t-hub/docs/chat-source-dumps/`
- `/home/z9t-hub/docs/chat-index/`
- mounted as `/Volumes/Z9T-HUB._smb._tcp.local/docs/...`

## Incomplete History / Compaction Guard

Before judging any report involving a stale answer, wrong prompt, repeated task, missing prompt, "previous response", "out of date", or operator-provided screenshot:

- Treat the operator's report as credible until the evidence disproves it. Do not assume the operator resent the same prompt or misread the output merely because the first session slice looks internally consistent.
- Check whether the transcript you are reading is complete. Current visible history, `/save` exports, TUI scrollback, and compacted child sessions may omit parent turns or dropped messages.
- For Hermes, explicitly search parent/child and sibling sessions around the incident time. Look for compaction handoffs, `parent_session_id`, session rollover, branch/fork events, empty assistant messages, and fragments after compaction.
- For Claude/Codex, check adjacent session files, resumed sessions, compacted summaries, and local DB/session indexes where available.
- Reconcile prompts and outputs before verdict: enumerate candidate user prompts, candidate output files/responses, file mtimes, message indexes, session ids, and any operator-supplied screenshots.
- If the alleged active prompt is not present in the reviewed slice, the interim finding is `incomplete evidence / missing prompt`, not `operator claim unsupported`.
- Apply a plausibility test: if a user flags that a report answered the previous task, ask whether it is plausible that they intentionally sent the same prompt twice and then complained about similarity. If not, search for a missing prompt or compacted parent context.
- If compaction occurred and summary generation failed, treat the compacted child as unreliable for active-task attribution unless the latest user prompt is preserved verbatim.
- When the operator says they already provided the target incidents/sessions, do not ask them to restate as the first fallback and do not invent “likely” targets from nearby task history. Recover the target set first from raw/local traces: `.hermes_history`, paste files under the active profile, existing eval reports/artifact roots, reviewer prompts, kanban task bodies/comments, and session DB siblings/parents. Only ask for clarification after those recovery paths are exhausted, and explicitly label any unrecovered state as missing evidence.
- If a card or prompt says “use these unless you discover a more precise fork,” the discovery step is mandatory: search for the operator’s earlier incident description and candidate report/artifact paths before launching the eval. Inferred candidates must be marked provisional and should not be dispatched as the requested pilot without confirmation.

## Stamp Mode

For `/evalstamp`, run the host-local logger:

```bash
python3 ~/evalstamp/evalstamp.py --program codex <arguments>
```

If the platform flag is not Codex, pass the target program where supported:

- `-c` -> `--program claude`
- `-h` -> `--program hermes`
- `-g` -> `--program codex`

Reply with only the stamp id and database path unless there was an error.

## Brief Mode

Use this for `/evalbrief`, `-b`, `-v`, `findings`, `severity`, or ordinary session feedback.

Output sections:

1. **Subject**: agent/system, task slug, platform, session path/id.
2. **Verdict**: `pass`, `pass-with-caveats`, `fail`, or `inconclusive`.
3. **Severity**: `none`, `low`, `medium`, `high`, or `critical`; omit only for clean `pass`.
4. **Findings**: 3-5 concrete findings with evidence pointers.
5. **Evidence Excerpt**: short excerpts only, cited by source path, line range, message index, or session id.
6. **Recommended Next Step**: one line; either a fix or escalation to canonical report.

Save to:

```text
/Users/max/Documents/docs/eval/<agent-or-system>/<YYYY-MM-DD>-<task-slug>-evalbrief.md
```

Use legacy/hub equivalents only if the local Mac root is unavailable:

```text
/home/z9t-hub/docs/evals/<agent-or-system>/<YYYY-MM-DD>-<task-slug>-evalbrief.md
/Volumes/Z9T-HUB._smb._tcp.local/docs/evals/<agent-or-system>/<YYYY-MM-DD>-<task-slug>-evalbrief.md
```

Verify the file exists after writing. Do not write JSON or full transcript backups in brief mode.

Escalate to report mode before writing the brief if severity is `high` or `critical`, if the incident spans multiple systems, or if same-family review would be load-bearing.

## Report Mode

Use this for `/evalreport` or explicit `report`.

Required procedure:

1. Identify platform and target session. If ambiguous, use one short clarifying question.
2. Read `/Users/max/Documents/docs/eval/AGENT_EVAL_FORMAT.md`.
3. Read `/Users/max/Documents/docs/eval/prompts/evaluate-agent-session.md` when creating an external reviewer prompt.
4. Create reviewer prompt:

```text
/Users/max/Documents/docs/eval/prompts/<YYYY-MM-DD>-<task-slug>-eval-prompt.md
```

5. Route to a fresh off-family reviewer when available:

- Evaluating Codex/GPT/OpenAI: prefer `claude -p "$(cat prompt.md)" --model claude-opus-4-7`.
- Evaluating Claude/Anthropic: prefer `codex exec --skip-git-repo-check -m gpt-5.5 < prompt.md`.
- Evaluating Hermes with OpenAI backend: prefer Opus; otherwise choose a non-implicated family.

If the reviewer is unavailable, stop and report the blocker. Do not silently use a same-family reviewer.

6. Write reports:

```text
/Users/max/Documents/docs/eval/<agent-or-system>/<YYYY-MM-DD>-<task-slug>-eval.md
/Users/max/Documents/docs/eval/<agent-or-system>/<YYYY-MM-DD>-<task-slug>-eval.json
```

7. Validate JSON:

```bash
jq . /Users/max/Documents/docs/eval/<agent-or-system>/<YYYY-MM-DD>-<task-slug>-eval.json
```

8. Back up raw parent/offending and reviewer transcripts:

```text
/Users/max/Documents/docs/eval/<agent-or-system>/artifacts/<YYYY-MM-DD>-<task-slug>/thread-backup/
```

Write `MANIFEST.md` with source path, backup filename, line count, byte size when useful, and SHA-256.

9. Update the report JSON `artifacts` object with prompt path, report paths, backup manifest, parent transcript backup, reviewer transcript backup, and missing-evidence notes.

10. Final response in the original thread: links to Markdown report, JSON report, backup manifest, verdict, severity, and short summary.

Refresh the parent transcript backup immediately before final response when possible. Note that a pre-final-reply backup cannot include the final visible reply.

## External Session File Evaluation (Corpus QA)

When evaluating a parsing adapter or session-file processor against an **external/corpus source** (not a test fixture), apply the same rigor as internal evals. Procedure:

1. **Scan the corpus** — use the tool's own scan command (e.g. `telemetry_extract scan --provider claude_code --root <path> --limit N`) to get aggregate counts before reading individual files.
2. **Quantify coverage** — count `unknown_message_shape` warnings as a fraction of total events; report as `X% unknown` with absolute count.
3. **Sample unknowns** — dump ≥30 raw record keys from the unknown stream. Identify the distinct `type` values.
4. **Cross-reference** — compare raw record shapes against the adapter's type-dispatch tree (the `if/elif raw_type in {...}` chain in `stubs.py` or equivalent). Each unhandled `type` value maps to one missing branch.
5. **Report confidence distribution** — aggregate into `high/medium/low` buckets (high = user/assistant messages; medium = artifacts/attachments; low = unknown shapes).
6. **Distinguish parse errors from shape gaps** — `parse_status=failed` means line-level JSON corruption; `unknown_message_shape` means the line parsed but no branch claimed it. These are separate issues.

### Severity Scale for Findings

- **BLOCKER**: crashes, data loss, or test failures caused by the system under test (not the test harness). Includes module-level path constants that crash when symlinks dangle.
- **WARNING**: functional gaps, wrong types, missing record shapes — tractable bugs the operator needs to fix.
- **NOTE**: cosmetic issues, fixture cleanup, missing coverage that is arguably correct behavior.

### External Corpus Red-Flags

- `unknown_message_shape` rate > 5% → investigate (may be correct behavior for that corpus, or may indicate missing type branches)
- Module-level `DEFAULT_*` path constants → test will crash if symlink target is missing; fix: lazy evaluation inside `run()`, not at module import time
- Hardcoded absolute paths in `session_files_parse.py` → fragile across different machines and mounted volumes

## Evaluator Profile Setup

When creating or reviewing a dedicated Hermes evaluator profile, use `references/evaluator-profile-loadout.md`. It covers recommended toolsets, plugin loadout, off-family model policy, skills to preload, and a ready-to-copy `SOUL.md` for an `agent-eval` profile.

## Evidence Discipline

- Evaluate against the actual user request, not just the final artifact.
- Reconcile recent setup context before assigning blame.
- Separate user-data safety, eval integrity, task quality, speed, and cost.
- Do not quote whole session files. Extract relevant sections with line numbers or message indexes.
- Raw transcripts may contain sensitive material; keep them inside eval artifact directories.
- Preserve exact source paths and hashes for backups.
- If the session selector does not identify a target confidently, ask one short question instead of guessing.

## Pidge Evidence Handoffs

Use Pidge for agent-eval document, evidence, reviewer-prompt, manifest, and report transfers instead of pasting large artifacts into chat. The evaluator profile's Pidge identity is `agent-eval`.

- At the start of runs involving transferred evidence or another local agent's output, check `pidge list --for agent-eval`.
- For new handoffs, use `pidge`, not legacy `agentbus`.
- Attach bounded evidence files and compact JSON payloads; do not dump raw transcripts into the conversation.
- Record Pidge message ids in the final response and report manifest.
- Verify with `pidge inspect <msg> --json` and `pidge check` before claiming success.
- Pitfall: `pidge send` can print both the message id and manifest path; do not parse it with `awk '{print $NF}'`. Capture the first `msg_...` token or inspect by the printed id.

Detailed workflow: `references/pidge-handoff-workflow.md`. 

## Handy Locators

Recent session per platform:

```bash
find ~/.codex/sessions -type f -name '*.jsonl' -print0 2>/dev/null | xargs -0 ls -t | head -1
find ~/.hermes -path '*sessions/session_*.json' -type f -print0 2>/dev/null | xargs -0 ls -t | head -1
find ~/.claude -type f \( -name '*.jsonl' -o -name '*.json' \) -path '*projects*' -print0 2>/dev/null | xargs -0 ls -t | head -1
```

Fuzzy selector:

```bash
rg -n -i '<selector words>' <candidate session roots>
```

Line-bounded excerpt:

```bash
sed -n '<start>,<end>p' <session-file>
```
