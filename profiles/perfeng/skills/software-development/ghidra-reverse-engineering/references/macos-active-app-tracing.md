# macOS Active App Trace Notes

Use this reference when following static reverse-engineering with a light runtime privacy trace of a macOS app.

## Goal

Capture observable runtime behavior without making unsupported claims:

- Process identity and resource use.
- Active TCP/UDP sockets owned by the target process.
- Open files/resources such as app container, bundled frameworks, model files, temporary audio, caches.
- Unified log lines for the target process during the trace window.

## Minimal trace loop

```bash
PID=1111
DURATION=60
OUTDIR="$HOME/ghidra_projects/app_analysis/active_trace_$(date +%Y%m%d_%H%M%S)"
mkdir -p "$OUTDIR"

ps -p "$PID" -o pid,ppid,user,stat,lstart,etime,%cpu,%mem,rss,vsz,command > "$OUTDIR/metadata.txt"

end=$((SECONDS + DURATION))
while [ "$SECONDS" -lt "$end" ]; do
  ts="$(date -Ins)"

  {
    echo "===== $ts ====="
    ps -p "$PID" -o pid,stat,%cpu,%mem,rss,vsz,etime,command || true
  } >> "$OUTDIR/ps_poll.txt"

  {
    echo "===== $ts ====="
    # IMPORTANT: -a means AND the PID filter with network filters.
    # Without -a, lsof ORs filters and may list sockets from unrelated processes.
    lsof -nP -a -p "$PID" -iTCP -iUDP 2>/dev/null || true
  } >> "$OUTDIR/network_lsof_poll.txt"

  {
    echo "===== $ts ====="
    lsof -nP -p "$PID" 2>/dev/null |
      egrep -i 'REG|DIR|IPv|unix|txt|Frameworks|Containers|Group Containers|model|whisper|ggml|safetensors|\.wav|\.m4a|\.caf|\.json|\.sqlite|\.plist' || true
  } >> "$OUTDIR/files_lsof_poll.txt"

  sleep 2
done

APP_PROCESS_NAME='Voice Type'
log show --style compact --predicate "process == '$APP_PROCESS_NAME'" --last "${DURATION}s" \
  > "$OUTDIR/unified_log.txt" 2>&1 || true
```

## lsof pitfall: always use `-a`

On macOS, `lsof -p PID -iTCP -iUDP` can behave like an OR between the process and network filters, producing a list of network sockets for many processes. That can falsely attribute unrelated sockets to the target app.

Use:

```bash
lsof -nP -a -p "$PID" -iTCP -iUDP
```

Then parse only rows for the target process. If the corrected output has no target rows, report "no active sockets observed during this trace window," not "the app never uses the network."

## Interpretation rules

- Active sockets are point-in-time evidence. A quiet trace window, especially idle, does not prove the app never calls out.
- If the user cares about a specific behavior, have them trigger it during the trace: start dictation, stop/paste, enable LLM rewrite, download a model, etc.
- Unified logs may show only system scene/status-item noise. Do not over-interpret absence of app logs.
- Open files prove resources loaded or directories used, not necessarily high-level behavior.
- Report CPU/RSS/process state; an idle app with 0% CPU and no sockets is useful evidence against idle background network activity for that window.

## Useful report wording

- "No active TCP/UDP sockets owned by the target process were observed during the corrected trace window."
- "This does not prove the app never makes network calls; rerun while triggering the behavior of interest."
- "The app had these resources open: container directory, bundled framework, model/cache files..."
- "Initial uncorrected lsof network output was discarded because it did not AND the process and network filters."
