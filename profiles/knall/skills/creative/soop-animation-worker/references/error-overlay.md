# Error Overlay Pattern

When debugging SOOP pages remotely (SSH session, no browser console access), embed a transparent error overlay that becomes visible on JS failures.

## CSS

```css
#error-overlay {
  display: block;
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  background: var(--fg);
  color: var(--bg);
  padding: 12px 16px;
  font-size: 14px;
  z-index: 999;
  max-height: 40vh;
  overflow: auto;
  white-space: pre-wrap;
  word-break: break-all;
  opacity: 0;              /* invisible by default */
}
#error-overlay.visible {
  opacity: 1;              /* appears on error */
}
```

## HTML

```html
<div id="error-overlay"></div>
```

## JS

```js
run().catch(e => {
  console.error(e);
  const overlay = document.getElementById('error-overlay');
  overlay.classList.add('visible');
  overlay.textContent = 'ERROR: ' + (e && e.stack ? e.stack : String(e));
  // Show fallback content
  setCentred(true);
  stage.innerHTML = '';
  stage.appendChild(taglineStamp('soop.work'));
});
```

The overlay is transparent during normal operation. If a JS error fires, it turns into a solid yellow bar at the bottom of the page with the full stack trace — no need for DevTools.
