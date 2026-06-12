---
name: notebooklm
description: Query the user's Google NotebookLM notebooks via the NotebookLM MCP server (preferred) or the `nlm` CLI fallback. Use when the user asks to look something up in a notebook, rate something against a notebook's sources, or pull cited answers from a named reference notebook ("hermes notebook", "eval notebook", "AI papers notebook", etc).
---

# NotebookLM

Drive the user's Google NotebookLM library from any MCP-capable agent. Same backend, two surfaces — MCP server (preferred when wired) and `nlm` CLI (universal fallback).

## What's available

| Surface | Endpoint / locator | Notes |
|---|---|---|
| MCP server (canonical) | `http://100.123.250.84:18028/mcp` (HTTP transport) on tailnet host `z9t-hub`, server name `notebooklm` v3.3.1 | Preferred. Each client registers under its own conventions. |
| MCP server (public name) | `nblm.a-eyes.dev` | Reserved alias; exact URL path unconfirmed — verify before use. |
| CLI | `nlm` binary (notebooklm-mcp-cli, ≥ v0.6.10) | Universal fallback. `pipx install notebooklm-mcp-cli` or `pip install --user notebooklm-mcp-cli`. |

### Locating the CLI

```bash
# in order of likelihood:
command -v nlm
ls ~/.local/bin/nlm 2>/dev/null
ls ~/.hermes/*/venv/bin/nlm 2>/dev/null
find ~ -maxdepth 5 -name nlm -type f 2>/dev/null | head
```

### Registering the MCP server

The bundled `nlm setup add <client>` handles the wiring for every supported runtime. Pick the right tag:

```bash
nlm setup list                 # show supported clients + current MCP status
nlm setup add claude-code      # Anthropic Claude Code
nlm setup add codex            # OpenAI Codex CLI
nlm setup add gemini           # Google Gemini CLI
nlm setup add cursor           # Cursor
nlm setup add github-copilot   # GitHub Copilot (VS Code workspace)
nlm setup add windsurf         # Codeium Windsurf
nlm setup add cline            # Cline CLI
nlm setup add antigravity      # Google Antigravity IDE
nlm setup add opencode         # OpenCode
nlm setup add json             # raw JSON config for any other MCP client
nlm setup add all              # interactive: detect installed clients + configure each
```

If the runtime isn't on that list, register the HTTP MCP transport manually using its native config — server URL is the canonical endpoint in the table above.

After registering, restart the agent session so the tool surface picks up.

### Probe the MCP endpoint

```bash
curl -sS -m 10 -X POST http://100.123.250.84:18028/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"probe","version":"0"}}}'
```

200 + `event: message` SSE frame → healthy. Connection timeout → host unreachable (offline, off tailnet, firewall) → use the CLI fallback below.

## MCP tool surface (server-native names)

Different runtimes namespace MCP tools differently (e.g. `mcp__notebooklm-mcp__notebook_query` in Claude Code, `notebooklm-mcp/notebook_query` in others). The **server-native names** are stable — use these when reasoning about what to call; map them to your runtime's convention.

| Tool | Purpose |
|---|---|
| `server_info` | Version + auth status |
| `notebook_list` | List all notebooks (id, title, source_count, modified_at) |
| `notebook_get` / `notebook_describe` | Metadata / AI summary |
| `notebook_create` / `notebook_rename` / `notebook_delete` | Manage notebooks |
| `notebook_query` | Synchronous Q&A against a notebook |
| `notebook_query_start` / `notebook_query_status` | Async pair for long queries |
| `cross_notebook_query` | Query across multiple notebooks |
| `source_add` (`source_type=url\|text\|drive\|file`) | Add any source type |
| `source_list_drive` / `source_sync_drive` / `source_get_content` / `source_describe` / `source_rename` / `source_delete` | Source management |
| `note_create` / `note_list` / `note_update` / `note_delete` | Notes |
| `studio_create` (`artifact_type=audio\|video\|infographic\|slides\|...`) / `studio_status` / `studio_revise` / `studio_delete` | Studio artifacts |
| `download_artifact` (`artifact_type=audio\|video\|...`) / `export_artifact` | Pull artifacts |
| `research_start` / `research_status` / `research_import` | Deep research |
| `notebook_share_invite` / `notebook_share_public` / `notebook_share_batch` / `notebook_share_status` | Sharing |
| `tag` / `label` / `chat_configure` / `batch` / `pipeline` | Misc |
| `refresh_auth` / `save_auth_tokens` | Auth recovery (CLI is the recommended path) |

Tools with a `confirm` param require explicit user approval before setting `confirm=True`. After `studio_create` for audio/video/infographic/slides, poll `studio_status` until completion.

## CLI fallback (universal)

```bash
nlm login --check                              # verify auth
nlm list notebooks                             # discover IDs (returns JSON)
nlm query notebook <id-or-alias> "<question>" [--json] [-c <conv-id>] [-s <source-ids>] [-t <timeout-s>]
nlm alias set <name> <id>                      # remember a notebook by short name
nlm alias list
nlm cross "<question>"                         # cross-notebook
nlm research "<query>"                         # discover sources
nlm describe notebook <id>                     # AI summary
nlm doctor                                     # diagnose
```

Defaults: query timeout 120 s — bump with `-t 240` for synthesis/grading questions. `--json` returns `answer`, `conversation_id`, `sources_used`, `citations`, `references[].cited_text` — surface the cited text when the user wants provenance.

**Gotcha:** the syntax is `nlm query notebook <id> "<q>"`, NOT `nlm query <id> "<q>"`. The latter errors with `No such command '<uuid>'`.

For large JSON answers, tee to a file and read the file rather than dumping inline:

```bash
nlm query notebook <id> "<question>" --json -t 240 > /tmp/nlm-answer.json
```

## Notebook discovery (default: include everything)

Always run `notebook_list` (MCP) or `nlm list notebooks` (CLI) to get the current set — the user adds notebooks over time. **Default behaviour: every notebook is in scope unless its ID appears in the exclude list below.**

### Exclude list (verified 2026-05-24)

Skip these when picking a notebook by topic — they are personal/venue-specific or non-research:

| ID | Title | Why excluded |
|---|---|---|
| `d2e45817-c46a-4442-b72d-f563611e3f90` | Kingdom Come: Deliverance 2 — Ultimate Starter's Guide | Video game |
| `75f6ff94-102e-4b2e-9fad-7b7802f12a8f` | Rendezvous Hotel Ballroom AV Systems — Technical | Single-venue operations |
| `c49ee507-089c-436b-953d-536b4c3dadf7` | Rendezvous Hotel Melbourne Events and Weddings Guide | Single-venue operations |
| `ed0508f0-7c88-4aad-8657-aea9b234b62d` | The Aberfeldy Track and West Gippsland Visitor Guide | Tourism brochure |
| `0812b335-c3a9-46d7-83be-371cf960061f` | *(empty title, 0 sources)* | Empty placeholder |

When a new notebook appears that's clearly off-topic (gaming, single-venue ops, tourism, empty), add it here — don't maintain a positive include set.

### Named lookups (for natural-language references)

When the user says "the hermes notebook", "the eval notebook", "AI papers safety notebook", map to:

| Phrase | ID |
|---|---|
| hermes / hermes agent | `7a41bcf1-7a9f-483b-9941-92c54cf91a12` (Hermes Agent Documentation) |
| hermes local / fleet ops | `0806a362-74d1-449d-8c81-8b4dfd46c7d0` (z9t Fleet Operations Runbook), `d502ee57-872a-46b3-b018-35d35debcabc` (Hermes Agent Local Operations) |
| eval / eval tutorial / best practices | `d2e788d0-1228-4b3e-a985-225f07719867` (LLM Evaluation: Tutorial and Best Practices) |
| eval benchmarks / benchmarks notebook | `b2660ab7-b5b4-41ea-9e54-01e87d11827c` (AI Papers: Evaluation Benchmarks) |
| agent eval harness / LLMia | `abe4ffce-2a7a-43d0-a150-605c81ff4fa6` (Agent Evaluation Harness / LLMia Research) |
| AI papers (general) | the `AI Papers: *` notebooks — list them and pick or ask |
| RL / RL for LLMs | `db8255fc-5fe1-4a24-8ed7-c7867fbfde4f` (RL for LLMs: A Curated Research Taxonomy) |
| memory / sandbox architectures | `6c78ac1f-eaa3-4306-a6e8-69e15a1cf414` (Implementing Memory and Sandbox Architectures for AI Agents) |
| MCP servers register | `67514477-3b61-4375-ab46-0b2bca991f13` (MCP Servers and Tooling Register) |
| DNS / tunnels | `c3322041-d9a7-46d1-b851-e8d9f2492400` (DNS / Domain / Tunnel Operations) |

If a phrase doesn't map, run `notebook_list` and disambiguate by title — never guess an ID.

## Auth recovery

The MCP server itself instructs:

> If you get authentication errors, run `nlm login` via your Bash/terminal tool. To switch Google Accounts: `nlm login switch <profile>`. The MCP server instantly uses the active default profile.

Only fall back to `save_auth_tokens` (manual cookie paste) if the `nlm login` browser flow fails.

## Failure modes

- **`No such command '<uuid>'`** — wrong CLI syntax. Use `nlm query notebook <uuid> "<q>"`, not `nlm query <uuid> "..."`.
- **MCP "Failed to connect"** — endpoint unreachable. Try the curl probe; if it times out, host is offline → use the CLI.
- **Auth expired** — `nlm login --check`; if invalid, `nlm login` (browser) or `nlm login --manual -f cookies.txt`.
- **Stale tool list after registration** — restart the agent session so MCP tools surface.
- **Large JSON answer overflows context** — write to a file (`> /tmp/nlm-answer.json`) and Read it.
