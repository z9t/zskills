---
name: macos-clipboard-automation
title: macOS Clipboard Automation
description: "Convert rich text / HTML clipboard content to Markdown on macOS. Covers the textutil + html2text pipeline, Typinator AppleScript integration, and Automator/Shortcuts alternatives. Primarily for preserving hyperlinks as [text](url) format."
category: productivity
---

# macOS Clipboard Automation

Convert rich text clipboard content (links, formatting) to Markdown format.

## When to Use

- User copied text with hyperlinks from a browser, Notes, or other rich-text app and wants to paste as Markdown `[text](url)`
- User wants a right-click or keyboard-shortcut-triggered pipeline for clipboard format conversion
- User asks about html2text, textutil, pbpaste, NSPasteboard, Typinator integration for Markdown conversion
- User wants to build an Automator Quick Action or Shortcut for clipboard -> Markdown conversion

## Core Pipeline

The primary conversion strategy uses a three-tier fallback:

```
1. NSPasteboard HTML (most reliable — direct pasteboard access via AppleScript-ObjC)
2. RTF → textutil → HTML (fallback when no HTML type on pasteboard)
3. Plain text (last resort — links already stripped)
```

### Approach 1: NSPasteboard HTML (Recommended, Most Reliable)

Accesses the pasteboard's HTML representation directly using AppleScript-ObjC. This is
the most reliable method because browsers (Safari, Chrome) put full HTML with intact
`<a href>` tags on the pasteboard — but `pbpaste` doesn't expose it.

**Script:** `scripts/clip2md.py` (bundled with this skill) handles all three strategies.

```bash
pip3 install html2text
python3 /path/to/scripts/clip2md.py   # reads clipboard, writes Markdown to stdout
python3 /path/to/scripts/clip2md.py | pbcopy  # convert in place
```

**Reference:** `references/html-pasteboard-access.md` for NSPasteboard API details.

### Approach 2: RTF pipeline (Legacy)

```
pbpaste -Prefer rtf → textutil -convert html → html2text → Markdown
```

```bash
pbpaste -Prefer rtf | textutil -stdin -format rtf -convert html -stdout | python3 -m html2text --ignore-images --body-width=0
```

**⚠ Known limitation:** `pbpaste -Prefer rtf` silently falls back to plain text
in some scenarios, stripping all link data. Prefer Approach 1 for reliability.

### Important html2text flags (CLI)

```bash
python3 -m html2text --ignore-images --body-width=0 --ignore-emphasis
# ──────────────────────────────────────────────────────────
# --body-width=0        disable line wrapping (CRITICAL for link preservation)
# --ignore-images       skip <img> tags
# --ignore-emphasis     strip bold/italic
# --reference-links     use reference-style links instead of inline
# --ignore-links        strip ALL links (only want text?)
# --protect-links       add brackets around link syntax
# --mark-code           delimit code with backticks
```

### Important html2text flags (Python API)

| Param | Default | Effect |
|-------|---------|--------|
| `body_width` | 78 | Set to 0 to disable line wrapping |
| `ignore_links` | False | Set True to strip all links |
| `ignore_images` | False | Set True to strip images |
| `ignore_emphasis` | False | Set True to remove bold/italic |
| `ignore_tables` | True | Set False to preserve tables |
| `single_line_break` | False | Set True for fewer line breaks |
| `mark_code` | False | Set True to delimit code with backticks |
| `google_doc` | False | Set True for Google Docs HTML input |
| `protect_links` | False | Set True to separate link brackets from text |
| `skip_internal_links` | False | Set True to remove anchor-only links |
| `default_image_alt` | '' | Alt text for images with none |
| `unicode_snob` | False | Set True to prefer Unicode chars (recommended) |

## Typinator: Two Distinct Configuration Types

Typinator has **two separate mechanisms** for running scripts — they are NOT the same thing:

### A. "Execute AppleScript" snippet action (RECOMMENDED — runs silently)

This is a **snippet action type** that you select from the **Action dropdown** at the top
of the snippet editor (separate from the left/right expansion/smart-element panel).

1. Create a new snippet, abbreviation `;md`
2. In the **Action dropdown** at the top, choose **"Execute AppleScript"**
3. Paste this AppleScript code into the snippet body:
   ```applescript
   do shell script "/path/to/scripts/clip2md.sh"
   set the clipboard to the result
   ```
4. Save

AppleScript actions run silently — no text is typed or pasted. The script puts the
Markdown result directly on your clipboard. **Cmd+V** to paste after triggering.

**Workflow:** Copy rich text → type `;md` → paste (Cmd+V)

**⚠ This is NOT the same as inserting an AppleScript smart element into a text snippet.**
There is no "Paste after expansion" checkbox for AppleScript actions (that only exists
for text snippets). AppleScript actions run completely silently.

### B. HTML expansion + Script smart element (tricky — stdout gets typed)

Typinator has a **two-axis configuration**: left side (expansion type: plain text,
rich text, HTML, picture) and right side (smart elements). When you set expansion type
to **HTML** and add a **script smart element** on the right, **the script's stdout gets
typed out as plain text** — the script is NOT executed silently. This means the script
must produce NO stdout and instead write to clipboard internally.

**Script:** `scripts/clip2md_silent.sh` — reads clipboard, converts, writes back
via `pbcopy`, produces zero stdout output.

1. Open **Typinator**, create new snippet, abbreviation `;md`
2. **Left side:** set expansion type to **HTML**
3. **Right side:** add a **Shell Script** smart element that runs:
   ```
   /path/to/scripts/clip2md_silent.sh
   ```
4. Since the script outputs nothing to stdout, Typinator types nothing
5. The converted Markdown is already on your clipboard
6. **Cmd+V** to paste

**⚠ Pitfall:** If the script produces ANY stdout (even errors), Typinator types
that text out character-by-character. This is why Approach A (Execute AppleScript
action) is simpler and more reliable.

### C. Inline AppleScript smart element (legacy, quoting issues)

```applescript
set mdOutput to do shell script "pbpaste -Prefer rtf | textutil -stdin -format rtf -convert html -stdout | python3 -m html2text --ignore-images --body-width=0"
set the clipboard to mdOutput
```

This inserts an AppleScript smart element into a **text** snippet. The AppleScript's
return value becomes part of the text Typinator types. If `return mdOutput` is used,
the Markdown gets typed out character-by-character (slow). If `return ""` is used,
nothing is typed and the clipboard is already set via `set the clipboard to...`.

Only use if you can't install the Python script or html2text.

## Automator Quick Action (Right-Click Services Menu)

For users who want a **right-click → Services** menu option (no Typinator needed).

### Via Automator UI (recommended)

1. Open **Automator** → New **Quick Action**
2. Set "Workflow receives" → **rich text** → in **any application**
3. Set "Image" and "Color" if desired for the Services menu icon
4. Add **"Run Shell Script"** action (pass input: to stdin) with:
   ```bash
   /path/to/scripts/clip2md.py
   ```
5. Add **"Copy to Clipboard"** action
6. Save as "Copy Links as Markdown"

### Via manual workflow bundle (for automation/CLI setup)

The `.workflow` bundle is a directory with this structure:

```
~/Library/Services/Name.workflow/
└── Contents/
    ├── Info.plist          # Service registration metadata
    └── document.wflow       # Workflow action chain
```

**Info.plist** must include NSServices keys for macOS to recognize it as a Service:

```xml
<key>NSServices</key>
<array>
    <dict>
        <key>NSMenuItem</key>
        <dict>
            <key>default</key>
            <string>Copy Links as Markdown</string>
        </dict>
        <key>NSMessage</key>
        <string>runWorkflowAsService</string>
        <key>NSSendTypes</key>
        <array>
            <string>NSRTFPboardType</string>
            <string>NSStringPboardType</string>
            <string>public.rtf</string>
            <string>public.text</string>
        </array>
    </dict>
</array>
```

### Registering the service

After placing a `.workflow` bundle in `~/Library/Services/`, run:

```bash
# Register with the pasteboard server
/System/Library/CoreServices/pbs -flush

# Or force Automator to pick it up
open ~/Library/Services/Name.workflow  # opens in Automator, registers
```

Then enable it at **System Settings → Keyboard → Keyboard Shortcuts → Services →
Text → Copy Links as Markdown** (check the box). It also accepts a keyboard
shortcut assignment in that same pane.

After enabling, select text with links in any app, right-click, and go to
**Services → Copy Links as Markdown**. Paste the result.

## Alfred Workflow Approach (Recommended over Typinator for Complex Pipelines)

Alfred's workflow system is purpose-built for clipboard operations, unlike Typinator
which was designed for text expansion and fights non-typing outputs.

### Setup

1. Open **Alfred Preferences** → **Workflows** → **+** → **Blank Workflow**
2. Add a **Trigger** (choose based on preference):
   - **Universal Action** — select text with links, hit Universal Action hotkey
     (default ⌥⌘\\), pick "Copy Links as Markdown" from the action list
   - **Keyword** — type a keyword like `md` in Alfred, script runs silently
   - **Hotkey** — assign a global keyboard shortcut
3. Add a **"Run Script"** action connected to the trigger:
   - Language: **/bin/bash** (or **/usr/bin/python**)
   - Script:
     ```bash
     /path/to/scripts/clip2md.py | pbcopy
     ```
     (The script reads clipboard HTML, converts to Markdown, pipes to pbcopy)
4. Set the **Output** to **Copy to Clipboard** or leave empty (since the script
   handles clipboard via pbcopy internally)
5. Save

### Why Alfred > Typinator for This

| Aspect | Typinator | Alfred |
|--------|-----------|--------|
| Script output | Gets typed as text (fighting the model) | Goes to clipboard/output (natural fit) |
| Smart elements | Inline text-producing, not execution-oriented | Real trigger → action → output pipeline |
| Reliability | Unpredictable with non-text outputs | Consistent — scripts run and output flows as configured |
| Debugging | Random capital letters, silent failures | Clear stdout/stderr capture |

### Silent Script for Alfred

If the script (`scripts/clip2md.py`) prints the Markdown to stdout, pipe it through
`pbcopy` in the Alfred Run Script action:

```bash
/path/to/scripts/clip2md.py | pbcopy
```

Or use the pre-built silent version (`scripts/clip2md_silent.sh`) which writes to
clipboard internally and produces no stdout:

```bash
/path/to/scripts/clip2md_silent.sh
```

## Shortcuts.app Approach (Recommended — Easiest Setup)

No scripts or html2text needed. Shortcuts has a built-in **"Make Markdown from Rich Text"** action that converts links to `[text](url)`.

### Steps

1. Open **Shortcuts.app** → **+** → name it "Copy Links as Markdown"
2. Add these three actions:
   - **Action 1:** `Get Clipboard`
   - **Action 2:** `Make Markdown from Rich Text` (built into macOS — no install needed)
   - **Action 3:** `Copy to Clipboard`
3. Click the **info icon (ⓘ)** on the shortcut
4. Toggle **"Use as Quick Action"** ON
5. Check **"Services Menu"** (and optionally **"Finder"**)

### macOS 15 (Sequoia) UI Note

On macOS 15+, the Quick Action configuration is simplified — there are **no dropdowns** for "Find" or "In". You just toggle "Use as Quick Action" and check "Services Menu". It will automatically show up when text is selected in any application. Do NOT look for dropdowns — they were removed in Sequoia.

### Usage

Select text with links → right-click → **Services → Copy Links as Markdown** → paste (Cmd+V).

### Why Shortcuts > Typinator for This

- No scripts, no html2text install, no quoting hell
- Works reliably every time (not subject to Typinator's text-expansion model)
- Quick Actions appear in every app's Services menu
- Can also assign a keyboard shortcut in System Settings → Keyboard → Keyboard Shortcuts → Services → Text → Copy Links as Markdown

## Pitfalls

- **pbpaste -Prefer rtf is unreliable** — silently falls back to plain text,
  dropping all link data. Always prefer NSPasteboard HTML access (via AppleScript-
  ObJC / `scripts/clip2md.py`) over the RTF pipeline.
- **html2text not on PATH** — when called from Typinator/AppleScript/launchd, use
  the full path: `/Library/Developer/CommandLineTools/usr/bin/python3` or
  `python3 -m html2text`. If installed via `pip3 install html2text`, the binary
  may end up at `~/Library/Python/3.9/bin/html2text` which is not on $PATH by
  default. Verify with `python3 -m html2text --help`.
- **Line wrapping** — `body_width=78` (the default) wraps Markdown at column 78,
  which corrupts inline links. Always set `body_width=0` or `--body-width=0`.
- **html2text doesn't handle all HTML** — complex nested tables or inline styles
  may produce odd output. For simple link extraction it's rock-solid.
- **Typinator types script stdout as text** — when using HTML expansion type +
  script smart element, any stdout output from the script is typed out as plain
  text. The script must be **silent** (use `pbcopy` internally, produce no stdout).
  Use `scripts/clip2md.py` (silent by default) for this case.
- **No "Paste after expansion" for AppleScript actions** — there is NO such setting
  for AppleScript actions. The checkbox only exists for text snippets. AppleScript
  actions run silently; nothing is auto-pasted.
- **html2text strips newlines** — `single_line_break=False` and `body_width=0`
  together give the best results for block text.
- **clipboard info for debugging** — run `osascript -e 'clipboard info'` to see
  what data types the pasteboard holds. `«class HTML»` means rich HTML with links
  is available; plain `«class utf8»` / `string` means only plain text.
- **Permission issues on macOS 15+** — Typinator needs **Accessibility** permission
  (System Settings → Privacy & Security → Accessibility) to run AppleScript actions.
  Without it, `do shell script` fails silently.
- **Manually crafted .workflow bundles may not register** — creating a Service by manually
  writing `Info.plist` and `document.wflow` files in `~/Library/Services/` often fails to
  register properly even after `pbs -flush`. The workflow may not appear in the Services
  list, or `automator -i` will report "Please make sure the workflow has enabled actions."
  **Always prefer creating Quick Actions via Shortcuts.app or via the Automator GUI**
  (Automator.app → New → Quick Action) — programmatic creation is unreliable on macOS 15+.
- **Typinator "random capitals" / unpredictable output** — When Typinator is configured
  with an AppleScript smart element inside a text snippet, the script's return value
  becomes output text. If the AppleScript encounters an error mid-execution, it can
  produce partial, garbled, or all-caps text (AppleScript error text). This makes
  clipboard automation via Typinator unreliable. **Shortcuts or Alfred are more reliable
  alternatives for clipboard transformation workflows.**
- **Services don't appear until enabled** — even after `pbs -flush`, the service won't show in the right-click menu until you check the box at System Settings → Keyboard → Keyboard Shortcuts → Services → Text → [service name].
  Keyboard → Keyboard Shortcuts → Services → Text → [service name].
- **Logout/login may be required** — some macOS versions don't pick up new Services
  until you log out and back in (or reboot). If `pbs -flush` didn't work, try logging
  out.
- **Overlapping skills** — `clipboard-to-markdown-links` is a sub-skill that covers
  the same territory. If you find missing detail there first, check the umbrella
  `macos-clipboard-automation` skill for the fuller treatment.

## Verification

```bash
# Test with sample HTML (direct html2text)
echo '<p>Visit <a href="https://example.com">Example</a></p>' | python3 -m html2text --body-width=0
# Expected: Visit [Example](https://example.com)

# Test the bundled script
python3 /path/to/scripts/clip2md.py
# (expects actual rich text on clipboard to test)
```

## Support Files

| File | Description |
|------|-------------|
| `scripts/clip2md.py` | Main converter — Python 3 script using NSPasteboard + html2text. Silent by default (writes to clipboard via pbcopy). Pass `--stdout` for pipe mode. |
| `scripts/clip2md.sh` | Shell wrapper — passes args through to clip2md.py. Use in Typinator/launchd. |
| `references/html-pasteboard-access.md` | Deep reference on macOS pasteboard formats, NSPasteboard API, debugging |

## Related

- `textutil` man page: handles RTF, RTFD, HTML, DOC, DOCX, ODB, WEBARCHIVE
- `pbpaste` / `pbcopy`: macOS clipboard CLI tools
- html2text PyPI: https://pypi.org/project/html2text/