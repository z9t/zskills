---
name: full-page-screenshot
description: Use when the user needs fast full-page webpage screenshots, either as a standalone Playwright capture or through the a-eyes /v1/full-page service contract.
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [screenshots, playwright, full-page, browser-qa, a-eyes]
    related_skills: [dogfood, macos-computer-use]
---

# Fast Full-Page Screenshot Capture

## Overview

Use this skill to capture full-page webpage images quickly while keeping file size low. There are two supported modes:

1. **Standalone mode** — run a self-contained Playwright script from any repo or temp directory. Best when a-eyes is not running or the target project only needs an image file.
2. **a-eyes mode** — call the a-eyes `POST /v1/full-page` API or `npm run full-page` wrapper. Best when consumers need provenance, manifests, workbench compatibility, animation flags, or integration with Whiffler, RizzFizz/FizzRizz, and 200ok.

Default recommendation: JPEG at quality 78-82, `deviceScaleFactor: 1` for fastest/smallest, `deviceScaleFactor: 2` for hi-res review. Use PNG only when lossless pixel inspection matters.

## When to Use

Use when:

- The user says “full page screenshot”, “long page screenshot”, “capture the whole webpage”, or “page image”.
- A browser QA report needs evidence beyond the visible viewport.
- Whiffler, RizzFizz/FizzRizz, 200ok, or a visual workbench needs a compact page artifact.
- You need to cheaply flag whether a page likely has animation for a later motion pass.

Do not use when:

- The user means a native desktop fullscreen screenshot. Use macOS/computer-use screenshot flows instead.
- The target requires login, secrets, payments, or permission prompts. Stop and ask the user.
- You need a multi-frame animation packet. Use a-eyes `observe` / AMB motion capture instead.

## Output Contract

For interoperability, preserve these fields when possible:

```json
{
  "ok": true,
  "url": "https://example.com/",
  "page": {
    "title": "...",
    "finalUrl": "...",
    "viewportWidth": 1280,
    "viewportHeight": 900,
    "devicePixelRatio": 2,
    "scrollWidth": 1280,
    "scrollHeight": 4200
  },
  "screenshot": {
    "path": "/absolute/path/full-page.jpg",
    "format": "jpeg",
    "quality": 82,
    "deviceScaleFactor": 2,
    "mediaType": "image/jpeg"
  },
  "animation": {
    "likelyAnimated": false,
    "cssAnimations": 0,
    "videoPlaying": 0,
    "animatedImages": 0,
    "marquee": 0
  },
  "elapsedMs": 250
}
```

## Standalone Mode

Use this when you need a single image quickly without starting a-eyes.

The skill includes a reusable helper at `scripts/full-page-shot.mjs`. Copy it to `/tmp` or run it from the skill directory. It supports both fully headless capture and a "pop a browser and off you go" manual mode.

### Popup/manual browser mode

Use this when a human or agent needs to see the page, click around, accept non-secret UI, switch routes, or wait for an app state before taking the full-page capture.

```sh
node scripts/full-page-shot.mjs 'http://127.0.0.1:8781/' \
  --headed \
  --manual \
  --out /tmp/full-page.jpg \
  --quality 82 \
  --dpr 2
```

Behavior:

1. Opens a visible Chromium window.
2. Navigates to the URL.
3. Lets you interact with the browser.
4. Captures the full scrollable page when you press Enter in the terminal.
5. Writes `/tmp/full-page.jpg` plus `/tmp/full-page.json` metadata.

Optional:

```sh
--keep-open
```

keeps the browser open after capture until you press Enter again.

Safety: do not type passwords, API keys, payment details, or other secrets into the popup browser. If the capture requires secrets or permission prompts, stop and ask the user.

### Headless one-shot script

Create a temp script and run it with Node 20+ in a directory that has Playwright installed, or use `npx playwright`/project dependencies.

```js
// /tmp/full-page-shot.mjs
import { chromium } from "playwright";
import { mkdir, writeFile } from "node:fs/promises";
import { dirname, resolve } from "node:path";

const args = parseArgs(process.argv.slice(2));
const url = args._[0];
if (!url) {
  console.error("Usage: node /tmp/full-page-shot.mjs <url> --out /tmp/full-page.jpg [--width 1280] [--height 900] [--format jpeg|png] [--quality 82] [--dpr 1|2] [--settle-ms 100]");
  process.exit(2);
}

const out = resolve(args.out || "/tmp/full-page.jpg");
const format = String(args.format || "jpeg").toLowerCase() === "png" ? "png" : "jpeg";
const quality = clamp(Number(args.quality || 82), 1, 100);
const viewport = {
  width: clamp(Number(args.width || 1280), 320, 3840),
  height: clamp(Number(args.height || 900), 240, 2160),
};
const deviceScaleFactor = clamp(Number(args.dpr || args.deviceScaleFactor || 1), 1, 3);
const settleMs = clamp(Number(args.settleMs || args["settle-ms"] || 100), 0, 10000);
const startedAt = Date.now();

await mkdir(dirname(out), { recursive: true });
const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({ viewport, deviceScaleFactor });
let pageInfo = {};
let animation = {};
try {
  await page.goto(url, { waitUntil: args.waitUntil || "domcontentloaded", timeout: Number(args.timeoutMs || 30000) });
  if (settleMs) await page.waitForTimeout(settleMs);

  pageInfo = await page.evaluate(() => {
    const de = document.documentElement;
    const body = document.body;
    const widths = [de?.clientWidth, de?.scrollWidth, de?.offsetWidth, body?.clientWidth, body?.scrollWidth, body?.offsetWidth].filter(Number.isFinite);
    const heights = [de?.clientHeight, de?.scrollHeight, de?.offsetHeight, body?.clientHeight, body?.scrollHeight, body?.offsetHeight].filter(Number.isFinite);
    return {
      title: document.title,
      finalUrl: location.href,
      viewportWidth: innerWidth,
      viewportHeight: innerHeight,
      devicePixelRatio,
      scrollWidth: Math.max(...widths),
      scrollHeight: Math.max(...heights),
    };
  });

  animation = await page.evaluate(() => {
    const cssAnimations = Array.from(document.getAnimations?.() || []).filter((item) => item.playState === "running").length;
    const videoPlaying = Array.from(document.querySelectorAll("video")).filter((video) => !video.paused && !video.ended && video.readyState > 2).length;
    const animatedImages = Array.from(document.images || []).filter((image) => /\.gif(?:$|[?#])/i.test(image.currentSrc || image.src || "")).length;
    const marquee = document.querySelectorAll("marquee").length;
    return { likelyAnimated: cssAnimations + videoPlaying + animatedImages + marquee > 0, cssAnimations, videoPlaying, animatedImages, marquee };
  });

  const options = { path: out, fullPage: true, type: format, scale: args.scale === "css" ? "css" : "device", caret: "hide" };
  if (format === "jpeg") options.quality = quality;
  if (args.disableAnimations === true || args["disable-animations"] === true) options.animations = "disabled";
  await page.screenshot(options);
} finally {
  await page.close();
  await browser.close();
}

const result = {
  ok: true,
  url,
  page: pageInfo,
  screenshot: {
    path: out,
    format,
    quality: format === "jpeg" ? quality : null,
    deviceScaleFactor,
    mediaType: format === "jpeg" ? "image/jpeg" : "image/png",
  },
  animation,
  elapsedMs: Date.now() - startedAt,
};
await writeFile(out.replace(/\.(?:jpe?g|png)$/i, ".json"), JSON.stringify(result, null, 2));
console.log(JSON.stringify(result, null, 2));

function parseArgs(argv) {
  const parsed = { _: [] };
  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (!arg.startsWith("--")) { parsed._.push(arg); continue; }
    const raw = arg.slice(2);
    const eq = raw.indexOf("=");
    if (eq !== -1) { parsed[raw.slice(0, eq)] = raw.slice(eq + 1); continue; }
    const next = argv[i + 1];
    if (!next || next.startsWith("--")) { parsed[raw] = true; continue; }
    parsed[raw] = next;
    i += 1;
  }
  return parsed;
}
function clamp(value, min, max) { return Math.max(min, Math.min(Number.isFinite(value) ? value : min, max)); }
```

Run headless:

```sh
node /tmp/full-page-shot.mjs 'http://127.0.0.1:8781/' \
  --out /tmp/full-page.jpg \
  --format jpeg \
  --quality 82 \
  --dpr 2 \
  --settle-ms 100
```

Run headed/manual with the bundled helper:

```sh
node /Users/max/.hermes/profiles/browserqa/skills/browser-qa/full-page-screenshot/scripts/full-page-shot.mjs \
  'http://127.0.0.1:8781/' \
  --headed \
  --manual \
  --out /tmp/full-page.jpg
```

### Standalone tuning

- Fastest static page: `--dpr 1 --quality 78 --settle-ms 0`
- Popup/manual capture: `--headed --manual --out /tmp/full-page.jpg`
- Popup/manual plus review after capture: add `--keep-open`
- Hi-res review: `--dpr 2 --quality 82 --settle-ms 100`
- Lossless QA: `--format png --dpr 1`
- Very tall pages: prefer `--dpr 1` first; DPR 2 or 3 can create huge images and hit browser/GPU limits.

### Standalone setup fallback

If Node cannot resolve `playwright`, or Playwright reports that the Chromium executable is missing, create a temporary capture project, install Playwright plus Chromium, copy the helper script there, and retry. See `references/standalone-playwright-setup.md` for the exact commands and verification checks.

## a-eyes Mode

Use this when a-eyes exists in `/Users/max/Documents/Code/a-eyes` or when the current project already depends on the a-eyes capture service.

### Start service

```sh
cd /Users/max/Documents/Code/a-eyes
npm run dev
```

By default the service listens at:

```text
http://127.0.0.1:8790
```

### CLI wrapper

```sh
cd /Users/max/Documents/Code/a-eyes
npm run full-page -- 'http://127.0.0.1:8781/' \
  --format jpeg \
  --quality 82 \
  --dpr 2 \
  --settle-ms 100
```

Useful flags:

- `--format jpeg|png`
- `--quality 1-100`
- `--dpr 1-3`
- `--settle-ms N`
- `--viewport` or `--include-viewport`
- `--disable-animations`

### Direct API

```sh
curl -sS 'http://127.0.0.1:8790/v1/full-page' \
  -H 'Content-Type: application/json' \
  -d '{
    "url": "http://127.0.0.1:8781/",
    "viewport": { "width": 1280, "height": 900 },
    "format": "jpeg",
    "quality": 82,
    "deviceScaleFactor": 2,
    "settleMs": 100,
    "includeViewport": false
  }'
```

If `A_EYES_KEY` is configured, include:

```sh
-H "X-A-Eyes-Key: $A_EYES_KEY"
```

### a-eyes response fields

Expect:

- `artifacts.fullPage` — route path to `full-page.jpg` or `full-page.png`
- `artifacts.screenshot` — alias for full-page image
- `artifacts.fullPageJson` — JSON metadata route
- `artifacts.manifest` — provenance manifest route
- `artifacts.runDir` — local run directory
- `screenshot.format`, `screenshot.quality`, `screenshot.mediaType`
- `animation.likelyAnimated` and cheap counters
- `page.scrollWidth`, `page.scrollHeight`, `page.finalUrl`

For local-file-first consumers, prefer paths in `manifest.json` or `artifacts.runDir` rather than HTTP routes.

## Integration Notes

### Whiffler

Whiffler is primarily a technology scanner. Attach the full-page screenshot result as optional visual evidence next to its scan JSON. Keep URL and final URL aligned so visual evidence and technology evidence can be joined.

Recommended shape:

```json
{
  "url": "https://example.com/",
  "technologyScan": "whiffler-scan.json",
  "visualEvidence": {
    "kind": "full-page-screenshot",
    "path": "/path/full-page.jpg",
    "manifest": "/path/manifest.json",
    "animationLikely": false
  }
}
```

### RizzFizz / FizzRizz

Use the screenshot as a compact design-intelligence artifact. Do not make it canonical source material if the RizzFizz run folder contract only expects native run files. Keep it as optional preview/evidence.

Recommended placement in a run folder:

```text
visual-evidence/full-page.jpg
visual-evidence/full-page.json
visual-evidence/manifest.json
```

### 200ok

Use standalone mode for crawl artifacts if a-eyes is not part of the pipeline. If 200ok needs audit-grade provenance, use a-eyes mode and store `manifest.json` beside crawl results.

## Common Pitfalls

1. **Confusing full-page with fullscreen.** Full-page means the whole scrollable webpage; fullscreen means the current desktop/display.

2. **Always using PNG.** PNG is often 5-20x larger for full-page captures. Use JPEG unless pixel-perfect lossless comparison is required.

3. **Using DPR 2/3 on extremely tall pages.** Hi-res full-page captures can explode in memory and file size. Start with DPR 1 for pages above roughly 10,000 CSS px tall.

4. **Waiting for `networkidle` by default.** Many modern pages never go idle. Use `domcontentloaded` plus a small `settleMs` unless there is a specific reason to wait longer.

5. **Dropping provenance.** For a-eyes/Workbench consumers, preserve `full-page.json` and `manifest.json`, not just the image.

6. **Treating `animation.likelyAnimated` as proof of motion quality.** It is a cheap flag for follow-up, not a substitute for a motion/AMB pass.

7. **Capturing remote URLs when the service forbids them.** a-eyes defaults to local/private/dev hosts. Set `A_EYES_ALLOW_REMOTE=1` only when the user explicitly wants remote capture.

## Publishing to SkillMD / MD Server

When the user asks to push this skill to the md server, use the SkillMD library compatibility workflow in `references/skillmd-md-server-publish.md`. Preserve the SkillMD plural skill id `full-page-screenshots`, copy bundled helper scripts, run `bin/skillmd-health`, then deploy with `bash scripts/deploy.sh --restart`.

## Verification Checklist

- [ ] The output image exists and has non-zero size.
- [ ] `file` or image metadata confirms JPEG/PNG and expected pixel dimensions.
- [ ] JSON metadata records `finalUrl`, `scrollHeight`, format, quality, DPR, and elapsed time.
- [ ] For a-eyes mode, `manifest.json` exists and artifact states are `present`.
- [ ] If animation was expected, `animation.likelyAnimated` is true or a separate motion pass was run.
- [ ] For integrations, the downstream consumer receives local paths or resolvable routes, not stale temp paths.
