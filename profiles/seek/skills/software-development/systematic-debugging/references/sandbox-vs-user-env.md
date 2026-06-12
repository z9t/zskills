# Sandbox vs User Environment

## Core lesson (from repeated corrections this session)
**Your sandbox is NOT the user's environment.** Never test in your sandbox
and claim the result applies to the user. The sandbox has:
- Different HOME and HERMES_HOME
- Different state.db, config, PATH
- Different env vars, credentials, and network access
- A tirith security scanner that blocks operations the user can run
- A fake filesystem that writes to a temp dir, not the real paths

## What to do instead
When the user reports a tool doesn't work: ask them to run the exact command
and paste the output. Their terminal is the only source of truth.
