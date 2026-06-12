---
name: a-eyes
description: Use when working with the current a-eyes visual feedback API in $A_EYES_REPO, including visual/video evidence, motion observations, full-page captures, workbench proof bundles, AMB packets, keyframe strips, and compare runs.
---

# a-eyes

> **Setup:** Set `A_EYES_REPO` to your local a-eyes checkout path, e.g. `export A_EYES_REPO=~/Documents/Code/a-eyes`

Use the current `a-eyes` repo for visual feedback when building or reviewing web interfaces with motion, animation, hover states, transitions, long pages, or proof packets.

## Anchors

Current repo:

```sh
$A_EYES_REPO
```

Default local service:

```text
http://127.0.0.1:8790
```

Tailnet dev endpoint:

```text
http://local.a-eyes.dev:8790
```

The API key lives at `logs/a-eyes-dev.key`. Never print the key in reports, logs, or handoffs.

## Start Or Check

From the repo:

```sh
cd $A_EYES_REPO
npm run check
```

Check whether the service is running:

```sh
curl -s http://127.0.0.1:8790/health
```

Expected healthy service shape:

```json
{ "ok": true, "service": "a-eyes", "port": 8790, "auth": "key" }
```

Start or stop the detached dev service:

```sh
npm run dev:service:start
npm run dev:service:stop
```

The detached service uses `screen`, reads `logs/a-eyes-dev.key`, writes `logs/a-eyes-dev.log`, and records the pid in `logs/a-eyes-dev.pid`.

## CLI Environment

For local captures, the default `A_EYES_URL` can be omitted because the CLIs default to `http://127.0.0.1:8790`.

For tailnet dev:

```sh
export A_EYES_URL=http://local.a-eyes.dev:8790
export A_EYES_KEY="$(cat logs/a-eyes-dev.key)"
```

If DNS has not cut over, keep the public host header while connecting to the tailnet IP:

```sh
export A_EYES_RESOLVE_IP=100.109.171.109
```

Do not echo `A_EYES_KEY`.

## Capture Flows

Observe motion:

```sh
npm run observe -- <preview-url> 2400 8
```

Report the JSON fields `summary.motionPresent`, `summary.averageChangedPixelRatio`, `summary.peakChangedPixelRatio`, `observeJson`, `motionPacket`, `keyframeStrip`, `manifest`, `manifestPath`, and `runDir`.

Capture a long page:

```sh
npm run full-page -- <preview-url> 1280 900
```

Report `page.scrollHeight`, `fullPage`, `viewport`, `fullPageJson`, `manifest`, `manifestPath`, and `runDir`.

Capture a workbench proof bundle:

```sh
npm run workbench-capture -- <preview-url> --label Home --route-id home
```

Use this when a packet or workbench needs desktop, phone, full-page, keyframe strip, motion packet, and one local-file-first manifest.

Compare variants:

```sh
npm run compare -- <preview-url-a> <preview-url-b> <preview-url-c>
```

Compare ranks by detected motion only. It is not a design-quality score.

Decode AMB for human debugging:

```sh
npm run decode-amb -- <path-to-motion.amb>
```

## Output Rules

Captures write under:

```sh
$A_EYES_REPO/a-eyes-runs/
```

Every observe, full-page, workbench, and compare run should have a `manifest.json`. Treat the manifest as the local proof object; it records route, viewport, timestamps, local artifact paths, HTTP routes, and explicit `present`, `missing`, or `stale` artifact states.

When handing evidence to another agent, prefer:

- `manifest.json` for provenance
- `observe.json` for human-readable motion summary
- `keyframe-strip.png` for image-capable agents
- `motion.amb` for compact machine handoff
- `full-page.png` when layout below the fold matters

## Legacy Name Notes

Old animation-capture notes may refer to a previous prototype. For current work, say `a-eyes` and use `$A_EYES_REPO`. Do not use `/Users/max/...`, `http://127.0.0.1:8766/`, `/trigger`, `handoff.md`, or `out/latest` unless the user explicitly asks for the archived prototype. On this Mac, port `8766` may belong to another service.

For Cloudflare Browser Run / Browser Rendering sessions, use the separate `browser-run-pidge` skill. This skill is for the current local `a-eyes` capture service and its CLIs.
