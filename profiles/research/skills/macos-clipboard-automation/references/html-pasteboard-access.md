# HTML Pasteboard Access on macOS

When a user copies rich text from a browser or Notes, the macOS pasteboard contains
multiple representations. The most reliable way to get hyperlinks is accessing the
**HTML representation** directly via NSPasteboard, not the RTF -> textutil pipeline.

## Why pbpaste -Prefer rtf fails

`pbpaste -Prefer rtf` doesn't always return the RTF data correctly — it can silently
fall back to plain text (stripping all links). This is especially common when copying
from Safari/Chrome where the clipboard has both HTML and RTF but pbpaste grabs the
wrong one.

## NSPasteboard HTML approach (reliable)

Use AppleScript-ObjC to access NSPasteboard directly:

```applescript
use framework "AppKit"
use scripting additions

set pb to current application's NSPasteboard's generalPasteboard()
set htmlType to current application's NSPasteboardTypeHTML

set rawData to pb's dataForType:htmlType
if rawData is not missing value then
    set htmlString to current application's NSString's alloc()'s initWithData:rawData encoding:(current application's NSUTF8StringEncoding)
    if htmlString is not missing value and htmlString as string is not "" then
        return htmlString as string
    end if
end if
```

## Checking clipboard formats (debugging)

```bash
osascript -e 'clipboard info'
```

If `«class HTML»` appears in the output, HTML with intact `<a>` tags is available.
If only `«class utf8»` / `string` / `Unicode text` appear, only plain text is on the
pasteboard — the source app isn't providing rich text.

## Strategy priority

1. **HTML from NSPasteboard** (best — preserves all `<a href>` tags)
2. **RTF via textutil** (fallback — use `pbpaste -Prefer rtf` | `textutil -convert html`)
3. **Plain text** (last resort — links are already stripped)
