#!/usr/bin/env python3
"""clip2md - Convert rich clipboard content to Markdown.

Reads the macOS pasteboard, extracts links from rich text,
and writes Markdown-formatted text back to the clipboard (silent mode).

Strategy priority:
1. HTML from NSPasteboard (best — preserves all <a href> tags)
2. RTF via textutil (fallback)
3. Plain text (last resort — links already stripped)

Usage:
    clip2md.py              # reads clipboard, writes Markdown back via pbcopy
    clip2md.py --stdout     # print Markdown to stdout instead (for piping)

Dependencies: pip3 install html2text
"""

import subprocess
import sys

try:
    import html2text
except ImportError:
    print("ERROR: html2text not installed. Run: pip3 install html2text", file=sys.stderr)
    sys.exit(1)


def get_clipboard_html():
    """Get HTML from macOS pasteboard using AppleScript + NSData (most reliable)."""
    script = '''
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
return ""
'''
    result = subprocess.run(['osascript', '-l', 'AppleScript', '-e', script],
                          capture_output=True, text=True, timeout=5)
    if result.returncode == 0 and result.stdout.strip():
        return result.stdout.strip()
    return None


def get_clipboard_rtf_as_html():
    """Get RTF from pasteboard and convert to HTML via textutil (fallback)."""
    rtf = subprocess.run(['pbpaste', '-Prefer', 'rtf'],
                        capture_output=True, text=True, timeout=5)
    if not rtf.stdout.strip():
        return None
    html = subprocess.run(
        ['textutil', '-stdin', '-format', 'rtf', '-convert', 'html', '-stdout'],
        input=rtf.stdout,
        capture_output=True, text=True, timeout=5
    )
    if html.returncode == 0 and html.stdout.strip():
        return html.stdout.strip()
    return None


def html_to_markdown(html):
    """Convert HTML to Markdown, preserving links as [text](url)."""
    h = html2text.HTML2Text()
    h.body_width = 0          # prevent line-wrapping that breaks inline links
    h.ignore_images = True    # skip <img> tags
    h.ignore_emphasis = False # preserve bold/italic
    h.ignore_links = False    # CRITICAL: keep <a> tags as [text](url)
    h.protect_links = False   # don't add extra brackets
    h.unicode_snob = True     # use Unicode chars
    return h.handle(html).strip()


def main():
    # Strategy 1: HTML directly from pasteboard
    html = get_clipboard_html()
    if html and '<a ' in html:
        md = html_to_markdown(html)
        if md:
            write_output(md)
            return

    # Strategy 2: RTF -> HTML -> Markdown
    html = get_clipboard_rtf_as_html()
    if html:
        md = html_to_markdown(html)
        if md:
            write_output(md)
            return

    # Strategy 3: plain text fallback
    text = subprocess.run(['pbpaste'], capture_output=True, text=True, timeout=5).stdout.strip()
    if text:
        write_output(text)


def write_output(text):
    """Write output — default to clipboard (pbcopy), use --stdout for pipe."""
    if '--stdout' in sys.argv:
        print(text)
    else:
        # Silent mode: write directly to clipboard, no stdout
        subprocess.run(['pbcopy'], input=text, text=True)


if __name__ == '__main__':
    main()
