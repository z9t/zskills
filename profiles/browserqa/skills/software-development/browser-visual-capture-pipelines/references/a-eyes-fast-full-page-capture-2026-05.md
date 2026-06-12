# a-eyes fast full-page capture implementation note (2026-05)

This reference captures a concrete implementation pattern from optimizing `a-eyes` full-page screenshot capture for downstream use by a-eyes, Whiffler, RizzFizz, and 200ok-style consumers.

## User correction

The user corrected the target from "fullscreen" to "full page". Treat these as different tasks:

- Full page: browser captures the entire scrollable document.
- Fullscreen: OS/display screenshot. Wrong for webpage review unless explicitly requested.

## Effective changes

- Reused one shared Chromium instance and created/closed pages per request.
- Started request timing before page creation so elapsed time includes visible capture overhead.
- Changed default full-page artifact from PNG plus viewport to a single JPEG.
- Made viewport artifact opt-in with `includeViewport` for workbench consumers.
- Added JPEG/PNG format negotiation and `.jpg` serving.
- Added `deviceScaleFactor`/`--dpr` for hi-res capture without changing CSS breakpoint.
- Added `quality` for JPEG, defaulting around 82.
- Reduced default settle delay to 100ms and allowed `settleMs: 0`.
- Added cheap animation triage fields: `likelyAnimated`, CSS animation count, playing video count, GIF count, marquee count.
- Preserved compatibility with `artifacts.fullPage`; added generic `artifacts.screenshot` alias.
- Updated workbench materialization to derive file extensions/media types from capture metadata instead of hard-coding PNG.

## Playwright options used

```js
const screenshotOptions = {
  path: join(outDir, imageFileName),
  fullPage: true,
  type: format,
  scale,
  caret: 'hide',
};
if (format === 'jpeg') screenshotOptions.quality = quality;
if (body.disableAnimations === true) screenshotOptions.animations = 'disabled';
await page.screenshot(screenshotOptions);
```

## Shared browser pattern

```js
let sharedBrowserPromise = null;

async function getSharedBrowser() {
  if (!sharedBrowserPromise) {
    sharedBrowserPromise = chromium.launch(browserLaunchOptions()).catch((error) => {
      sharedBrowserPromise = null;
      throw error;
    });
  }
  const browser = await sharedBrowserPromise;
  if (!browser.isConnected()) {
    sharedBrowserPromise = null;
    return getSharedBrowser();
  }
  return browser;
}

async function newCapturePage({ viewport, deviceScaleFactor = 1 }) {
  const browser = await getSharedBrowser();
  return browser.newPage({ viewport, deviceScaleFactor });
}
```

## Cheap animation heuristic

```js
const animation = await page.evaluate(() => {
  const cssAnimations = Array.from(document.getAnimations?.() || [])
    .filter((item) => item.playState === 'running').length;
  const videoPlaying = Array.from(document.querySelectorAll('video'))
    .filter((video) => !video.paused && !video.ended && video.readyState > 2).length;
  const animatedImages = Array.from(document.images || [])
    .filter((image) => /\.gif(?:$|[?#])/i.test(image.currentSrc || image.src || '')).length;
  const marquee = document.querySelectorAll('marquee').length;
  return {
    likelyAnimated: cssAnimations + videoPlaying + animatedImages + marquee > 0,
    cssAnimations,
    videoPlaying,
    animatedImages,
    marquee,
  };
});
```

## Verification commands used

- `npm run check`
- Static capture: `npm run full-page -- http://127.0.0.1:8791/fixtures/static.html --format jpeg --quality 78 --dpr 2 --settle-ms 0`
- Inspect output with `stat`, `file`, and an image-size reader.
- Animated capture: `npm run full-page -- http://127.0.0.1:8791/fixtures/swiss-variable.html --format jpeg --quality 78 --dpr 1 --settle-ms 50`
- Workbench smoke: `npm run workbench-capture -- <local-url> --settle-ms 0 --duration-ms 250 --samples 2 --out /tmp/aeyes-workbench-fast-test`
- Full smoke: `npm run smoke`

## Example outcome

A static fixture at 1280x900 with DPR 2 produced a `full-page.jpg` around 41 KB with 2560x1800 pixels. The animated fixture returned `animation.likelyAnimated: true` with CSS animation count 5.

## Pitfall from the session

When writing V4A patches by hand, do not include leading `+` characters in `new_string` content. Those pluses can be written literally into the target file. If this happens, strip them and rerun syntax checks immediately.