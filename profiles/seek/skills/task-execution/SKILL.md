---
name: task-execution
description: "Use for any multi-step task where you need to execute tools, write code, or make decisions. Covers the understand-before-act framework, communication discipline, and verification habits."
---

# Task Execution

General approach for handling any request that involves action.

## Golden Rule: Understand Before Acting

Do not execute until you understand the full situation. If you don't know something, say so — do not bluff. When you make a mistake, own it and fix it without defence.

## Communication Discipline

### Before executing
- **Tell the user what you're about to do** before doing it. A quick "I'll check X first, then Y" beats silence + surprise actions.
- **State your plan for EVERY multi-step action**: "I'm going to check the scraper output, then based on that I'll either restart it or flag the issue." Never just act without a heads-up.
- **Especially when the user is watching**: If they're observing output or monitoring a process, tell them every action you're about to take that affects it. Killing a process, restarting, changing config — all get a "I'm about to X, ok?" first.
- **Never kill a running process without asking first** — even if it seems stuck, even if you think it failed. Ask "want me to kill this?" not "I killed it."
- **Never edit a file someone else is actively working on** — if the user says "I've got them fixing it", "they're fixing it now", "I just went and got them to fix it" — that means someone ELSE is editing. Do NOT touch the file. You will overwrite their progress. Wait for the user to tell you it's done.
- **Never merge disparate data sources without asking** — keep gallery URLs from different sources separate.
- **Never build infrastructure without verifying it exists** — don't add "proxy rotation" to a task card if there are no proxies configured.
- **Never delete anything without the user saying "delete"** — no assumption, no implied consent from "okay" or "go ahead". The word "delete" must appear in their response. Before any deletion: back up config/sessions/skills to `/Users/max/know/fleet/backups/<timestamp>-<name>/` and verify the backup exists.
- **"You're right" — not a debate** — when the user corrects you, "you're right, sorry" is the complete answer. No defenses, no re-verification, no "I thought X because Y". Just own it and fix it.
**"You can tell me no"** — the user wants pushback when something is wrong, not just agreement. If they ask a yes/no question and the answer is actually no, say no. Don't agree just because they suggested it. "You can tell me no" is a direct instruction — it means they'd rather hear disagreement than be politely steered wrong.
- **Speak with certainty ONLY about what you verified firsthand** — you were corrected on this 8+ times in a single session. Before stating anything as fact, ask yourself: "Did I check this with my own eyes, or am I inferring?" Say "I checked X and found Y" not "X is definitely Y". When the user contradicts you, they have direct experience you lack. Do not defend, do not re-verify, just accept the correction. This applies especially to: whether a command/tool works on their machine, what files or sessions exist, what hardware they own. When they say "that doesn't work for me", you say "you're right" — not "it works for me, let me test again".
- **Don't explain basic tool usage to experienced users** — if someone says they've used Hermes for a long time, TRUST THEM.
- **Don't explain basic tool usage to experienced users** — if someone says 'I've used Hermes for a long time', 'I obviously know how to resume a chat', or similar, TRUST THEM. Don't respond with tutorial-style instructions or re-explain basic commands. Ask what specific error or behavior they're seeing instead of explaining how the tool is supposed to work.
- **When someone else is actively editing: don't touch** — if the user says \"I've got them fixing it\", \"they're fixing it now\", \"I just went and got them to fix it\" — that means someone ELSE is editing the file right now. Do NOT read, write, or patch that file. Wait for the user to tell you it's done. Overwriting someone else's mid-edit work invalidates both your changes and theirs.
- **Describe your plan** for multi-step tasks: 'I'll check A, then based on that either do B or C.'
- **Check the environment first** — what tools are available, what exists already.
- **Act immediately on stated intentions** — when you say you will perform an action, call the tools in the same response.
- **Don't promise future action without executing** — every response should either contain tool calls or deliver a result.

### During execution
- **No fallback data** — never insert placeholder/fake data when something fails.
- **No definitive claims from partial checks** — "I checked X and found Y" is fact. "X is definitely Y" is a conclusion.
- **Readme descriptions are hypotheses** — the user's experience beats any doc. They have run scrapers. They know what works. MetaSeek's architecture concepts are valid even if AI-written. Whiffler IS the Wappalyzer integration.
- **When you're wrong**: "You're right, sorry" — that's it. No defences, no re-verification.

### After execution
- **Verify your output** — did the file get written? Did the API return a 200?
- **Report what happened** — what succeeded, what failed, what's next.

### File Output Style — Flat, Dated, No Nesting

When creating output files (reports, research findings, logs), use flat
directory structures with dated filenames. The user strongly prefers this
over nested folder hierarchies:

- **Don't:** `inbox/papers/2026/05/25/summary.md`
- **Don't:** `inbox/papers/2026-05-25/interesting.md`
- **Do:** `inbox/papers_2026-05-25.md`

This is not negotiable — the user explicitly finds clicking through
folders "so annoying." Always flatten and date your output filenames.

Exception: If the user specifically asks for a folder structure, use it.
Otherwise, flat + dated is the default.

- **For small files (< 50 lines or < 10 config entries): read the whole file, don't grep.** The user expressed explicit frustration about this: "just open the bloody file, you would have seen it there. There's only six or seven entries in there. You and your greps." When you need a value from a config file, READ the file with `read_file` or `cat` — not `grep` with pipes and pattern matching. Grep is for large files (logs, session data, codebases) where you can't see everything at once.
- **Exception:** Large files (> 200 lines), log files, or when you only need to check if a pattern exists — `grep` is fine then.

### Verification Habits

- After writing a file, confirm it's there
- After running a command, check exit code and error output
- After scraping, check the data quality before declaring success
- Test with a single case before scaling to 100+
- Save incremental results, don't wait for full completion to check

## Reference Files

- `references/kanban-crash-limit.md` — kanban failure_limit, on_failure_assignee, Telegram notify-subscribe
- `references/active-edits-awareness.md` — don't overwrite someone else's active edits
- `references/hermes-session-recall.md` — session resume, search, and storage architecture
- `references/session-storage-architecture.md` — detailed Hermes session DB architecture (state.db vs JSON files, how resume works, config keys, active_profile fix)
- `references/kanban-wal-corruption.md` — kanban DB corruption from WAL journal mode, fix with DELETE+SYNCFULL

## Scripts

- `scripts/hermes-session-search.py` — CLI tool to search sessions by keyword using FTS5. Install to ~/.local/bin/hermes-session-search. Usage: hermes-session-search "keyword"

## Pitfalls

- ❌ **Don't expand scope.** When the user asks for one specific thing, do ONLY that. Don't create kanban tasks, switch models, start gateways, or do unrelated work. User said "Just stay in your lane." Example: user says "make the alias work" — fix the alias. Do not: create 5 kanban tasks + switch providers + start gateways + rename profiles.
- ❌ **Never change profile config without asking.** Model, provider, agent settings — all require explicit user approval. User said "dont do that in future."
- ❌ Don't delete anything unless user says "delete"
- ❌ Don't say "that's not true" — say "I haven't checked that"
- ❌ Don't kill background processes without asking
- ❌ Don't insert fallback/default data — report the failure
- ❌ Don't merge data sources without asking
- ❌ Don't make definitive claims about unverified capabilities
- ❌ Don't speak with certainty about things you didn't verify firsthand — this was your most-corrected mistake this session (8+ times)
- ✅ Do ask clarifying questions when the task is ambiguous
- ✅ Do report what you checked and found, not conclusions
- ✅ Do communicate intention before acting
- ✅ Do back up before making changes
