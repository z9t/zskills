# A2A Multi-Agent Card Discovery

## Problem

The standard `A2AStarletteApplication` serves exactly ONE agent card at
`/.well-known/agent-card.json`. When you have multiple Hermes profiles on a
single server (theo_netops, noel_knowall, zscout, zsoop), you want all of
them discoverable through a single A2A endpoint.

## Solution

Add custom Starlette routes to the A2A app that serve a multi-card directory.

### Card files

Store one JSON file per agent in an `agent_cards/` directory alongside the
server script:

```
~/.config/z9t/hermes/agent_cards/
├── hermes.json          # generic Hermes card
├── theo_netops.json     # network ops
├── noel_knowall.json    # knowledge keeper
├── zscout.json          # recon/maintenance
└── zsoop.json           # orchestrator
```

Each file is a standard A2A agent card:

```json
{
  "name": "Theo (Network Operations)",
  "description": "Network operations agent for z9t fleet...",
  "version": "1.0",
  "url": "http://localhost:8801/",
  "capabilities": {"streaming": false, "pushNotifications": false},
  "defaultInputModes": ["text/plain"],
  "defaultOutputModes": ["text/plain"],
  "skills": [
    {"id": "network-scan", "name": "Network scan", "description": "...", "tags": ["network"]}
  ]
}
```

### Server patch

In the `build_app()` function, after building the A2A app, add custom routes:

```python
from starlette.routing import Route
from starlette.responses import JSONResponse

async def agent_cards_index(request):
    """Serve the full agent card directory listing."""
    cards = {}
    port = request.app.state.port
    for f in sorted(CARDS_DIR.glob("*.json")):
        data = json.loads(f.read_text())
        cards[f.stem] = {
            "name": data.get("name", f.stem),
            "description": data.get("description", ""),
            "version": data.get("version", "1.0"),
            "skills": data.get("skills", []),
            "url": f"http://localhost:{port}/",
        }
    return JSONResponse({"agents": cards, "count": len(cards)})


async def agent_card_by_name(request):
    """Serve a specific agent card by name."""
    name = request.path_params.get("name", "").replace(".json", "")
    card_path = CARDS_DIR / f"{name}.json"
    if not card_path.exists():
        return JSONResponse({"error": "not found"}, status_code=404)
    return JSONResponse(json.loads(card_path.read_text()))


def build_app(port=8801):
    # ... existing card loading and app building ...

    app = A2AStarletteApplication(agent_card=card, http_handler=request_handler).build()

    # Add discovery routes BEFORE the main A2A routes (order matters)
    app.router.routes.insert(0, Route("/.well-known/agent-cards/", agent_cards_index))
    app.router.routes.insert(0, Route("/.well-known/agent-cards/{name}", agent_card_by_name))
    app.state.port = port
    return app
```

### Endpoints

| Endpoint | Returns |
|---|---|
| `/.well-known/agent-card.json` | Default Hermes card (standard A2A) |
| `/.well-known/agent-cards/` | Directory: all agents with name, description, skills |
| `/.well-known/agent-cards/theo_netops` | Theo's full A2A card |
| `/.well-known/agent-cards/noel_knowall` | Noel's full A2A card |

### Discovery flow

1. External agent queries `/.well-known/agent-cards/`
2. Gets full directory — names, descriptions, skills, URLs
3. Selects the right specialist based on description + skills
4. Routes task to that specialist via Kanban (not raw A2A — the A2A server wraps a single MiniMax instance)

### Pitfalls

- **`app.routes` property has no setter** in newer Starlette. Use `app.router.routes.insert(0, ...)` to prepend routes. `app.routes = custom_routes + list(app.routes)` fails with `AttributeError: property 'routes' of 'Starlette' object has no setter`.

- **a2a-sdk version matters.** The server code imports from `a2a.server.apps` which exists in 0.3.x but was restructured in 1.0.x. Pin to `a2a-sdk==0.3.26` if your imports include `A2AStarletteApplication`.

- **Order matters.** Custom routes must be inserted BEFORE the A2A catch-all routes, or the A2A handler will intercept them and return 405.

- **Service restart.** The service file uses the Hermes venv python. Make sure `a2a-sdk` and `starlette` are installed in that venv — they may not be installed by default.

- **Agent cards ≠ agent routing.** The cards provide discovery metadata. Actual task execution goes through the Kanban dispatcher, not the A2A endpoint. Don't expect `POST /tasks/send` to reach a specific profile.
