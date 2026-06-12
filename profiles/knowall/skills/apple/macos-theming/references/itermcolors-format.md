# .itermcolors File Format

Apple XML plist containing an iTerm2 color preset. Import into
`~/Library/Preferences/com.googlecode.iterm2.plist` under
`Custom Color Presets` → `<Preset Name>`.

## Required Keys (all colors use sRGB Color Space)

Each color entry is a dict with:
- `Color Space` (string): `"sRGB"`
- `Red Component` (real): 0.0–1.0
- `Green Component` (real): 0.0–1.0
- `Blue Component` (real): 0.0–1.0
- Optional: `Alpha Component` (real): 0.0–1.0

### ANSI Colors (0–15)

| Key             | Role                      |
|-----------------|---------------------------|
| Ansi 0 Color    | Black                     |
| Ansi 1 Color    | Red                       |
| Ansi 2 Color    | Green                     |
| Ansi 3 Color    | Yellow                    |
| Ansi 4 Color    | Blue                      |
| Ansi 5 Color    | Magenta                   |
| Ansi 6 Color    | Cyan                      |
| Ansi 7 Color    | White                     |
| Ansi 8 Color    | Bright Black              |
| Ansi 9 Color    | Bright Red                |
| Ansi 10 Color   | Bright Green              |
| Ansi 11 Color   | Bright Yellow             |
| Ansi 12 Color   | Bright Blue               |
| Ansi 13 Color   | Bright Magenta            |
| Ansi 14 Color   | Bright Cyan               |
| Ansi 15 Color   | Bright White              |

### UI Colors

| Key                  | Role                        | Notes                        |
|----------------------|-----------------------------|------------------------------|
| Background Color     | Terminal background         |                              |
| Foreground Color     | Default text color          |                              |
| Bold Color           | Bold text color             |                              |
| Cursor Color         | Cursor block/line/underline |                              |
| Cursor Text Color    | Text under cursor           |                              |
| Cursor Guide Color   | Vertical cursor guide line  | Usually includes Alpha       |
| Selection Color      | Selected text background    |                              |
| Selected Text Color  | Selected text foreground    |                              |
| Link Color           | Clickable URLs              |                              |
| Badge Color          | Session badge indicator     |                              |
| Tab Color            | Tab bar background          |                              |

## Example (Tokyo Night / Abyss Tide palette)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Ansi 0 Color</key>
    <dict>
        <key>Color Space</key><string>sRGB</string>
        <key>Red Component</key><real>0.06666666666666667</real>
        <key>Green Component</key><real>0.07058823529411765</real>
        <key>Blue Component</key><real>0.11372549019607843</real>
    </dict>
    <!-- ... remaining ANSI colors 1-15 ... -->
    <key>Background Color</key>
    <dict>
        <key>Color Space</key><string>sRGB</string>
        <key>Red Component</key><real>0.0392156862745098</real>
        <key>Green Component</key><real>0.047058823529411764</real>
        <key>Blue Component</key><real>0.08235294117647059</real>
    </dict>
    <!-- ... remaining UI colors ... -->
</dict>
</plist>
```

## RGB to plist real conversion

Divide hex channel (0–255) by 255 to get the real value. Python:

```python
def hex_to_real(hex_color):
    """#0A0C15 -> (0.0392..., 0.0470..., 0.0823...)"""
    r = int(hex_color[1:3], 16) / 255
    g = int(hex_color[3:5], 16) / 255
    b = int(hex_color[5:7], 16) / 255
    return r, g, b
```

For plist, use high precision (15+ decimal places) to avoid color banding.
