---
name: apple-notes
description: "Manage Apple Notes and Reminders via CLI — memo and remindctl. Use for all Apple ecosystem productivity (Notes, Reminders) on macOS."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [macos]
metadata:
  hermes:
    tags: [Notes, Reminders, Apple, macOS, note-taking, todo]
    related_skills: [obsidian]
prerequisites:
  commands: [memo]
---

# Apple Notes

Use `memo` to manage Apple Notes directly from the terminal. Notes sync across all Apple devices via iCloud.

## Prerequisites

- **macOS** with Notes.app
- Install: `brew tap antoniorodr/memo && brew install antoniorodr/memo/memo`
- Grant Automation access to Notes.app when prompted (System Settings → Privacy → Automation)

## When to Use

- User asks to create, view, or search Apple Notes
- Saving information to Notes.app for cross-device access
- Organizing notes into folders
- Exporting notes to Markdown/HTML

## When NOT to Use

- Obsidian vault management → use the `obsidian` skill
- Bear Notes → separate app (not supported here)
- Quick agent-only notes → use the `memory` tool instead

## Quick Reference

### Search Notes

## Quick Reference

### View Notes

```bash
memo notes                        # List all notes
memo notes -f "Folder Name"       # Filter by folder
memo notes --search "query"       # Search notes (fuzzy) — NOTE: -s flag may error, use --search
memo notes -v N                   # View note N by index
```

### Create Notes

```bash
memo notes -a                     # Interactive editor (requires terminal/pty)
memo notes -a "Note Title"        # Quick add with title (still opens interactive editor)
```

### Programmatic Note Creation/Editing

`memo` is interactive-only for writing — you cannot pipe content. When you need to create or update a note with specific content programmatically (e.g. from a cron job or script), use AppleScript via `osascript`:

**Create a new note with content:**
```applescript
tell application "Notes"
    set newNote to make new note in account "iCloud" with properties {name:"Title", body:"Content"}
end tell
```

**Find and update an existing note:**
```applescript
tell application "Notes"
    set targetNote to first note in account "iCloud" whose name is "Exact Note Name"
    set body of targetNote to "New content"
end tell
```

**Append to a note:**
```applescript
tell application "Notes"
    set targetNote to first note in account "iCloud" whose name is "Note Name"
    set body of targetNote to (body of targetNote) & return & "New line"
end tell
```

**Pitfall:** Notes in subfolders cannot be accessed by `note "Name" of account "iCloud"` — you must iterate. For subfolder notes, search by name across all folders:
```applescript
tell application "Notes"
    repeat with f in every folder in account "iCloud"
        repeat with n in every note in f
            if name of n is "Target" then
                -- found it
            end if
        end repeat
    end repeat
end tell
```

**Pitfall:** Large AppleScript strings with special characters break shell escaping. Write the script to a temp `.applescript` file, run with `osascript /tmp/script.applescript`, then delete it. Use Python for string templating and `write_file` + `terminal` to invoke.

**Pitfall:** The iCloud account may have hundreds/thousands of notes. Iterating all notes is slow (can time out). Use exact name matching (`name of n is "X"`) not `contains` when possible, and prefer `memo notes -v N` for simple reads.
- **`memo` is interactive-only for note creation** — `memo notes -a` opens an interactive editor; it cannot accept piped or argument-based content. For programmatic note creation/update with multi-line content, use AppleScript (see below).

## Programmatic Note Creation (AppleScript)

When you need to create or update a note with substantial content programmatically — collab notes, scripts, formatted text — use AppleScript. `memo` is interactive-only and cannot accept piped content.

### Update an existing note by name

```applescript
tell application "Notes"
    set targetNote to first note in account "iCloud" whose name is "Exact Name"
    set body of targetNote to "Full content..."
end tell
```

### Create a new note

```applescript
tell application "Notes"
    tell account "iCloud"
        set newNote to make new note with properties {name:"Title", body:"Content"}
    end tell
end tell
```

### Long content (from file)

For notes over a few lines, write content to a temp `.txt` file first, then read it in AppleScript:

```applescript
set noteContent to read (POSIX file "/tmp/content.txt") as «class utf8»
tell application "Notes"
    set body of (first note in account "iCloud" whose name is "Title") to noteContent
end tell
```

### Run via osascript

Write the script to a temp `.applescript` file (never inline complex scripts in shell — escaping breaks), then run:

```bash
osascript /tmp/script.applescript
```

### Pitfalls

- **Note by name:** `note "X" of account "iCloud"` only finds root-level notes. Use `first note in account "iCloud" whose name is "X"` for subfolder notes. Large accounts (1000+ notes) can time out with iteration — use exact `is` matching, not `contains`.
- **Background execution:** AppleScript accessing Notes.app needs Automation permission (System Settings → Privacy → Automation). Cron jobs running as the same user work fine.
- **Collaborative notes:** Sync via iCloud automatically. Updates appear on all shared devices.
- **Body is plain text:** No rich formatting. Use markdown conventions for readability.
- **Shell escaping:** Special characters in AppleScript (quotes, backslashes, Unicode) always break inline `osascript -e`. Always use file-based approach.


## Rules

1. Prefer Apple Notes when user wants cross-device sync (iPhone/iPad/Mac)
2. Use the `memory` tool for agent-internal notes that don't need to sync
3. Use the `obsidian` skill for Markdown-native knowledge management
4. For programmatic note creation with multi-line content, use AppleScript via temp file — `memo` is interactive-only

---

# Apple Reminders (remindctl)

Manage the Seek reminder list as a persistent cross-session todo system via `remindctl`.

## Commands

```bash
# List all items in Seek list
remindctl list Seek

# List as JSON (for programmatic use)
remindctl list Seek --json

# Add a new item
remindctl add Seek "Task description here"

# Complete an item
remindctl complete <id>

# Find item ID
remindctl list Seek --json | python3 -c "import json,sys; [print(f'{r[\"id\"]}: {r[\"title\"][:60]}') for r in json.load(sys.stdin)]"
```

## Adding with Due Dates

To make a reminder pop up, add with a due date a few minutes in the future:

```bash
remindctl add Seek "Title" "Body" --due "2026-05-24 22:47"
```

## Workflow

- **Seek list** is the persistent todo list for investigation tasks, deferred work, and follow-ups
- A cron job (`seek-reminders-check`) runs at 9am and 9pm daily to check the list and work through actionable items
- Tasks that need user input stay pending with a note
- Tasks completed autonomously get marked done with a log entry
- New tasks discovered during a session get added to the list if they can't be completed immediately

## What Goes in the List

- Investigation/research tasks ("look into X tool")
- Deferred work ("set up Y when ready")
- Follow-ups from discussions
- Cross-session reminders the user wants tracked
- Links to reports and documents created during analysis

## What Does NOT Go in the List

- Immediate actions during the current session
- One-off commands or quick checks
- Session-specific transient todos

## Cross-Machine Pipeline (z9t-hub → Mac)

z9t-hub profiles can add reminders to this Mac via passwordless SSH:

1. Script at `~/.local/bin/add-reminder` on z9t-hub SSHes to `max@10.0.0.28`
2. Runs `/Users/max/.hermes/scripts/add-reminder.py` on this Mac
3. Due date auto-set to 5 minutes from creation (pops up on screen)

```bash
# From z9t-hub:
add-reminder "Title" "Body text"
```

Requires: `remindctl authorize` run once locally; script uses full path `/opt/homebrew/bin/remindctl` because SSH doesn't inherit PATH.

## Reminders Pitfalls

- `remindctl` requires one-time authorization: `remindctl authorize`
- SSH PATH doesn't include homebrew — use `/opt/homebrew/bin/remindctl` in scripts
- Due dates must be in format `YYYY-MM-DD HH:MM`
