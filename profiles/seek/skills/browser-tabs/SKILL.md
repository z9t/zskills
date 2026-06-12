---
name: browser-tabs
title: Browser Tabs — Background Tab Search and Focus
description: "Search and focus browser tabs without stealing focus or changing the active app. list and search are pure reads. focus switches the current tab silently. Ask the user before activating or revealing anything."
version: 1.0.0
author: minim
platforms: [macos]
metadata:
  hermes:
    tags: [Browser, Tabs, Safari, Chrome, Brave, Arc, Focus]
    category: productivity
    requires_toolsets: [terminal]
---

# Browser Tabs

## What it does

Search and focus browser tabs **in the background** — list and search are pure reads with zero side effects. `focus` switches the current tab silently without activating the browser.

## Core principle

**Default: invisible.** The tab lister never touches focus, visibility, or the frontmost app. If the user asks "which tab did you find" or "visit that GitHub page", that's when you activate and show it.

## Commands

All via `terminal` calling `browser-tabs-helper.sh`:

```
browser-tabs-helper.sh list [safari|chrome|brave|arc|firefox|edge|librewolf]
browser-tabs-helper.sh search <query> [browser]
browser-tabs-helper.sh focus <windowIndex> <tabIndex> [browser]
browser-tabs-helper.sh back [browser]
browser-tabs-helper.sh browsers
```

Default browser: `safari`.

## Output format (JSON)

```json
{
  "tabs": [
    {
      "windowIndex": 0,
      "tabIndex": 3,
      "title": "Repository | GitHub",
      "url": "https://github.com/owner/repo"
    }
  ],
  "count": 1,
  "running": true
}
```

`running: false` → browser not open, empty tabs returned.

## UX rules

| Command  | Focus steal | Activation | Visibility |
|----------|------------|------------|------------|
| `list`   | No         | No         | No         |
| `search` | No         | No         | No         |
| `focus`  | Sets current tab only | No (silent) | No    |
| `back`   | Restores previous tab | No        | No        |

**Focus is silent.** `focus` changes the current tab but does NOT bring the browser to front. If the user says "which tab is that" or "visit it", THEN you activate.

## Script locations

**Shared utilities** (accessible to all profiles/processes):
```
~/Documents/Code/utilities/browser-tabs-helper.sh   # shell wrapper — canonical interface
~/Documents/Code/utilities/list-tabs.js              # JXA tab lister
~/Documents/Code/utilities/focus-tab.js              # JXA focus (AppleScript fallback for mutations)
~/Documents/Code/utilities/focus-tab.applescript     # AppleScript silent-focus fallback
```

**Skill bundle** (self-contained, pushed to SkillMD server):
```
skills/browser-tabs/scripts/list-tabs.js
skills/browser-tabs/scripts/focus-tab.js
skills/browser-tabs/scripts/focus-tab.applescript
skills/browser-tabs/tools/browser_tabs.py            # Hermes tool wrapper
skills/browser-tabs/references/osascript-jxa-focus-debug.md
```

## Hermes tool wrapper

Tools registered:
- `list_browser_tabs(browser, query)` → JSON tabs
- `focus_browser_tab(window_index, tab_index, url, browser)` → JSON confirmation

## Supported browsers

Safari, Google Chrome, Brave Browser, Arc, LibreWolf, Firefox, Microsoft Edge

## Reference

- `references/osascript-jxa-focus-debug.md` — session log: JXA `-1700` type error, why AppleScript-only works for focus mutations

## Pitfalls

- **Arc**: uses Spaces model — `focus` requires `windowIndex,spaceIndex,tabIndex,url` format
- **Firefox**: best-effort, uses different tab API
- **JXA focus is broken for tab switching** — `win.currentTab = tab` raises `-1700` type error in JavaScript for OSA. The **only** reliable silent-focus approach is pure AppleScript: `set current tab of w to tab N of w` with **no** `app.activate()`, **no** `visible` toggling. Do NOT use JXA for the focus mutation. `osascript -e "tell application \"Safari\"...end tell"` works; `osascript -l JavaScript` does NOT for this operation.
- State file `~/.browser-tabs-helper.state` tracks previous tab per browser for `back`
- Very large tab sets (>500 tabs) may take 1-2s