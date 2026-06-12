# Harness/control-plane follow-up review notes

Use these notes when reviewing repos as possible agent harnesses, control planes, or workflow engines after an earlier comparison report.

## Key distinction to preserve

Do not collapse these into one judgment:

1. **Chat backend compatibility** — can the tool send messages to an OpenAI-compatible `/v1/chat/completions` endpoint?
2. **Agent harness compatibility** — can it create/cancel/resume/list runs, capture tool calls, manage workdirs, and expose task state to another system?
3. **Operator UI compatibility** — can a human use the UI/terminal to run an agent, even if state is unstructured?

A tool that supports (1) and (3) may still fail at (2).

## Visibility checklist

When answering “will state be visible to our system?”, explicitly split:

- Visible via documented API endpoints.
- Visible via local files/databases/logs.
- Visible only as terminal/PTY/tmux text.
- Visible only heuristically by scanning diffs/artifacts.
- Not visible without modifying the tool or adding an adapter.

Look for concrete implementation points:

- session stores (`sessions`, `messages`, `history`, `.runtime`, SQLite/DuckDB)
- run stores (`runs`, `jobs`, JSON/JSONL event files)
- stream handlers (SSE, WebSocket, Responses API, chat-completions streaming)
- tool-call schemas (`tool_calls`, `function_call`, `tool.started`, `tool.completed`)
- terminal panes/PTY/tmux code
- file browser/workspace boundary code
- auth/rate-limit/content-type guards on mutating APIs

## Adaptation difficulty scale

- **Easy:** configure a base URL/token/model; no structural changes.
- **Moderate:** add an adapter implementing a small backend interface (`send`, `stream`, `history`, `cancel`, `artifacts`, `status`).
- **Hard:** build reliable PTY supervision, normalize state across heterogeneous agents, implement cancellation/resume, artifact/evidence collection, permission gates, and multi-host/cost policies.

## Candidate competitor buckets

For broad alternatives lists, group by class:

- Web workspaces/runtimes: OpenHands, Dify.
- CLI coding agents: Aider, Goose, SWE-agent.
- IDE agents: Cline, Roo Code.
- Agent frameworks: LangGraph, AutoGen, CrewAI, Agno, PydanticAI, Qwen-Agent, VoltAgent.
- Workflow automation: n8n.
- Protocols/interfaces: ACP, MCP, OpenAI Responses/chat-completions streams, tmux/PTY supervision.

Always fetch fresh GitHub metadata for candidates rather than relying on memory when the answer depends on current adoption/activity.
