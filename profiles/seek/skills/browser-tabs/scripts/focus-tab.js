#!/usr/bin/env osascript -l JavaScript

// Supported browsers
const BROWSER_NAMES = [
  'Google Chrome', 'Chrome', 'Safari', 'Arc',
  'Brave Browser', 'Brave', 'Microsoft Edge', 'Edge',
  'Vivaldi', 'Orion',
];

function resolve(name) {
  if (!name) return null;
  return BROWSER_NAMES.find(k => k.toLowerCase() === name.toLowerCase()) || null;
}

function run(argv) {
  const query   = (argv[0] || '').trim();
  const bName   = (argv[1] || '').trim();
  const browser = resolve(bName) || 'Google Chrome';
  const app     = Application(browser);

  if (!query) {
    return JSON.stringify({ items: [{ title: 'Usage: focus-tab <windowIndex,tabIndex,url> [browser]' }] });
  }

  const parts = query.split(',');
  const wIdx  = parseInt(parts[0], 10);

  if (isNaN(wIdx)) {
    return JSON.stringify({ items: [{ title: 'Invalid window index', subtitle: query }] });
  }

  const isArc = (browser === 'Arc');

  if (!app.running()) {
    // Do NOT launch — just report not running
    return JSON.stringify({
      items: [{
        title: `${browser} is not running`,
        subtitle: `Open ${browser} and try again`
      }]
    });
  }

  const windows = app.windows;
  if (wIdx >= windows.length) {
    return JSON.stringify({
      items: [{
        title: `Window ${wIdx} not found`,
        subtitle: `${browser} has ${windows.length} window(s)`
      }]
    });
  }

  const win = windows[wIdx]();

  if (isArc) {
    // Arc format: w,s,t,url
    if (parts.length < 4) {
      return JSON.stringify({ items: [{ title: 'Arc requires: windowIndex,spaceIndex,tabIndex,url' }] });
    }
    const sIdx = parseInt(parts[1], 10);
    const tIdx = parseInt(parts[2], 10);
    const spaces = win.spaces;
    if (sIdx >= spaces.length) {
      return JSON.stringify({ items: [{ title: `Space ${sIdx} not found in window ${wIdx}` }] });
    }
    const tabs = spaces[sIdx].tabs;
    if (tIdx >= tabs.length) {
      return JSON.stringify({ items: [{ title: `Tab ${tIdx} not found in space ${sIdx}` }] });
    }
    // SILENT focus — no activate, no visibility change
    win.currentTab = tabs[tIdx];
    const tab = tabs[tIdx];
    return JSON.stringify({
      items: [{
        title: `Focused (silent): ${tab.title() || tab.url()}`,
        subtitle: tab.url(),
        windowIndex: wIdx,
        tabIndex: tIdx,
        silent: true
      }]
    });
  }

  // Standard browser: find tab by URL prefix match
  const targetURL = parts.slice(1).join(',');
  let tab = null;
  let tabIdx = null;

  for (let i = 0; i < win.tabs.length; i++) {
    const u = win.tabs[i].url() || '';
    if (u.startsWith(targetURL) || targetURL.startsWith(u)) {
      tab = win.tabs[i];
      tabIdx = i;
      break;
    }
  }

  // Fallback: numeric tab index
  if (!tab && parts.length >= 2) {
    const tIdx = parseInt(parts[1], 10);
    if (!isNaN(tIdx) && tIdx < win.tabs.length) {
      tab = win.tabs[tIdx];
      tabIdx = tIdx;
    }
  }

  if (!tab) {
    return JSON.stringify({ items: [{ title: 'Tab not found', subtitle: targetURL || query }] });
  }

  // SILENT focus — set current tab only, no activate, no visibility toggle
  win.currentTab = tab;

  return JSON.stringify({
    items: [{
      title: `Focused (silent): ${tab.title() || tab.url()}`,
      subtitle: tab.url(),
      windowIndex: wIdx,
      tabIndex: tabIdx,
      silent: true
    }]
  });
}