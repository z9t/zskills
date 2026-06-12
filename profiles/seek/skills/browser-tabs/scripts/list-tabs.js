#!/usr/bin/env osascript -l JavaScript

// Supported browsers and their display names
const BROWSERS = {
  'Google Chrome':  'chrome',
  'Safari':         'safari',
  'Arc':            'arc',
  'Brave Browser':  'brave',
  'Microsoft Edge': 'edge',
  'Vivaldi':        'vivaldi',
  'Orion':          'orion',
};

function run(argv) {
  const browserName = (argv[0] || '').trim();
  const query       = (argv[1] || '').toLowerCase().trim();

  if (!browserName) {
    return JSON.stringify({
      items: [{ title: 'Usage: list-tabs <browser> [query]', subtitle: 'No browser specified' }]
    });
  }

  // Resolve display name to canonical key
  const resolved = Object.keys(BROWSERS).find(k => k.toLowerCase() === browserName.toLowerCase());
  if (!resolved) {
    return JSON.stringify({
      items: [{
        title: `Unknown browser: ${browserName}`,
        subtitle: `Supported: ${Object.keys(BROWSERS).join(', ')}`
      }]
    });
  }

  const app = Application(resolved);

  if (!app.running()) {
    return JSON.stringify({
      items: [{
        title: `${resolved} is not running`,
        subtitle: `Launch ${resolved} to search its tabs`,
        arg: `launch:${resolved}`
      }]
    });
  }

  app.includeStandardAdditions = true;
  const tabsMap = {};
  const isArc    = (resolved === 'Arc');
  const isWebKit = (resolved === 'Safari' || resolved === 'Orion');

  if (isArc) {
    // Arc uses Spaces — traverse windows → spaces → tabs
    for (let widx = 0; widx < app.windows.length; widx++) {
      for (let sidx = 0; sidx < app.windows[widx].spaces.length; sidx++) {
        const tabs = app.windows[widx].spaces[sidx].tabs;
        for (let t = 0; t < tabs.length; t++) {
          const url   = tabs[t].url()   || '';
          const title = tabs[t].title() || url.replace(/^\w+:\/\//, '');
          if (query && !title.toLowerCase().includes(query) && !url.toLowerCase().includes(query)) continue;
          tabsMap[url] = { title, url, subtitle: url, windowIndex: widx, tabIndex: t, spaceIndex: sidx, quicklookurl: url, arg: `${widx},${sidx},${t},${url}` };
        }
      }
    }
  } else {
    // Standard browsers — iterate windows, then each window's tabs
    for (let w = 0; w < app.windows.length; w++) {
      const win = app.windows[w];
      // WebKit browsers use .name(), Chrome-family uses .title()
      const tabTitles = isWebKit ? win.tabs.name() : win.tabs.title();
      // .url() returns an array of URLs for this window's tabs
      const tabURLs = win.tabs.url();

      for (let t = 0; t < tabTitles.length; t++) {
        const url   = tabURLs[t] || '';
        const raw   = url.replace(/^\w+:\/\//, '');
        const title = tabTitles[t] || raw;
        if (query && !title.toLowerCase().includes(query) && !url.toLowerCase().includes(query) && !raw.toLowerCase().includes(query)) continue;
        tabsMap[url] = { title, url, subtitle: url, windowIndex: w, tabIndex: t, quicklookurl: url, arg: `${w},${t},${url}` };
      }
    }
  }

  const items = Object.values(tabsMap);
  if (items.length === 0) {
    items.push({ title: query ? `No tabs match "${query}"` : 'No tabs found', subtitle: `in ${resolved}` });
  }

  return JSON.stringify({ items });
}