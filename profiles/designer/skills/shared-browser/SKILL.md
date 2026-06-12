---
name: shared-browser
description: Attach to the shared X-logged-in headless Chrome running on z9t-hub instead of opening a local browser. Use whenever any task needs a logged-in browser session (X/Twitter, Reddit auth-walled pages, anything where a fresh browser would hit a login wall or anti-bot challenge). Don't open a local browser if this skill is available.
---

# Shared headless Chrome on z9t-hub

A persistent headless Chrome runs on **z9t-hub** with the Chrome DevTools Protocol exposed on `127.0.0.1:9222`. The browser is logged into X (@MikeWatson01) and uses a spoofed UA so anti-bot challenges (Cloudflare, Reddit "prove your humanity", etc.) don't trigger.

When you need a real browser session (especially logged-in or anti-bot-gated), **attach to this shared one** instead of running `playwright-cli open` locally.

## Attach (one session)

Open an SSH tunnel from this peer to z9t-hub, then attach:

```bash
ssh -fN -L 9222:127.0.0.1:9222 z9t-hub@10.0.0.17
playwright-cli attach --cdp=http://127.0.0.1:9222
```

Now drive normally — `goto`, `eval`, `snapshot`, `click`, etc. — these all run against the shared browser.

## Detach (always do this when done)

```bash
playwright-cli detach
pkill -f 'ssh -fN.*9222:127.0.0.1:9222'
```

## Rules

- **NEVER run `playwright-cli close`.** That terminates the shared Chrome process. Use `detach`.
- **Don't navigate away from a page the user is using** without checking first. The browser is shared.
- If the tunnel can't connect, the chrome-cdp service on z9t-hub may be down. Check with: `ssh z9t-hub@10.0.0.17 systemctl --user status chrome-cdp`.
- Authentication state lives in the persistent profile on z9t-hub. Don't re-login if you find yourself logged out — restart the chrome-cdp service or report to the user.

## Why use this instead of a local browser

- **X session is already valid** — you can read followers/following lists, view full tweets, interact as @MikeWatson01.
- **UA spoofed to real Chrome 147** — Reddit, Cloudflare-protected sites won't gate you behind a "verify you're human" page.
- **Persistent across attaches** — cookies, local storage, history all remain.
- **Single shared profile** — using this from multiple peers gives consistent state.
