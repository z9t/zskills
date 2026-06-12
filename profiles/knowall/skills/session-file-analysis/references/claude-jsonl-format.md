# Claude Session JSONL Format

Observed in redkey data (Claude Code ~v2.1.144, May 2026).

## Top-level record shapes

### `type: "file-history-snapshot"`
```json
{"type":"file-history-snapshot","messageId":"uuid","snapshot":{...},"isSnapshotUpdate":false}
```
Session bookkeeping — not a message. Skip for analysis.

### `type: "attachment"` (hook_success)
```json
{"parentUuid":"...","isSidechain":false,"attachment":{"type":"hook_success","hookName":"SessionStart:clear","toolUseID":"...","hookEvent":"SessionStart","content":"...","stdout":"...","stderr":"...","exitCode":0},"type":"attachment","uuid":"...","timestamp":"...","userType":"external","entrypoint":"cli","cwd":"/Users/...","sessionId":"uuid","version":"2.1.144","gitBranch":"main"}
```
Hook output injected as context — not user/assistant messages. Filter these out or flag them.

### `type: "user"` / `type: "assistant"` / `type: "system"`
```json
{"parentUuid":"...","isSidechain":false,"message":{"role":"user","content":[{"type":"text","text":"..."}],"usage":{"input_tokens":123,"output_tokens":456,"model":"claude-sonnet-4-20250514"}},"type":"user","uuid":"...","timestamp":"...","sessionId":"uuid","cwd":"/Users/...","version":"2.1.144"}
```
Actual conversation messages. `message.usage.model` has the model name — but this field is NOT always present.
The adapter extracts from `record["usage"]["model"]` and `record["message"]["usage"]["model"]`, but both are
often null in practice.

### tool_use / tool_result (inside message.content blocks)
The adapter splits these into separate events via `_normalize_claude_content_blocks()`. They appear as
`content[].type: "tool_use"` or `content[].type: "tool_result"` inside an assistant message's content array.

## Session stubs (.claude/sessions/<pid>.json)
```json
{"pid":48078,"sessionId":"d1ef2a7a-354d-4324-9482-6353ba256709","cwd":"/Users/redkey/Documents/NEXUS/RED-KEY/red-key_pm","startedAt":1779264852188,"procStart":"Wed May 20 08:14:11 2026","version":"2.1.145","peerProtocol":1,"kind":"interactive","entrypoint":"cli","status":"busy","updatedAt":1779267966373}
```
These are metadata only — no conversation. `pid` is OS process ID, `sessionId` is the UUID.
Match to project sessions by `cwd` to enrich with `version`/`kind`/`status`.

## Key observations

- **Model info is unreliable**: Present in some `message.usage.model` fields but absent in many sessions.
  Do not rely on it for per-session attribution.
- **Tool results are nested**: Tool output lives inside assistant message content arrays, not as
  separate top-level records. The adapter handles this correctly.
- **Fork boilerplate**: Subagent sessions often start with `<fork-boilerplate> You are a worker fork...`
  system messages. These inflate user message counts — consider filtering them.
- **Token counts**: Available via `message.usage.input_tokens` / `message.usage.output_tokens`.
  Not on every message, and no cumulative session totals in the data — must sum manually.
