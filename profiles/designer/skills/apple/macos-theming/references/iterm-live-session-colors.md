# Applying iTerm2 colors to live sessions

When iTerm2 has active sessions, `tell application "iTerm" to quit` may return
`User cancelled` because the app prompts before closing shells. Do not use
`killall iTerm2` for cosmetic theme changes unless the user explicitly permits
killing active terminal sessions. Instead, update the preferences plist for
future sessions and apply colors to existing sessions with AppleScript.

## Pattern

1. Convert each `.itermcolors` component from 0.0–1.0 to AppleScript RGB's
   16-bit integer range: `round(component * 65535)`.
2. Loop over every window/tab/session and set color properties directly.
3. Verify by reading a color from each session with a small tolerance; iTerm may
   round values by 1.

## Example

```applescript
tell application "iTerm"
  repeat with w in windows
    repeat with t in tabs of w
      repeat with s in sessions of t
        try
          set background color of s to {2827, 4112, 8224}
          set foreground color of s to {55255, 57825, 65535}
          set cursor color of s to {17219, 54998, 51657}
          set cursor text color of s to {2827, 4112, 8224}
          set selection color of s to {10794, 6168, 18247}
          set selected text color of s to {62708, 63479, 65535}

          set ANSI black color of s to {5397, 6682, 10023}
          set ANSI red color of s to {65535, 32382, 46517}
          set ANSI green color of s to {17219, 54998, 51657}
          set ANSI yellow color of s to {65535, 54741, 32896}
          set ANSI blue color of s to {31354, 40092, 65535}
          set ANSI magenta color of s to {46260, 36572, 64764}
          set ANSI cyan color of s to {33410, 59110, 65535}
          set ANSI white color of s to {55255, 57825, 65535}

          set ANSI bright black color of s to {20303, 22359, 28784}
          set ANSI bright red color of s to {65535, 40349, 52171}
          set ANSI bright green color of s to {28270, 62451, 59624}
          set ANSI bright yellow color of s to {65535, 59110, 43176}
          set ANSI bright blue color of s to {40092, 46774, 65535}
          set ANSI bright magenta color of s to {51657, 43176, 65535}
          set ANSI bright cyan color of s to {42919, 62451, 65535}
          set ANSI bright white color of s to {62708, 63479, 65535}
        end try
      end repeat
    end repeat
  end repeat
end tell
```

## Verification sketch

```applescript
tell application "iTerm"
  set n to 0
  set ok to 0
  repeat with w in windows
    repeat with t in tabs of w
      repeat with s in sessions of t
        set n to n + 1
        try
          set c to background color of s
          if (item 1 of c) is greater than 2800 and (item 1 of c) is less than 2850 and ¬
             (item 2 of c) is greater than 4090 and (item 2 of c) is less than 4130 and ¬
             (item 3 of c) is greater than 8200 and (item 3 of c) is less than 8250 then ¬
             set ok to ok + 1
        end try
      end repeat
    end repeat
  end repeat
  return {ok, n}
end tell
```

## Notes

- Setting `color preset of s` to a preset name may not reliably report back as
  the preset name after direct profile/preset updates. Direct color properties
  are more reliable for immediate visible changes.
- iTerm rounds 16-bit RGB values slightly; verify with tolerance, not exact
  equality.
- This is a live-session complement to the durable plist update, not a
  replacement for updating `Custom Color Presets` and `New Bookmarks`.
