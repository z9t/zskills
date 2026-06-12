---
name: macos-apple-automation
description: "Use when automating Apple/macOS apps and personal data surfaces: Notes, Reminders, Messages/iMessage/SMS, Find My, and background UI control. Provides tool/CLI choices, permissions, verification, and safe fallbacks."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [macos, apple, notes, reminders, messages, findmy, computer-use, automation]
    related_skills: [macos-computer-use]
---

# macOS / Apple Automation

## Overview

Use this class-level skill for Apple ecosystem tasks on macOS. Prefer purpose-built CLIs when available; use background `computer_use` or AppleScript only when no reliable CLI exists. Always verify the result from the app/CLI state after acting.

## Decision Table

| User intent | Primary path | Notes |
|---|---|---|
| Create/search/edit Apple Notes | `memo` CLI | Requires Notes.app signed into iCloud and Automation permission. |
| Add/list/complete reminders | `remindctl` | Requires Reminders permission; syncs through iCloud. |
| Send/read iMessage or SMS | `imsg` CLI | Requires Messages.app signed in plus Full Disk Access/Automation permissions. Never type secrets. |
| Locate devices or AirTags | FindMy.app + AppleScript/UI capture | Apple exposes no stable CLI; use screenshots carefully and do not leak unrelated windows. |
| Interact with arbitrary Mac apps | `computer_use` background control | Capture first, click by SOM element index, verify after every state change. |

## Apple Notes (`memo`)

Prerequisites: macOS with Notes.app signed in; install with `brew tap antoniorodr/memo && brew install antoniorodr/memo/memo`. Grant Automation access when prompted.

Typical workflow:

```bash
memo search "query"
memo new "Title" --body "Body text"
memo show "Title"
```

Use for durable user notes only when the user explicitly wants information saved to Apple Notes. Do not confuse Apple Notes with Hermes memory.

## Apple Reminders (`remindctl`)

Prerequisites: `brew install steipete/tap/remindctl`, then check/authorize:

```bash
remindctl status
remindctl authorize
```

Common operations:

```bash
remindctl add "Task title" --list Reminders
remindctl list
remindctl complete <id-or-title>
```

Confirm the target list and date/time if ambiguity would create the wrong reminder.

## Messages / iMessage / SMS (`imsg`)

Prerequisites: Messages.app signed in; `brew install steipete/tap/imsg`; grant Full Disk Access and Automation permission. Use this for user-requested messages only. Do not send sensitive content, payment info, passwords, or unsolicited messages.

Workflow:

```bash
imsg contacts search "Name"
imsg send "+15551234567" "Message text"
imsg chats
```

After sending, verify with `imsg` history or the Messages UI when possible.

## Find My

Apple provides no stable Find My CLI. Use FindMy.app via AppleScript/background UI only after confirming the user asked to locate their own devices/items. Prefer app-scoped captures so other windows are not exposed. Treat locations as sensitive personal data; summarize only what the user requested.

## Background UI Control

When a purpose-built CLI is unavailable or fails:

1. Capture the target app: `computer_use(action='capture', app='<App>', mode='som')`.
2. Click by element index, not coordinates.
3. Type only non-secret text supplied by the user.
4. Re-capture after each state-changing action.
5. Stop at permission dialogs, password prompts, payment UI, or other sensitive prompts.

## Common Pitfalls

1. **Permission failures look like missing data.** Check macOS Privacy & Security permissions before assuming an app has no notes/messages/reminders.
2. **iCloud sync lag.** Verify local app state, but warn if cross-device sync may take time.
3. **Find My data is sensitive.** Avoid broad screenshots and do not include unrelated device/location details.
4. **CLI names are easy to mix up.** Notes uses `memo`; Reminders uses `remindctl`; Messages uses `imsg`.

## Verification Checklist

- [ ] Correct Apple surface/tool selected.
- [ ] Required macOS permissions checked or requested by the tool.
- [ ] User intent and recipient/list/item are unambiguous before side effects.
- [ ] Result verified via CLI output or app state.
- [ ] No secrets, payments, or sensitive prompts handled by the agent.
