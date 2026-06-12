# Zed-side Kanban remote dispatch

Use this when the user wants work sent to `zsoop` / Zed-side Kanban, especially for tasks that must execute on Zed because Zed has required local resources such as Docker.

## Key lesson

A local Kanban card assigned to `zsoop` may be non-spawnable from the Max-side board. If the task must actually run on Zed, create the card on Zed's own Kanban board by SSHing to `Z` and invoking Zed's Hermes binary there.

## Safe workflow

1. Verify the Zed target before dispatch:

```sh
ssh -o BatchMode=yes -o ConnectTimeout=8 Z 'hostname && whoami && pwd'
```

Expected target shape:

```text
z9t-hub
z9t-hub
/home/z9t-hub
```

2. If the card depends on local KNOW artifacts, sync copies to Zed before creating the remote card. Do not delete or move the local originals.

Example:

```sh
ssh Z 'mkdir -p /home/z9t-hub/know/AI_Research/Benchmarks/Terminal-Bench'
rsync -av /Users/max/know/.../artifact.md Z:/home/z9t-hub/know/AI_Research/Benchmarks/Terminal-Bench/
```

3. Create the Kanban card on Zed, not locally:

```sh
ssh Z "~/.local/bin/hermes kanban create 'Title here' \
  --assignee zsoop \
  --workspace scratch \
  --priority 95 \
  --body \"$(cat /tmp/body.txt)\" \
  --json"
```

4. Dispatch on Zed:

```sh
ssh Z '~/.local/bin/hermes kanban dispatch'
```

5. Verify on Zed:

```sh
ssh Z '~/.local/bin/hermes kanban show <task-id> | sed -n "1,200p"'
```

Report the remote task ID, status, workspace path, and run ID. Distinguish it from any local placeholder/superseded card.

## Pitfall

If you create the card on the local Max-side board and assign it to `zsoop`, local dispatch may report:

```text
Skipped (non-spawnable assignee — terminal lane, OK): <task-id>
```

That means the local board recorded the intent but did not execute it. For real Zed execution, create and dispatch the card with `~/.local/bin/hermes` on `Z` itself.

## Example use case from Terminal-Bench work

When local Mac lacked Docker but Zed had Docker, the correct pattern was:

- SSH-probe Zed and verify Docker.
- Sync the Terminal-Bench framework and inventory into `/home/z9t-hub/know/...`.
- Create `Run Hermes Terminal-Bench Docker readiness/smoke test on Zed` on Zed's board.
- Dispatch on Zed and verify the card spawned under `/home/z9t-hub/.hermes/kanban/workspaces/<task-id>`.
