---
name: clipboard-to-markdown-links
description: Convert rich text clipboard (with hyperlinks) to Markdown [text](url) format using python3 + html2text + macOS NSPasteboard
---

# Clipboard to Markdown Links

Converts rich text from the clipboard (e.g., copied from a browser with hyperlinks) into Markdown link format `[text](url)`.

## How it works

Two scripts at `~/scripts/`:
- `clip2md.sh` — thin bash wrapper
- `clip2md.py` — Python script using macOS NSPasteboard via AppleScript-ObjC + html2text

The Python script reads the pasteboard's HTML data directly (preserving `<a href="...">` tags), falls back to RTF→HTML conversion via textutil, then plain text.

## Setup

```bash
pip3 install html2text
```

Create `~/scripts/clip2md.py` with the Python pasteboard reader (uses osascript + AppKit framework) and `~/scripts/clip2md.sh` as a thin wrapper.

## Typinator Integration

1. Create a new Typinator snippet
2. Set abbreviation (e.g. `;md`)
3. Change snippet type from "Text" to **"Execute Shell Script"** (NOT "Text")
4. Paste: `/Users/max/scripts/clip2md.sh`
5. Save

Workflow: copy rich text with links → type `;md` → paste with Cmd+V

## Important

- The snippet type in Typinator must be "Execute AppleScript" or "Execute Shell Script", NOT "Text" — otherwise it just types the script text.
- The script reads the NSPasteboard's HTML type directly, not via pbpaste, to preserve hyperlinks.

## Dependencies

- python3 (built into macOS)
- html2text (install via pip3)
- macOS 15+ (uses AppKit/Vision frameworks via osascript)
