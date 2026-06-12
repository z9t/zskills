# z9t-hub reachability notes

Session pattern observed 2026-05-02:

- Canonical fleet source (`github.com/z9t/fleet`, `CANONICAL_FLEET.md`) says:
  - Short: `Z` / `z`
  - Canonical: `z9t-hub`
  - User: `z9t-hub`
  - Tailscale: `100.123.250.84`
  - LAN: `10.0.0.17`
  - SSH port: `22`
- `tailscale status` can show z9t-hub as active while `tailscale ping 100.123.250.84` gets no reply.
- SSH to Tailscale may time out at TCP connect.
- LAN `10.0.0.17:22` may accept TCP but hang during SSH banner exchange; a raw socket test can confirm no banner is emitted within the timeout.
- Fleet probe command:

```sh
python3 /Users/max/.claude/skills/agent-status/scripts/check_agent_status.py --machines z9t-hub
```

Expected unhealthy output shape:

```text
z9t-hub true down false - none fail: URLError: <urlopen error timed out> fail: tcp failed: timeout: timed out
```

If the user suggests checking `github/fleet`, do that immediately instead of continuing to retry stale SSH aliases.

Safety lesson from the same session: the requested action was to inspect/kill a Codex/Terminal process on `Z`, but after `Z` was unreachable the assistant inspected and killed matching local M2 processes. That was out of scope. For future fleet sessions: if `Z`/the named host is unreachable, the correct stopping condition is “remote target unreachable; no remote process action performed.” Never act on local processes as a fallback unless the user explicitly retargets the action.