---
name: apple-automation
description: "Use when controlling Apple/macOS personal apps and desktop affordances from Hermes: Notes, Reminders, Messages, Find My, background computer use, and desktop theming. Provides one umbrella workflow with app-specific subsections."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [macos]
metadata:
  hermes:
    tags: [apple, macos, automation, notes, reminders, messages, findmy]
    related_skills: []
---

# Apple / macOS Automation

## Overview

Use this class-level skill for Apple ecosystem actions that Hermes can perform from macOS: Notes, Reminders, Messages/SMS, Find My, desktop theming, and background GUI control. Prefer direct CLI tools when available; use computer-use automation only when no reliable CLI exists.

## When to Use

- User asks to create, search, edit, or organize Apple Notes.
- User asks to add, list, or complete Apple Reminders.
- User asks to send/read iMessage or SMS from the Mac.
- User asks to locate a device or AirTag in Find My.
- User asks to drive a macOS GUI app in the background.
- User asks to set wallpaper/theme/iTerm colors.

## Common Prerequisites

- macOS host with the relevant Apple app signed in to the user's iCloud account.
- Required privacy grants: Automation, Accessibility, Screen Recording, Contacts/Reminders/Notes as prompted.
- Do **not** type passwords, 2FA codes, payment details, or secrets. If a permission or password dialog appears, stop and ask.

## Notes.app via `memo`

Use `memo` for filesystem-like Notes workflows.

```bash
brew tap antoniorodr/memo && brew install antoniorodr/memo/memo
memo list
memo search "query"
memo create "Title" --body "Markdown-ish body"
memo edit <note-id>
```

Use Notes when the user explicitly wants content in Apple Notes or cross-device iCloud note sync. For agent memory, use Hermes memory/skills instead.

## Reminders.app via `remindctl`

Use `remindctl` for task reminders that should sync to iOS/macOS.

```bash
brew install steipete/tap/remindctl
remindctl status
remindctl lists
remindctl add "Pick up package" --due "tomorrow 5pm" --list Reminders
remindctl list --all
remindctl complete <id>
```

Clarify only when list/date ambiguity materially changes the reminder. Otherwise choose the default Reminders list and a reasonable parsed due time.

## Messages / SMS via `imsg`

Use the local Messages database/AppleScript wrapper where available.

```bash
imsg contacts search "Name"
imsg send "+155****4567" "Message text"
imsg recent --limit 20
```

Safety: sending a message is an external side effect. Draft/confirm if the wording, recipient, or timing is ambiguous. Never send secrets.

## Find My

Apple provides no stable public CLI for Find My. Use GUI automation and screenshots.

1. Open Find My.
2. Use background `computer_use` capture scoped to the app.
3. Navigate People / Devices / Items.
4. Read location from visible UI only; state uncertainty if the view is stale or low confidence.

Prefer element-index clicks from `computer_use(action='capture', mode='som', app='Find My')`. Do not click permission dialogs.

## Background macOS Computer Use

Use Hermes `computer_use` for GUI-only tasks while avoiding user disruption.

1. Capture with `mode='som'` and `app='<App Name>'` when possible.
2. Click by numbered element index, not raw coordinates.
3. Type via `computer_use(action='type')`; send shortcuts via `action='key'`.
4. Re-capture after every state-changing action.
5. Never raise windows unless the user explicitly asks.

## Theming

For wallpaper/iTerm/cohesive desktop theming:

- Generate or choose wallpaper assets first.
- Apply system wallpaper with `osascript` or the user's theming helper.
- Apply terminal color profiles only after backing up existing settings.
- Verify visually with a screenshot.

## Common Pitfalls

1. **Using GUI automation when a CLI exists.** Prefer `memo`, `remindctl`, or `imsg` because they are auditable and repeatable.
2. **Assuming iCloud state is current.** Sync can lag; verify after writes.
3. **Stealing focus.** Use background `computer_use`; avoid `raise_window=true`.
4. **Treating visible Find My text as exact telemetry.** Report timestamp/staleness and confidence.

## Verification Checklist

- [ ] Correct app/tool chosen for the requested Apple action.
- [ ] Permissions/auth state checked before acting.
- [ ] External messages/reminders/notes verified after creation or edit.
- [ ] GUI operations re-captured after each mutation.
- [ ] No permission dialogs, passwords, or secret entry were handled by the agent.
