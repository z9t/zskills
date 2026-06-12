# Remote Background Task Spawning via tmux + hermes -z

Session: 29 May 2026 — Spawning abbot research task on z9t-hub.

## Pattern

Use tmux to launch a long-running `hermes -z` task on a remote fleet node:

```bash
# 1. SSH to the node
ssh zi

# 2. Write the prompt to a file (avoids shell escaping hell)
cat > /tmp/noel-research-task.md << 'ENDPROMPT'
CRITICAL RESEARCH TASK — Full research brief here.
Keep it self-contained. No shell-variable interpolation.
ENDPROMPT

# 3. Spawn in tmux
tmux new-session -d -s task-name -c /home/z9t-hub
tmux send-keys -t task-name 'HERMES_HOME=/path/to/profile ~/.local/bin/hermes -z "$(cat /tmp/task-prompt.md)"' Enter

# 4. Verify it's running
ps aux | grep 'hermes -z' | grep -v grep

# 5. Check output later
tmux capture-pane -t task-name -p | tail -30

# 6. Attach to watch live
tmux attach -t task-name
```

## Why tmux + -z instead of delegate_task

- `delegate_task` runs synchronously and is cancelled if the parent session ends
- `hermes -z` in tmux runs until completion regardless of parent session state
- The prompt file avoids shell escaping issues with parentheses, quotes, and special characters

## Auth Pitfall

Always verify the profile has valid API keys for its configured provider BEFORE spawning:

```bash
# Check profile config
head -5 ~/.hermes/profiles/<name>/config.yaml
# Check if .env has matching keys
grep 'API_KEY' ~/.hermes/profiles/<name>/.env | cut -d= -f1
```

Noel-knowall had `MINIMAX_API_KEY` but config said `provider: openai-codex` —
auth mismatch caused API calls to hang. Switched to zsoop profile which had
matching keys.

## Process Monitoring

```bash
# Is it still running?
ps -p <PID> -o pid,%cpu,%mem,rss,etime

# Is it stuck (waiting on lock)?
cat /proc/<PID>/wchan

# Is it making progress (CPU > 0%)?
# If CPU is 0% for extended period and wchan = "futex_do_wait" → stuck on API auth

# Output directory empty after 2+ minutes?
# → Likely API auth failure — kill and restart with working credentials
```

## Prerequisites

- tmux installed on the node (`which tmux`)
- Hermes binary accessible (`~/.local/bin/hermes` or venv path)
- Profile .env with valid API keys matching the config provider
- Output directory exists (create with `mkdir -p` before spawning)
