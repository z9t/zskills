# Menu Mirror Pattern — Verifying Menu Bar Icons

When building macOS menu bar apps, the menu bar icon and popover are only visible
when the app is running. The **menu-mirror** pattern solves this: run the app in
debug mode to render the popover in a regular window and capture a PNG.

## How It Works

The AppDelegate checks for `APP_DEBUG_MENU_WINDOW=1` on launch, opens the menu
content in a regular NSWindow, renders it, takes a PNG screenshot after a delay,
saves to `APP_DEBUG_MENU_SNAPSHOT`, then quits.

## Build Script Integration

```bash
MIRROR_SNAPSHOT="$DIST_DIR/${APP_NAME}-menu-mirror.png"

mirror)
    mkdir -p "$(dirname "$MIRROR_SNAPSHOT")"
    APP_DEBUG_MENU_WINDOW=1 \
      APP_DEBUG_MENU_SNAPSHOT="$MIRROR_SNAPSHOT" \
      APP_DEBUG_MENU_SNAPSHOT_DELAY="2" \
      "$APP_BINARY"
    test -s "$MIRROR_SNAPSHOT"
    printf '%s\n' "$MIRROR_SNAPSHOT"
    ;;
```

Usage: `./script/build_and_run.sh mirror` → `dist/AppName-menu-mirror.png`

## When To Use

- After changing menu bar icon code — verify the icon renders correctly
- After changing popover layout — verify the dropdown visually
- Before claiming "the menu bar is done" — produce a mirror
- During icon iteration — run mirror after each change

## Reference Implementations

- SOOPBar: `script/build_and_run.sh mirror` (line 155-163)
- DNSDish: AppDelegate has debug window code but build script missing mirror command
