# Context Engine Plugin Authoring

Full ABC interface, plugin structure, and gotchas from building a context
engine. Companion to the Context Engine section in hermes-agent SKILL.md.

## Plugin layout

```
hermes-agent/plugins/context_engine/<name>/
├── __init__.py      # register(ctx) → ctx.register_context_engine(engine)
├── engine.py        # class MyEngine(ContextEngine)
├── plugin.yaml      # {name, description, version}
└── ...              # supporting modules (summariser.py, store.py, etc.)
```

Do NOT put context engines in `~/.hermes/plugins/` — they live in the
Hermes repo itself (`hermes-agent/plugins/context_engine/`). The loader
at `plugins/context_engine/__init__.py` scans its sibling directories.

## __init__.py — registration

```python
from .engine import VibelawContextEngine

def register(ctx):
    ctx.register_context_engine(VibelawContextEngine())
```

The loader also supports auto-discovery: if no `register()` function exists,
it finds any `ContextEngine` subclass in the module and instantiates it.

## plugin.yaml

```yaml
name: vibelaw
version: 1.0.0
description: Topic-aware context engine for Australian legal profiles. Preserves legal reasoning detail, collapses debugging noise, and exposes vibelaw_recall tools.
```

## ContextEngine ABC — full interface

Source: `agent/context_engine.py`

### Required (abstract)

```python
class VibelawContextEngine(ContextEngine):
    @property
    def name(self) -> str:
        return "vibelaw"

    def update_from_response(self, usage: dict) -> None:
        """Called after every LLM response. Update token tracking."""
        self.last_prompt_tokens += usage.get("prompt_tokens", 0)
        self.last_completion_tokens = usage.get("completion_tokens", 0)
        self.last_total_tokens = self.last_prompt_tokens + self.last_completion_tokens

    def should_compress(self, prompt_tokens: int = None) -> bool:
        """Return True to fire compression this turn."""
        tokens = prompt_tokens or self.last_prompt_tokens
        return tokens >= self.threshold_tokens

    def compress(self, messages: list[dict], current_tokens: int = None,
                 focus_topic: str = None) -> list[dict]:
        """THE main hook. Receive full message list, return compacted list."""
        # ... topic detection, noise classification, selective summarisation
        return compacted_messages
```

### Optional — tools

```python
def get_tool_schemas(self) -> list[dict]:
    """Expose custom tools the agent can call."""
    return [
        {
            "name": "vibelaw_recall",
            "description": "Search past session history for discussion on a legal topic",
            "parameters": {
                "type": "object",
                "properties": {
                    "topic": {"type": "string", "description": "Legal topic to search for"}
                },
                "required": ["topic"]
            }
        }
    ]

def handle_tool_call(self, name: str, args: dict, **kwargs) -> str:
    """Handle agent tool calls. kwargs may include `messages` (live message list)."""
    if name == "vibelaw_recall":
        results = self.store.search(args["topic"])
        return json.dumps({"results": results})
    return json.dumps({"error": f"Unknown tool: {name}"})
```

### Optional — lifecycle

```python
def on_session_start(self, session_id: str, **kwargs) -> None:
    """Load persisted state on session start."""
    self.store = SessionStore(session_id)
    self.store.load()

def on_session_end(self, session_id: str, messages: list[dict]) -> None:
    """Flush state on session end (CLI exit, /reset, gateway expiry)."""
    self.store.flush(messages)

def on_session_reset(self) -> None:
    """Reset per-session state on /new or /reset."""
    super().on_session_reset()  # resets token tracking + compression_count
    self.store.reset()
```

### Optional — status display

```python
def get_status(self) -> dict:
    """Return status for /status display. Extend the default."""
    status = super().get_status()
    status["vibelaw_topics"] = self.topic_tracker.current_topics()
    status["vibelaw_noise_ratio"] = self.noise_detector.session_noise_ratio()
    return status
```

## Configuration

In `config.yaml`:
```yaml
context:
  engine: "vibelaw"   # activates the plugin engine
```

Default is `"compressor"` (built-in ContextCompressor). Plugin engines are
never auto-activated — the user sets this explicitly.

## Pitfalls

- **Engine runs in the agent loop** — slow NER or LLM calls in `should_compress()`
  block the entire agent. Keep that method fast (<100ms). Defer heavy work to
  `compress()` which is already blocking (the built-in compressor makes LLM calls).
- **profile sandbox path resolution** — `Path.home()` inside the Hermes agent process
  resolves to the profile sandbox home, not the real user home. Use
  `os.path.expanduser("~/Library/Caches/...")` with care. For profile-scoped storage,
  use the `session_id` and `hermes_home` from kwargs in `on_session_start()`.
- **Message format** — the message list passed to `compress()` is OpenAI-format
  (`[{"role": "user", "content": "..."}, ...]`). Tool outputs are in content strings
  as JSON. Do not assume a stable internal structure beyond the OpenAI spec.
- **focus_topic is optional** — it comes from `/compress <topic>` manual trigger.
  Engines that don't support it can ignore it. Engines that auto-detect topics
  should still honour an explicit focus_topic override.
- **Only one engine active** — setting `context.engine` switches the engine.
  No chain/composition supported.
- **Engine tools are auto-registered** — tools returned by `get_tool_schemas()` are
  added to the agent's tool list. They count toward the tool budget.
- **`compress()` must return valid OpenAI messages** — the returned list becomes the
  new conversation. Role alternation must be preserved (no two assistant messages
  in a row). The compression summary should be formatted as a user message or
  system message to avoid breaking alternation.
- **Testing in profile sandbox** — when testing the engine, `sys.modules` for
  `plugins.context_engine` and its parent packages may need to be pre-populated.
  Follow the pattern in `plugins/context_engine/__init__.py` lines 119-172.

## Parallel-Build Pattern

Complex context engines can be built as parallel workstreams, one agent per lane,
agreeing on a Python interface contract. Lane split from the Vibelaw build:

| Lane | Output | Dependencies |
|------|--------|-------------|
| Core + plugin wiring | `__init__.py`, `engine.py`, `plugin.yaml` | None |
| Topic tracker | `topic_tracker.py` | Stanza models (lazy-load) |
| Noise detector | `noise_detector.py` | None (regex only) |
| Summariser + compressor | `summariser.py`, `compressor.py` | Cheap LLM API key |
| Store + tools | `store.py`, `tools.py` | SQLite (stdlib) |

Each lane is 150-300 lines, self-contained, testable in isolation. Interface
contract defines input/output shapes so lanes slot together.
