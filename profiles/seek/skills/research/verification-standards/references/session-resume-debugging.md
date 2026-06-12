# Session Resume — Debugging When User Says It Doesn't Work

## The core lesson: believe the user

When the user says a command doesn't work, DO NOT:
- Re-test it yourself and report that it works (your sandbox != their environment)
- Explain how the command is supposed to work
- Assume the user is using it wrong
- Ask them to paste the exact command and output (if they've done it 8 times)

DO:
- Say "I believe you, let me figure out why"
- Check for environmental differences (sandbox HOME, PATH, config)
- Look at the actual config and state files, not the running system
- Consider that the issue might be intermittent, environment-specific, or data-dependent

## Why re-testing from the sandbox is misleading

The Hermes sandbox runs in a completely different environment:

- Different `$HOME` — `~/.hermes/profiles/seek/home/` vs `/Users/max/`
- Different `state.db` — the sandbox may use a different DB file
- Different `$PATH` — binaries may not be found
- Different `.env` — credentials may not be accessible
- Different auth state — the sandbox may have different credentials

A command that works from the sandbox may fail from the user's terminal
because of any of these differences.

## The May 2026 session resume saga

The user reported `hermes chat --resume <id>` repeatedly not working.
I tested from the sandbox and it appeared to work — confirmed 8 times
with the user insisting it didn't work.

The actual issues were:
1. Large sessions (1300+ messages) took too long to load — the model
   was processing context but appeared to hang
2. The root state.db vs profile state.db divergence meant sessions
   visible in one were missing from the other
3. The `active_profile` file still pointed to deleted `supe` profile,
   causing `hermes` commands to fail entirely before even reaching
   the sessions system

The correct debugging approach was:
1. Believe the user immediately (saves 8 rounds of back-and-forth)
2. Check environmental differences first
3. Look at the actual DB files, not just the CLI output
4. Check for recent changes that could have broken things

## Pattern for future instances

When ANY user reports a tool/command not working:

1. "I believe you." Say this first.
2. Ask what changed recently (updates, config changes, crashes)
3. Check the relevant log files
4. Look for environmental differences between your context and theirs
5. If the command works from your sandbox but not theirs, the difference
   IS the answer — find it, don't dismiss it
