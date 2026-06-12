#!/usr/bin/env bash
# roundtable — multi-agent design sessions with live output pane
# See SKILL.md for full documentation.
# Install: brew install helvesec/rmux/rmux w3m
# Path: ~/bin/roundtable

set -euo pipefail

# ── detach flag ────────────────────────────────────────
DETACH=false
if [ "${1:-}" = "--detach" ]; then DETACH=true; shift; fi

# ── parse args ────────────────────────────────────────
TYPE="web"; NAME=""
case "${1:-}" in
    kill|new|list) CMD="$1"; shift; NAME="${1:-design}";;
    web|backend|menubar|ios|generic) TYPE="$1"; shift; CMD="${1:-}"; NAME="${2:-design}";;
    *) CMD="$1"; NAME="${1:-design}"; TYPE="web";;
esac
case "$CMD" in web|backend|menubar|ios|generic) TYPE="$CMD"; NAME="${2:-design}"; CMD="";; esac
[ -z "$CMD" ] && CMD="$NAME" && NAME="$CMD"

SESSION="rt-${NAME}"; WINDOW="agents"
DESIGN_DIR="$HOME/code/design-output/${NAME}"; DESIGN_PORT="8090"
HOSTNAME="${NAME}.z"; DESIGN_URL="http://${HOSTNAME}:${DESIGN_PORT}"
HOSTS_FILE="/etc/hosts"
BLOCK_START="# BEGIN DNSDISH MANAGED BLOCK"; BLOCK_END="# END DNSDISH MANAGED BLOCK"
LOG_DIR="$HOME/code/design-output/${NAME}/logs"

die() { echo "roundtable: $*" >&2; exit 1; }

# ── output_cmd ────────────────────────────────────────
output_cmd() {
    case "$TYPE" in
        web) echo "echo '  ${DESIGN_URL}  (R=reload Q=quit)'; echo ''; w3m -o auto_image=TRUE '${DESIGN_URL}'";;
        backend) echo "mkdir -p '${LOG_DIR}'; echo '=== Backend ${NAME} ==='; touch '${LOG_DIR}/build.log' '${LOG_DIR}/test.log'; tail -f '${LOG_DIR}/build.log' 2>/dev/null";;
        menubar) echo "echo '=== Menu Bar ${NAME} ==='; while true; do [ -f '${DESIGN_DIR}/latest.png' ] && echo '--- Screenshot ---' && ls -la '${DESIGN_DIR}/latest.png'; [ -f '${LOG_DIR}/build.log' ] && tail -5 '${LOG_DIR}/build.log'; sleep 2; done";;
        ios) echo "mkdir -p '${LOG_DIR}'; echo '=== iOS ${NAME} ==='; while true; do [ -f '${DESIGN_DIR}/latest.png' ] && echo '--- Screenshot ---'; [ -f '${LOG_DIR}/build.log' ] && tail -8 '${LOG_DIR}/build.log'; sleep 2; done";;
        generic) echo "mkdir -p '${DESIGN_DIR}'; echo '=== ${NAME} ==='; echo 'Watching ${DESIGN_DIR}/'; while true; do find '${DESIGN_DIR}' -type f -newer '${DESIGN_DIR}' -exec echo '--- {} updated ---' \\; 2>/dev/null; sleep 2; done";;
    esac
}

agent_context() {
    case "$TYPE" in
        web) echo "Roundtable: ${NAME} (web). Design output: ${DESIGN_URL}. Write to ~/code/design-output/${NAME}/index.html. Desktop+phone previews in bottom-right panes (R to reload).";;
        backend) echo "Roundtable: ${NAME} (backend). Output: ~/code/design-output/${NAME}/. Write build results to ${LOG_DIR}/build.log, test output to ${LOG_DIR}/test.log. Bottom-right pane tails the log.";;
        menubar) echo "Roundtable: ${NAME} (menu bar). Output: ~/code/design-output/${NAME}/. Drop screenshots as latest.png, build logs to ${LOG_DIR}/build.log.";;
        ios) echo "Roundtable: ${NAME} (iOS). Output: ~/code/design-output/${NAME}/. Drop simulator screenshots as latest.png, build logs to ${LOG_DIR}/build.log.";;
        generic) echo "Roundtable: ${NAME}. Output: ~/code/design-output/${NAME}/. Write any files — bottom-right pane watches the directory.";;
    esac
}

# ── commands ──────────────────────────────────────────
if [ "$CMD" = "list" ]; then rmux list-sessions -F '#{session_name}' 2>/dev/null | grep "^rt-" | sed 's/^rt-//' || echo "(none)"; exit 0; fi
if [ "$CMD" = "kill" ]; then
    SESSION="rt-${NAME}"
    rmux kill-session -t "$SESSION" 2>/dev/null && echo "killed $SESSION" || echo "no session: $SESSION"
    pkill -f "python3.*http.server.*${DESIGN_PORT}" 2>/dev/null || true
    sudo sed -i '' "/^127\.0\.0\.1[[:space:]]\+${NAME}\.z/d" "$HOSTS_FILE" 2>/dev/null || true
    exit 0
fi
if [ "$CMD" = "new" ]; then
    SESSION="rt-${NAME}"
    rmux kill-session -t "$SESSION" 2>/dev/null || true
    pkill -f "python3.*http.server.*${DESIGN_PORT}" 2>/dev/null || true
    sudo sed -i '' "/^127\.0\.0\.1[[:space:]]\+${NAME}\.z/d" "$HOSTS_FILE" 2>/dev/null || true
    sleep 0.5
else
    NAME="$CMD"; SESSION="rt-${NAME}"; HOSTNAME="${NAME}.z"
    DESIGN_DIR="$HOME/code/design-output/${NAME}"; DESIGN_URL="http://${HOSTNAME}:${DESIGN_PORT}"
    LOG_DIR="$HOME/code/design-output/${NAME}/logs"
fi

# ── attach if exists ──────────────────────────────────
if rmux has-session -t "$SESSION" 2>/dev/null; then
    if $DETACH; then echo "  → Session already running. Attach with: roundtable $NAME"; exit 0; fi
    exec rmux attach-session -t "$SESSION"
fi

# ── hosts entry ───────────────────────────────────────
if ! grep -q "^127\.0\.0\.1[[:space:]]\+${HOSTNAME}" "$HOSTS_FILE" 2>/dev/null; then
    if sudo -n true 2>/dev/null; then
        if grep -q "$BLOCK_START" "$HOSTS_FILE" 2>/dev/null; then
            UUID=$(uuidgen 2>/dev/null || echo "$(date +%s)-${NAME}")
            sudo sed -i '' "/^${BLOCK_END}/i\\
127.0.0.1\t${HOSTNAME}\t# dnsdish:${UUID} Roundtable ${NAME} (${TYPE})\\
" "$HOSTS_FILE" 2>/dev/null
        else
            echo "127.0.0.1 ${HOSTNAME}  # roundtable ${NAME} (${TYPE})" | sudo tee -a "$HOSTS_FILE" >/dev/null 2>&1
        fi
        sudo dscacheutil -flushcache 2>/dev/null || true
        sudo killall -HUP mDNSResponder 2>/dev/null || true
        echo "  → Registered ${HOSTNAME} → 127.0.0.1"
    else
        echo "  → Hosts entry skipped (no sudo). Add manually: 127.0.0.1 ${HOSTNAME}"
    fi
fi

# ── setup ─────────────────────────────────────────────
mkdir -p "$DESIGN_DIR" "$LOG_DIR"
if [ "$TYPE" = "web" ]; then
    if [ ! -f "$DESIGN_DIR/index.html" ]; then
        cat > "$DESIGN_DIR/index.html" << HTMLEOF
<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>${NAME} — ${TYPE}</title>
<style>body{font-family:system-ui;display:flex;align-items:center;justify-content:center;
min-height:100vh;margin:0;background:#1a1a2e;color:#e0e0e0;text-align:center}
h1{font-size:2.5rem}p{opacity:.7}code{background:#16213e;padding:.2em .5em;border-radius:4px}
</style></head><body><div><h1>${NAME}</h1><p>${TYPE} roundtable</p>
<p><small>Output: <code>~/code/design-output/${NAME}/</code></small></p>
<p><small>URL: <code>${DESIGN_URL}</code></small></p></div></body></html>
HTMLEOF
    fi
    if ! curl -s -o /dev/null "http://127.0.0.1:${DESIGN_PORT}" 2>/dev/null; then
        cd "$DESIGN_DIR" && python3 -m http.server "$DESIGN_PORT" --bind 127.0.0.1 &
        sleep 1
    fi
fi

echo "  → Roundtable: ${NAME} (${TYPE})"
echo "  → URL: ${DESIGN_URL}"

# ── create panes ──────────────────────────────────────
rmux new-session -d -s "$SESSION" -n "$WINDOW" "hermes -p designer"
rmux split-window -h -t "${SESSION}:${WINDOW}.0" "hermes -p swiftui"

if [ "$TYPE" = "web" ]; then
    # 5-pane: designer | swiftui / animator / desktop+phone
    rmux split-window -v -l 16 -t "${SESSION}:${WINDOW}.1" "hermes -p animator"
    rmux split-window -v -l 8 -t "${SESSION}:${WINDOW}.2" \
        "bash -c 'echo \"Desktop ── (R=reload Q=quit)\"; while true; do w3m -o auto_image=TRUE \"${DESIGN_URL}\" 2>/dev/null; sleep 1; done'"
    sleep 2
    rmux split-window -h -l 20 -t "${SESSION}:${WINDOW}.3" \
        "bash -c 'echo \"Phone ── (R=reload Q=quit)\"; while true; do w3m -o auto_image=TRUE \"${DESIGN_URL}\" 2>/dev/null; sleep 1; done'"
    echo "  → Browser: desktop (left) + phone (right)"
else
    # 4-pane: designer | swiftui / animator / output
    rmux split-window -v -t "${SESSION}:${WINDOW}.1" "hermes -p animator"
    OUTPUT_CMD=$(output_cmd)
    rmux split-window -v -l 12 -t "${SESSION}:${WINDOW}.2" "$OUTPUT_CMD"
fi

sleep 2
rmux send-keys -t "${SESSION}:${WINDOW}.0" "$(agent_context designer)" Enter
rmux send-keys -t "${SESSION}:${WINDOW}.1" "$(agent_context swiftui)" Enter
rmux send-keys -t "${SESSION}:${WINDOW}.2" "$(agent_context animator)" Enter

if $DETACH; then
    echo "  → Session created (detached). Attach with: roundtable $NAME"
    exit 0
fi
exec rmux attach-session -t "$SESSION"
