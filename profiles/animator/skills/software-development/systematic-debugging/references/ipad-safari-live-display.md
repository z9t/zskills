# iPad Safari live-display viewport quirks

Session-derived reference for browser/device UI debugging.

## Symptom pattern

A fullscreen/live-display web page works in a desktop browser, but on iPad Safari:

- a `Fullscreen` button appears to do nothing;
- a `Hide browser bar` button appears to do nothing;
- browser tabs/address bar consume too much visible area;
- the user can sometimes collapse the chrome manually by scrolling slightly.

## Durable lesson

This is often not a JavaScript event-wiring failure. iPad/iPhone Safari may refuse arbitrary page fullscreen and may ignore programmatic scroll/address-bar hiding. A desktop browser test can therefore be misleading.

## Better fallback pattern

For live dashboards, controller companions, camera-aligned displays, and iPad fullscreen-ish screens:

1. Keep the main display visually one-screen and aligned.
2. Add real extra scroll room to the document so Safari has something to scroll.
3. Make the live display `position: sticky; top: 0;` so a slight manual scroll collapses Safari chrome without sliding the display out of alignment.
4. Keep buttons as convenience controls only; do not rely on them as the sole path.
5. If fullscreen is blocked, show a short in-page hint rather than silently failing.
6. Only suggest PWA/Add to Home Screen as an optional fallback when the user wants true fullscreen; if they prefer Safari, adapt to Safari first.

## Minimal CSS shape

```css
body {
  overflow-x: hidden;
  overflow-y: auto;
  overscroll-behavior: none;
}
.live-shell {
  position: sticky;
  top: 0;
  height: 100dvh;
}
.browser-chrome-spacer {
  height: 96px;
  pointer-events: none;
}
```

Place the spacer after the sticky live shell. The page can now scroll a little, while the live shell remains pinned.

## Minimal JS convenience

```js
async function enterFullscreen() {
  try {
    if (!document.fullscreenElement && document.documentElement.requestFullscreen) {
      await document.documentElement.requestFullscreen({ navigationUI: 'hide' });
      return;
    }
  } catch (_) {}
  hideBrowserChrome();
}

function hideBrowserChrome() {
  const nudge = () => window.scrollTo({ top: 96, behavior: 'smooth' });
  requestAnimationFrame(nudge);
  setTimeout(nudge, 80);
  setTimeout(nudge, 320);
}
```

Still tell the user that a real slight upward swipe may be necessary on iPad Safari.
