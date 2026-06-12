#!/usr/bin/env node
import { chromium } from "playwright";
import { mkdir, writeFile } from "node:fs/promises";
import { dirname, resolve } from "node:path";
import { stdin as input, stdout as output } from "node:process";
import { createInterface } from "node:readline/promises";

const args = parseArgs(process.argv.slice(2));
const url = args._[0] || args.url;
if (!url) {
  console.error([
    "Usage: node full-page-shot.mjs <url> --out /tmp/full-page.jpg [options]",
    "",
    "Fast/headless:",
    "  node full-page-shot.mjs https://example.com --out /tmp/full-page.jpg --quality 82 --dpr 1 --settle-ms 0",
    "",
    "Popup/manual:",
    "  node full-page-shot.mjs https://example.com --headed --manual --out /tmp/full-page.jpg",
    "",
    "Options:",
    "  --headed                 Show the browser window",
    "  --manual                 Show browser, let user interact, capture after Enter in terminal",
    "  --keep-open              Keep browser open after capture until Enter",
    "  --out <path>             Output .jpg/.jpeg/.png path",
    "  --width <px>             Viewport width, default 1280",
    "  --height <px>            Viewport height, default 900",
    "  --format jpeg|png        Default inferred from --out, otherwise jpeg",
    "  --quality <1-100>        JPEG quality, default 82",
    "  --dpr <1-3>              Device scale factor, default 1",
    "  --settle-ms <ms>         Delay after load/manual Enter before capture, default 100",
    "  --wait-until <state>     domcontentloaded|load|networkidle, default domcontentloaded",
    "  --disable-animations     Ask Playwright to disable finite CSS animations during screenshot",
  ].join("\n"));
  process.exit(2);
}

const out = resolve(args.out || defaultOutPath());
const format = normalizeFormat(args.format || formatFromPath(out) || "jpeg");
const quality = clamp(Number(args.quality || 82), 1, 100);
const viewport = {
  width: clamp(Number(args.width || 1280), 320, 3840),
  height: clamp(Number(args.height || 900), 240, 2160),
};
const deviceScaleFactor = clamp(Number(args.dpr || args.deviceScaleFactor || 1), 1, 3);
const settleMs = clamp(Number(args.settleMs || args["settle-ms"] || 100), 0, 10000);
const headed = Boolean(args.headed || args.manual || args["keep-open"] || args.keepOpen);
const manual = Boolean(args.manual);
const keepOpen = Boolean(args["keep-open"] || args.keepOpen);
const startedAt = Date.now();

await mkdir(dirname(out), { recursive: true });
const browser = await chromium.launch({ headless: !headed });
const page = await browser.newPage({ viewport, deviceScaleFactor });
let pageInfo = {};
let animation = {};
try {
  await page.goto(url, { waitUntil: args.waitUntil || args["wait-until"] || "domcontentloaded", timeout: Number(args.timeoutMs || args["timeout-ms"] || 30000) });

  if (manual) {
    console.error("Browser is open. Navigate/interact as needed, then press Enter here to capture the full page.");
    await waitForEnter();
  }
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

  if (keepOpen) {
    console.error(`Captured ${out}. Press Enter here to close the browser.`);
    await waitForEnter();
  }
} finally {
  await page.close().catch(() => {});
  await browser.close().catch(() => {});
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

async function waitForEnter() {
  const rl = createInterface({ input, output });
  try { await rl.question(""); } finally { rl.close(); }
}
function defaultOutPath() { return `/tmp/full-page-${new Date().toISOString().replace(/[:.]/g, "-")}.jpg`; }
function formatFromPath(path) { return /\.png$/i.test(path) ? "png" : /\.jpe?g$/i.test(path) ? "jpeg" : null; }
function normalizeFormat(value) { return String(value).toLowerCase() === "png" ? "png" : "jpeg"; }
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
