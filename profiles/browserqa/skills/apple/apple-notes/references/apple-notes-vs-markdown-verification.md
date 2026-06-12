# Verifying Apple Notes integrations versus local markdown fallbacks

Use this when testing code that claims to create/update Apple Notes while also writing local markdown or JSON state.

## Pitfall

A local markdown file is not evidence that Apple Notes was created. A successful endpoint response is also not enough if Apple Notes failures are nested under a subfield such as `appleNote.ok` while the top-level response remains `ok: true`.

## Verification protocol

1. Identify all persistence targets separately:
   - markdown/state files
   - AppleScript files or osascript subprocess
   - actual Notes.app account/folder/note
2. Check timestamps and state fields to distinguish phases:
   - markdown-only writes
   - Apple Notes attempted but failed
   - Apple Notes succeeded
3. Inspect response shape for nested failures. Treat top-level success with `appleNote.ok: false` as partial, not pass.
4. Verify actual Notes.app contents read-only with AppleScript, rather than trusting markdown/state:

```applescript
tell application "Notes"
  set collectedLines to {}
  repeat with a in accounts
    set end of collectedLines to "account=" & (name of a as text)
    repeat with f in folders of a
      if (name of f as text) contains "SwarmDeck" then
        set end of collectedLines to "folder=" & (name of f as text)
        repeat with n in notes of f
          set end of collectedLines to "note=" & (name of n as text)
        end repeat
      end if
    end repeat
  end repeat
  return collectedLines
end tell
```

5. If the implementation assumes an iCloud Notes account, test fallback behavior for the first available Notes account or fail clearly.

## Reporting language

Say:

- "Markdown/state was written; Apple Notes was not attempted."
- "Apple Notes was attempted and failed; top-level endpoint still returned success."
- "Actual Notes.app contains folder X and note Y."

Do not say:

- "creates Apple Notes" based only on a markdown file
- "not just markdown" without showing actual Notes.app evidence

## Session detail

In the task-board investigation, runtime files showed slots 3/4 were markdown-only, slot 9 attempted Apple Notes but failed because the expected Notes account was unavailable, and slots 10/11 later succeeded. The important lesson is to show the exact artifact from the relevant time window, not merely the final state.
