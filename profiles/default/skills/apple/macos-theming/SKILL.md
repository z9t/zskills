---
name: macos-theming
description: |
  Set cohesive macOS desktop wallpaper and iTerm2 color presets programmatically.
  Pick a palette, download or generate a wallpaper, create a matching .itermcolors
  file, apply both, and restart iTerm2. Load when asked to change the desktop
  appearance, wallpaper, terminal colors, or create a cohesive dark/light theme.
version: 1.0.0
platforms: [macos]
metadata:
  hermes:
    tags: [macos, theming, wallpaper, iterm2, desktop, colors]
    category: apple
    related_skills: [macos-computer-use]
---

# macOS Theming — Wallpaper + iTerm2 Colors

Cohesive theme application: pick a palette, download/set a complementary
wallpaper, create + import a matching iTerm2 color preset, and verify.

## Workflow

### 1. Pick a palette

Choose a named palette with personality. Good reference points:
- Tokyo Night (deep navy, teal, periwinkle)
- Dracula (purple, pink, cyan on dark)
- Nord (cool blue-grays, frosty accents)
- Catppuccin Mocha (muted warm pastels on dark)

Define the 16 ANSI colors + Background, Foreground, Cursor, Selection,
Badge, Tab, Bold, Link, Cursor Guide, Cursor Text, Selected Text.

### 2. Wallpaper

Download a high-res image matching the palette mood. Prefer 4K+ (3840×…).
Sources: Unsplash direct URLs (`images.unsplash.com/photo-<ID>?w=3840&q=90`),
Pexels, or generate via image tools. Save to `~/Pictures/wallpapers/<name>-4k.jpg`.

### 3. Set wallpaper

```bash
osascript -e 'tell application "Finder" to set desktop picture to POSIX file "/Users/$USER/Pictures/wallpapers/<file>.jpg"'
```

Verify:
```bash
osascript -e 'tell application "Finder" to get POSIX path of (desktop picture as alias)'
```

### 4. Create .itermcolors file

An `.itermcolors` file is an Apple XML plist. Use the format documented in
`references/itermcolors-format.md`. Each color key has `Color Space` (string:
"sRGB") and `Red/Green/Blue Component` (real: 0.0–1.0). Some keys also take
optional `Alpha Component`.

Write the file to `~/Pictures/wallpapers/<Theme Name>.itermcolors`.

### 5. Import the preset — CRITICAL PITFALL

**DO NOT use `defaults import`.** It does not correctly merge into
iTerm2's nested `Custom Color Presets` dictionary. The command returns
success but the preset won't appear.

**Quit iTerm before writing prefs.** If iTerm is running, it may overwrite
some profile changes from its in-memory state when it quits or reopens. Close
it first (or kill `iTerm2` if a quit dialog blocks), write the plist, then
reopen iTerm.

**Correct approach:** Use Python `plistlib` to read the iTerm2 prefs plist,
add the preset to `Custom Color Presets`, and write back in binary plist
format. Binary format avoids failures when an existing profile contains
control characters that XML plist output cannot serialize:

```python
import plistlib, os

prefs_path = os.path.expanduser("~/Library/Preferences/com.googlecode.iterm2.plist")
with open(prefs_path, "rb") as f:
    prefs = plistlib.load(f)

presets = prefs.get("Custom Color Presets", {})
presets["Theme Name"] = new_preset_dict   # from your .itermcolors file
prefs["Custom Color Presets"] = presets

with open(prefs_path, "wb") as f:
    plistlib.dump(prefs, f, fmt=plistlib.FMT_BINARY)
```

Then apply the preset colors to the default profile by copying the preset
keys into each bookmark under `New Bookmarks`:

```python
preset = prefs["Custom Color Presets"]["Theme Name"]
for bookmark in prefs.get("New Bookmarks", []):
    for key, value in preset.items():
        bookmark[key] = value
```

Write prefs again after applying, also using `fmt=plistlib.FMT_BINARY`.

### 6. Font check

iTerm2 font is stored per-profile under `Normal Font` (e.g.,
`JetBrainsMono-Regular 14`). Leave unchanged unless the task asks for a
specific font/size change.

### 7. Restart iTerm2

```bash
osascript -e 'tell application "iTerm" to quit'; sleep 3
open -a iTerm
```

Note: the app is named `iTerm.app` (not iTerm2.app), bundle ID is
`com.googlecode.iterm2`.

### 8. Verify

```bash
# Wallpaper
osascript -e 'tell application "Finder" to get POSIX path of (desktop picture as alias)'

# iTerm2 presets
defaults read com.googlecode.iterm2 "Custom Color Presets" | grep -o '"[^"]*"' | head -20

# iTerm2 running
pgrep -l iTerm
```

## Pitfalls

- **`defaults import` silently fails for nested dicts.** Always use
  `plistlib` for iTerm2 color presets. The `defaults` CLI only imports
  top-level keys correctly.
- **App name mismatch.** The app is `/Applications/iTerm.app` but the
  process is `iTerm2`. For `osascript` use `tell application "iTerm"`,
  for `pgrep`/`ps` use `iTerm2`.
- **iTerm2 may show a "close sessions" dialog on quit.** The `osascript quit`
  might return "User cancelled" if sessions are running. Retry or use
  `killall iTerm2` as fallback, then `open -a iTerm`.
- **Color preset keys must match iTerm2's expected names exactly.**
  See `references/itermcolors-format.md` for the full key list.
