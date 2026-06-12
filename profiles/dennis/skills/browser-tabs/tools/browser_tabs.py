import json
import subprocess
import os
from tools.registry import registry

HERMES_HOME = os.path.expanduser("~/.hermes")
BIN_DIR = os.path.join(HERMES_HOME, "profiles/minim/bin")


def _run_osascript(script_path: str, *args) -> dict:
    cmd = ["osascript", "-l", "JavaScript", script_path] + list(args)
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if result.returncode != 0:
            return {"success": False, "error": result.stderr or result.stdout}
        try:
            return {"success": True, "data": json.loads(result.stdout)}
        except json.JSONDecodeError:
            return {"success": True, "data": {"raw": result.stdout}}
    except subprocess.TimeoutExpired:
        return {"success": False, "error": "Timeout after 30s"}
    except Exception as e:
        return {"success": False, "error": str(e)}


def list_browser_tabs(browser: str = None, query: str = None, profile: str = None) -> str:
    """
    Search open browser tabs across Chrome, Safari, Arc, Brave, Edge, Vivaldi, and Orion.
    Supports fuzzy search by title or URL.

    Args:
        browser: One of 'google chrome', 'safari', 'arc', 'brave', 'edge', 'vivaldi', 'orion'.
                 If omitted, lists all running browsers' tabs.
        query:   Optional search string to filter tabs by title or URL.
        profile: Profile name (auto-detected if omitted).

    Returns:
        JSON list of matching tabs with title, url, windowIndex, tabIndex.
    """
    if profile:
        script = os.path.join(HERMES_HOME, f"profiles/{profile}/bin/list-tabs.js")
    else:
        script = os.path.join(BIN_DIR, "list-tabs.js")

    if not browser:
        # Check all supported browsers
        all_tabs = []
        for b in ["Google Chrome", "Safari", "Arc", "Brave Browser", "Microsoft Edge", "Vivaldi", "Orion"]:
            res = _run_osascript(script, b, query or "")
            if res.get("success") and isinstance(res["data"], dict):
                items = res["data"].get("items", [])
                # Skip "not running" entries unless it's the only result
                running_tabs = [it for it in items if not it.get("title", "").endswith("is not running")]
                for tab in running_tabs:
                    tab["browser"] = b
                all_tabs.extend(running_tabs)
        return json.dumps({"success": True, "tabs": all_tabs, "count": len(all_tabs)})

    res = _run_osascript(script, browser, query or "")
    if not res.get("success"):
        return json.dumps({"success": False, "error": res.get("error")})

    data = res["data"]
    if isinstance(data, dict) and "items" in data:
        items = data["items"]
        # Skip placeholder "not running" single-item responses
        if len(items) == 1 and "is not running" in items[0].get("title", ""):
            return json.dumps({"success": True, "tabs": [], "count": 0, "browser_not_running": True})
        return json.dumps({"success": True, "tabs": items, "count": len(items)})

    return json.dumps({"success": True, "data": data})


def focus_browser_tab(window_index: int = None, tab_index: int = None, url: str = None, browser: str = None, profile: str = None) -> str:
    """
    Switch to a specific browser tab identified by window_index, tab_index and url.
    After switching, the browser window is brought to front.

    Args:
        window_index: 0-based index of the browser window.
        tab_index:    0-based index of the tab within that window.
        url:           URL of the tab (used for disambiguation).
        browser:      Browser name ('google chrome', 'safari', 'arc', etc.)
        profile:      Profile name (auto-detected if omitted).

    Returns:
        JSON confirmation with the tab title.
    """
    if profile:
        script = os.path.join(HERMES_HOME, f"profiles/{profile}/bin/focus-tab.js")
    else:
        script = os.path.join(BIN_DIR, "focus-tab.js")

    if url:
        query = f"{window_index},{tab_index},{url}"
    elif tab_index is not None:
        query = f"{window_index},{tab_index}"
    else:
        return json.dumps({"success": False, "error": "Either url or tab_index required"})

    res = _run_osascript(script, query, browser or "Google Chrome")
    if not res.get("success"):
        return json.dumps({"success": False, "error": res.get("error")})

    data = res["data"]
    if isinstance(data, dict) and "items" in data:
        return json.dumps({"success": True, "switched": True, "tab": data["items"][0] if data["items"] else None})

    return json.dumps({"success": True, "data": data})


# --- Registry ---

registry.register(
    name="list_browser_tabs",
    toolset="browser_tabs",
    schema={
        "name": "list_browser_tabs",
        "description": "Search open browser tabs across Chrome, Safari, Arc, Brave, Edge, Vivaldi, and Orion. Returns matching tabs with title, URL, window index, and tab index. Supports fuzzy search by title or URL. If no browser is specified, lists tabs from all running browsers.",
        "parameters": {
            "type": "object",
            "properties": {
                "browser": {
                    "type": "string",
                    "description": "Browser name: 'google chrome', 'safari', 'arc', 'brave', 'edge', 'vivaldi', or 'orion'. If omitted, searches all running browsers.",
                    "enum": ["google chrome", "safari", "arc", "brave", "edge", "vivaldi", "orion"]
                },
                "query": {
                    "type": "string",
                    "description": "Optional search string to filter tabs by title or URL (case-insensitive partial match)."
                },
                "profile": {
                    "type": "string",
                    "description": "Hermes profile name (auto-detected if omitted)."
                }
            }
        }
    },
    handler=lambda args, **kw: list_browser_tabs(
        browser=args.get("browser"),
        query=args.get("query"),
        profile=args.get("profile"),
    ),
)

registry.register(
    name="focus_browser_tab",
    toolset="browser_tabs",
    schema={
        "name": "focus_browser_tab",
        "description": "Switch to a specific browser tab by window index, tab index, and URL. Brings the browser window to front after switching. Works with Chrome, Safari, Arc, Brave, Edge, Vivaldi, and Orion.",
        "parameters": {
            "type": "object",
            "properties": {
                "window_index": {
                    "type": "integer",
                    "description": "0-based index of the browser window that contains the target tab."
                },
                "tab_index": {
                    "type": "integer",
                    "description": "0-based index of the tab within the window (used when URL is ambiguous or unavailable)."
                },
                "url": {
                    "type": "string",
                    "description": "URL of the target tab (used for disambiguation)."
                },
                "browser": {
                    "type": "string",
                    "description": "Browser name: 'google chrome', 'safari', 'arc', 'brave', 'edge', 'vivaldi', or 'orion'. Defaults to 'Google Chrome'.",
                    "enum": ["google chrome", "safari", "arc", "brave", "edge", "vivaldi", "orion"]
                },
                "profile": {
                    "type": "string",
                    "description": "Hermes profile name (auto-detected if omitted)."
                }
            }
        }
    },
    handler=lambda args, **kw: focus_browser_tab(
        window_index=args.get("window_index"),
        tab_index=args.get("tab_index"),
        url=args.get("url"),
        browser=args.get("browser"),
        profile=args.get("profile"),
    ),
)