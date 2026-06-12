# osascript / JXA debugging notes
## Session: 2026-05-19 — browser-tabs focus fix

---

## The Problem

`focus-tab.js` (JXA, JavaScript for Automation) was returning empty stdout
with error `-1700: Can't convert types` when attempting to set
`win.currentTab = tab`.

```javascript
// BROKEN — raises -1700 in osascript -l JavaScript
win.currentTab = tab;
```

This error means JXA's OSA bridge cannot coerce a tab reference to the
`currentTab` property type. Different from a type mismatch — it's a
**bridge limitation**: JXA cannot emit the right OSA coercion opcode for
this property assignment.

---

## What was tried (systematic debugging)

1. **Direct AppleScript** — worked immediately:
   ```
   set current tab of w to tab 5 of w
   ```
   No `-l JavaScript` needed.

2. **JXA with integer index** — also broken:
   ```javascript
   // BROKEN
   win.currentTab = win.tabs[4];
   ```

3. **JXA trying to get tab reference first** — also broken:
   ```javascript
   var tab = win.tabs[4];
   win.currentTab = tab;  // -1700
   ```

4. **Pure AppleScript focus** — the fix:
   ```bash
   osascript -e 'tell application "Safari"
       set w to window 1
       set current tab of w to tab 5 of w
   end tell'
   ```
   ✓ Zero focus steal, zero app activation, works perfectly.

---

## The Rule

**When automating browser tab focus silently from shell scripts:**
- Use **pure AppleScript via `-e`** (not `-l JavaScript`)
- No `app.activate()`, no `visible` toggling
- This pattern works reliably for Safari, Chrome, Brave, and likely others

**When listing/searching tabs (read-only):**
- JXA via `osascript -l JavaScript -e "$(cat <<JSEOF ... JSEOF)"` works fine
- The mutation problem is specific to `currentTab =` assignment in JXA

---

## Reference
- [AppleScript `current tab`](https://developer.apple.com/library/archive/documentation/applescript/conceptual/applescriptlangguide/reference/ASLR_cmds_ref.html) — standard property
- [OSAX `tab` class in Safari](https://developer.apple.com/documentation/applescript/safari/safari_elements) — inherits from `browser tab`