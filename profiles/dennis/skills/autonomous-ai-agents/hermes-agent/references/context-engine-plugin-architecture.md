# Hermes Context Engine Plugin Architecture

Discovered and validated 2026-05-20 while designing a topic-aware compression
engine for the VibeLaw/denuto legal profile.

## The ContextEngine ABC

At `agent/context_engine.py` — the abstract base class all context engines
must implement. This is the hook for custom compression strategies.

### Key Methods

| Method | Purpose | Called When |
|---|---|---|
| `compress(messages, current_tokens, focus_topic)` | Return new (compact) message list | When `should_compress()` returns True |
| `should_compress(prompt_tokens=None)` | Decide whether to fire | After each turn |
| `update_from_response(usage)` | Track token counts | After each LLM response |
| `get_tool_schemas()` | Expose custom tools to the agent | At session init |
| `handle_tool_call(name, args, **kwargs)` | Execute a custom tool | When agent calls the tool |
| `on_session_start(session_id)` | Load persisted state | Session start |
| `on_session_end(session_id, messages)` | Flush state, close connections | Session end |
| `on_session_reset()` | Reset per-session counters | /new or /reset |
| `update_model(model, context_length, ...)` | Recalculate budgets | Model switch |

### Key Fields

- `last_prompt_tokens`, `last_completion_tokens`, `last_total_tokens` — read by run_agent.py for display
- `threshold_percent` — when to trigger (default 0.75, can lower to be more aggressive)
- `protect_first_n`, `protect_last_n` — messages always preserved verbatim
- `context_length`, `threshold_tokens` — token budget
- `compression_count` — increment on each compress() call

### The compress() Method

This is THE hook. Receives the FULL message list, returns a new one. The engine
can summarise, build a DAG, selectively trim, or do anything — as long as the
returned list is valid OpenAI-format.

```python
def compress(
    self,
    messages: List[Dict[str, Any]],
    current_tokens: int = None,
    focus_topic: str = None,
) -> List[Dict[str, Any]]:
```

- `focus_topic` — from `/compress <topic>`. Engines can use this to prioritise
  preserving information related to that topic.

### Custom Tools

Engines can expose tools to the agent. The built-in compressor returns nothing.
LCM would expose `lcm_grep`, `lcm_describe`, `lcm_expand`. Useful for letting
the agent self-recover detail that was summarised away.

Tools are registered via `get_tool_schemas()` (returns OpenAI function-calling
schemas) and handled via `handle_tool_call()`. The `**kwargs` on handle_tool_call
includes `messages: the current in-memory message list`.

## Plugin Structure

Context engine plugins live at `hermes-agent/plugins/context_engine/<name>/`.

```
plugins/context_engine/vibelaw/
├── __init__.py      # def register(ctx): ctx.register_context_engine(engine)
├── engine.py        # VibelawContextEngine(ContextEngine)
├── plugin.yaml      # {name, version, description}
├── compressor.py    # compress() logic
├── summariser.py    # LLM summarization
└── ...              # Additional modules
```

### Registration Pattern

```python
# __init__.py
def register(ctx):
    from .engine import MyEngine
    ctx.register_context_engine(MyEngine())
```

The discovery system (`plugins/context_engine/__init__.py`) scans subdirectories,
loads their `__init__.py`, and calls `register(ctx)` with an `_EngineCollector`.

### Activation

```yaml
# config.yaml
context:
  engine: "vibelaw"    # replaces built-in compressor
```

Only ONE engine active at a time. Must be explicitly set — never auto-activated.

## Key Difference from Plugin Hooks

The general plugin system hooks (`pre_llm_call`, `transform_llm_output`, etc.)
can only inject context or modify output. They CANNOT delete or modify messages
in the active conversation history.

A context engine REPLACES the compression system wholesale. The `compress()`
method controls the full message list — can remove, reorder, summarise, or
expand anything. This is the right hook for active context trimming, topic-aware
summarization, and memory-recall tools.

## Use Cases Enabled

- **Topic-aware compression:** summarise debugging noise into one line, preserve
  legal reasoning in detail
- **Proactive compression:** trigger on topic drift or noise ratio, not just
  token limit
- **Agent memory tools:** expose `recall(topic)`, `search(query)`, `expand(id)`
  so the agent can self-recover compressed detail
- **Session persistence:** store full history in SQLite on session end via
  `on_session_end()`, query it via custom tools
- **Multi-session knowledge:** the engine can persist state across sessions,
  building up a knowledge base over time

## Reference

- Full ABC: `/Users/max/.hermes/hermes-agent/agent/context_engine.py` (211 lines)
- Built-in compressor: `/Users/max/.hermes/hermes-agent/agent/context_compressor.py` (1748 lines)
- Plugin discovery: `/Users/max/.hermes/hermes-agent/plugins/context_engine/__init__.py` (219 lines)
- Docs: https://hermes-agent.nousresearch.com/docs/developer-guide/context-engine-plugin
