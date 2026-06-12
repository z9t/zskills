# Context Engine Plugin — Quick Reference

The ContextEngine ABC is THE hook for custom context management. Unlike regular
plugins (which can only inject context or modify output), a context engine
*replaces the message list wholesale*. The `compress()` method gets the full
conversation and returns whatever it wants.

## ABC Interface

```python
# agent/context_engine.py
class ContextEngine(ABC):
    name: str                          # 'compressor', 'lcm', 'vibelaw'
    last_prompt_tokens: int
    last_completion_tokens: int
    last_total_tokens: int
    threshold_tokens: int
    context_length: int
    compression_count: int

    threshold_percent: float = 0.75    # when to trigger
    protect_first_n: int = 3           # messages preserved at head
    protect_last_n: int = 6            # messages preserved at tail

    def update_from_response(usage)    # track token counts
    def should_compress(tokens) -> bool  # decide when to fire
    def compress(messages, tokens, focus_topic) -> list  # THE main method
    def get_tool_schemas() -> list     # expose tools to agent
    def handle_tool_call(name, args, **kwargs) -> str  # handle engine tools
    def on_session_start(session_id)   # lifecycle
    def on_session_end(session_id, messages)  # lifecycle
    def on_session_reset()             # lifecycle
```

Key: `handle_tool_call()` receives `kwargs` that MAY include `messages` (the live
in-memory message list) — so engine tools can reach into what's still active.

## Plugin Structure

```
hermes-agent/plugins/context_engine/<name>/
├── __init__.py      # register(ctx) → ctx.register_context_engine(engine)
├── engine.py        # YourEngine(ContextEngine)
├── plugin.yaml      # {name, version, description}
```

Registration pattern:
```python
def register(ctx):
    from .engine import MyEngine
    ctx.register_context_engine(MyEngine())
```

## Selection

```yaml
# config.yaml
context:
  engine: "compressor"   # default built-in
  engine: "lcm"          # activates plugin named "lcm"
```

Only ONE engine active at a time. Never auto-activated — must be explicit.

## What You Can Do With This

1. **Topic-aware compression** — summarise noise into one line, preserve legal
   reasoning in detail
2. **Proactive triggers** — fire on topic drift or noise threshold, not just
   token limit (override `should_compress()`)
3. **Agent tools** — expose `myengine_recall`, `myengine_search`, `myengine_expand`
   so the agent can self-recover detail that was summarised away
4. **Structured summaries** — group by topic, flag unresolved questions
5. **Noise detection** — collapse debugging spirals, tool storms, error loops

## Plugin Discovery

```python
from plugins.context_engine import discover_context_engines, load_context_engine
available = discover_context_engines()  # [(name, desc, available), ...]
engine = load_context_engine("lcm")     # ContextEngine instance
```

## Reference

- Source: `hermes-agent/agent/context_engine.py` (211 lines, full ABC)
- Built-in: `hermes-agent/agent/context_compressor.py` (1748 lines, default impl)
- Plugin loader: `hermes-agent/plugins/context_engine/__init__.py` (219 lines, discovery)
