# Profile spawn-path troubleshooting for Kanban workers

Use this when Kanban workers crash or block with model/provider/auth/skill errors, while an interactive profile appears to work. Do not collapse the situation into a single provider-exhaustion claim until the invocation paths have been compared.

## Core distinction

Kanban dispatch, `hermes -p <profile> chat -q ...`, an already-open interactive `hermes -p <profile>` process, and a direct provider HTTP call may not be exercising identical state:

- Existing interactive processes can retain old environment variables or credential/auth state.
- Fresh non-interactive calls use the profile config and credential resolution available at process start.
- Kanban worker spawns may add flags such as `--skills <skill>` that are not present in a simple health check.
- Hermes may cache provider/account status such as rate-limit markers after a failed fresh call.

## Safe investigation sequence

1. Compare a simple fresh non-interactive profile call:
   - `hermes -p <profile> chat -q 'health check: respond OK'`
2. If the failure is provider/auth-related, make a safe direct provider probe using the profile's loaded credential without printing the secret. Record only endpoint, HTTP status, provider error code/message, and whether the key source was the intended profile.
3. Inspect already-running profile processes for command line and environment context, especially `HERMES_HOME`, `HERMES_PROFILE`, and whether the process predates recent config/auth changes. Treat mismatches as clues, not proof.
4. Test the actual Kanban worker spawn shape, including dispatcher-added skill flags. A profile can pass a plain chat health check and still fail under Kanban because a required skill name is not resolvable in that profile.
5. Check whether the profile can resolve each required skill directly:
   - `hermes -p <profile> skills inspect <skill-name>`
6. If a skill exists only under `.archive/` or another profile's skill tree, treat the blocker as profile skill availability, not model/provider failure.
7. Comment the affected cards with the narrow verified finding and keep or move them to `blocked` until the root cause is fixed. Avoid reassigning blindly if reassignment would hide a profile/runtime problem.

## Reporting standard

Say what each path proved separately:

- Fresh non-interactive profile call: pass/fail and exact non-secret error.
- Direct provider probe: pass/fail and exact non-secret provider status/code.
- Already-open interactive process: whether there is evidence it worked and whether its environment differs.
- Kanban spawn shape: whether added flags, missing skills, or dependency setup caused the actual worker failure.

Good conclusion shape:

> Fresh external calls for `<profile>` receive provider error `<code>`, but an already-open process previously responded and has a different environment. The current blocker is therefore unresolved invocation/credential-path divergence, not proven account exhaustion.

or:

> `<profile>` works for plain chat, but Kanban spawn fails because `--skills <skill>` is not resolvable in that profile. This is a profile skill-availability blocker, not a provider outage.

## Pitfalls

- Do not tell the user a provider is exhausted solely because Kanban reported a 429. First compare fresh direct provider calls with interactive/profile-spawn paths.
- Do not treat a successful plain profile health check as proof that Kanban dispatch will work; reproduce the dispatcher flags.
- Do not echo API keys, recovery phrases, or other secrets while debugging credential paths.
- Do not save environment-specific failures as durable negative rules. Capture the reproducible diagnostic sequence and the fix class instead.