# TMUX Remote Research Spawning

Technique used to spawn background research tasks on z9t-hub for the
abbot identity-layer source material collection.

## Pattern

```bash
# 1. Write the prompt to a file (avoids shell escaping hell)
ssh zi "cat > /tmp/research-task.md << 'ENDPROMPT'
<research prompt>
ENDPROMPT"

# 2. Spawn tmux session and send the command
ssh zi "
  tmux new-session -d -s research -c /home/z9t-hub
  tmux send-keys -t research \
    'HERMES_HOME=/home/z9t-hub/.hermes/profiles/<profile> ~/.local/bin/hermes -z \"\$(cat /tmp/research-task.md)\"'
    Enter
"
```

## Pitfalls

1. **Shell escaping in tmux send-keys.** Parentheses, quotes, and
   special characters will break. ALWAYS write the prompt to a temp
   file first with a heredoc (`cat > file << 'ENDPROMPT'`), then
   reference it with `$(cat /tmp/file)`. Single quotes around ENDPROMPT
   prevent variable expansion.

2. **Profile auth mismatch.** The profile needs valid API keys for its
   configured provider. Noel (noel-knowall) had only MINIMAX_API_KEY
   but config said openai-codex → stuck on futex_do_wait. Switched to
   zsoop profile which had working creds.

3. **-z mode output in tmux.** Non-interactive mode (-z) writes to
   stdout, but tmux capture-pane may not show it until the process
   finishes. Use `ps aux | grep hermes` to verify it's running (CPU > 0).

4. **Kill stuck sessions.** `kill <PID>; tmux kill-session -t <name>`.

## Monitoring

```bash
ssh zi "ps aux | grep 'hermes -z' | grep -v grep"
ssh zi "ls -la ~/know/fleet/research/<dir>/"
ssh zi -t tmux attach -t <session-name>
ssh zi "tmux capture-pane -t <session-name> -p | tail -40"
```
