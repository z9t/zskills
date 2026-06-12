---
name: macos-apple-automation
description: "macOS and Apple-app automation umbrella: Notes, Reminders, Messages, Find My, desktop computer_use, and theming."
version: 1.0.0
platforms: [macos]
metadata:
  hermes:
    tags: [macOS, Apple, Notes, Reminders, Messages, FindMy, desktop, automation]
---

# macOS Apple Automation

Use this umbrella for tasks involving native macOS apps, Apple ecosystem data, and background desktop control. Prefer CLI tools for structured app data; use `computer_use` or screenshots only when the app has no reliable CLI/API.

## Universal macOS desktop control

When the `computer_use` tool is available, drive the desktop in the background without stealing the user's cursor, keyboard focus, or Space.

1. Capture first, scoped to the relevant app when possible: `computer_use(action="capture", mode="som", app="Safari")`.
2. Click by element index, not raw coordinates: `computer_use(action="click", element=7)`.
3. Verify after state-changing actions with a new capture or `capture_after=True`.
4. Do not use `raise_window=True` unless the user explicitly asked to bring a window forward.
5. Never click permission dialogs, payment UI, password prompts, 2FA, or anything the user did not authorize.

## Apple Notes

Use `memo` for Notes.app operations that should sync across Apple devices.

```bash
memo notes
memo notes -s "query"
memo notes -a "Note Title"
memo notes -e
memo notes -ex
```

Use Obsidian or memory instead when the user wants Markdown-native knowledge management or agent-internal durable facts.

## Apple Reminders

Use `remindctl` for user-facing reminders and task lists that sync to iPhone/iPad.

```bash
remindctl status
remindctl today --json
remindctl add --title "Call mom" --list Personal --due tomorrow
remindctl edit 87354 --due "2026-05-15 14:00" --alarm "2026-05-15 13:30"
remindctl complete 1 2 3
```

Clarify when the phrase "remind me" could mean either Apple Reminders or an agent cronjob. `--due` is the actual due time; `--alarm` is the notification/early nudge time. Verify with JSON fields `dueDate` and `alarmDate`.

## iMessage / SMS

Use `imsg` to read and send Messages.app conversations.

```bash
imsg chats --limit 10 --json
imsg history --chat-id 1 --limit 20 --attachments --json
imsg send --to "+14155551212" --text "Hello"
imsg watch --chat-id 1 --attachments
```

Always confirm recipient and message content before sending. Never send to unknown numbers without explicit user approval, and verify attachment paths before sending files.

## Find My / AirTags

Find My has no public CLI/API. Use UI automation plus screenshots/vision.

```bash
osascript -e 'tell application "FindMy" to activate'
# then capture Find My with computer_use or screencapture and analyze visually
```

For AirTag tracking, keep the Find My item detail open; updates may stop when the page is not active. Respect privacy and only track devices/items the user owns.

## macOS theming

For desktop/iTerm visual theming, generate assets programmatically, write them to durable paths, set wallpaper or profile colors with macOS/iTerm automation, and verify by reading back the applied setting or taking a screenshot. Do not modify unrelated user appearance settings.

## Safety

- Native app automation often touches personal data; scope captures/actions narrowly.
- Confirm before sending messages, deleting notes/reminders, changing persistent settings, or starting location tracking.
- Use terminal/file tools for shell and file operations; do not type commands into Terminal.app via GUI.
