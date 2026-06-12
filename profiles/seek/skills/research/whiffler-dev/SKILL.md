---
name: whiffler-dev
description: Develop and extend Whiffler web technology fingerprinting — signature database format, detection channels, analyzer architecture, common pitfalls, test patterns.
---

# Whiffler Development Guide

## Architecture

```
src/core/analyzer.js   — Core: loadDatabase, scoreSignatures, featureVector, analyzeUrl, fetchUrl
src/cli/whiffler.js    — CLI wrapper: --json, --aggressive, --timeout
src/data/technologies/ — JSON signatures by first letter (*.json)
src/data/categories.json — Category ID → name mapping
src/data/groups.json   — Group definitions
extension/             — MV3 Chrome extension (separate detection logic!)
test/run.js            — Main test suite
```

## Signature JSON Format (Wappalyzer-compatible)

```json
{
  "Technology Name": {
    "cats": [12, 18],           // Category IDs from categories.json
    "headers": { "header-name": "regex" },      // HTTP response headers
    "cookies": { "cookie-name": "regex" },      // Set-Cookie values
    "html": ["regex"],          // Full HTML body (includes inline <script> content!)
    "scripts": ["regex"],       // External script URLs ONLY (not inline JS)
    "scriptSrc": ["regex"],     // Script URL corpus (same as scripts)
    "meta": { "name": "regex" }, // Meta tag content
    "js": {"varName": "pattern"}, // BROWSER ONLY — object format, requires JS execution. Skip in static analysis.
    "css": ["regex"],           // CSS content
    "url": ["regex"],           // Page URL
    "website": "https://..."
  }
}
```

## CRITICAL: Detection Channel Pitfalls

### 1. `scripts` field searches external script URLs ONLY
The `scripts` corpus = `page.scripts.join('\n')` which only contains URLs extracted from `<script src="...">` tags. Inline JS content does NOT go to scripts corpus.
**Patterns for inline JS must use `html` field** (searches full HTML body including inline script blocks).

### 2. `js` field is object-format for browser globals
Wappalyzer `js` entries like `{"__NEXT_DATA__": ""}` mean "check if window.__NEXT_DATA__ exists". These require JS execution (browser/extension only). Not usable for static CLI analysis.
**Static analysis should skip object-format `js` fields.** Only scan `js` if it's an array format (our custom addition).

### 3. Duplicate JSON keys silently overwrite
```json
// WRONG — second key overwrites first:
{"x-vercel-error": "DEPLOYMENT_NOT_FOUND", "x-vercel-error": "DEPLOYMENT_DISABLED"}

// CORRECT — use array:
{"x-vercel-error": ["DEPLOYMENT_NOT_FOUND", "DEPLOYMENT_DISABLED"]}
```

### 4. Redirect handling
Original `fetchUrl` got one response only. Now follows up to 5 redirects (301/302/303/307/308), records redirect chain, returns `finalUrl`.

### 5. New `js` channel (our addition)
Added array-format `js` field that searches `inlineJsCorpus` (inline script content + body). Only scans if `tech.js` is an Array, not Object. Use for patterns that specifically target inline JavaScript.

## Detection Channels Summary

| Channel | Corpus | Best for |
|---|---|---|
| `headers` | Response headers (lowercased) | `x-powered-by`, `server`, `vary`, etc. |
| `cookies` | Set-Cookie header values | Auth cookies, platform cookies |
| `html` | Full HTML body (includes inline scripts) | Inline JS patterns, HTML markup, text content |
| `scripts` | External script URLs only | Framework-specific script paths |
| `scriptSrc` | Same as scripts | Script URL patterns |
| `js` (array) | Inline scripts + body | Our custom: inline JS patterns |
| `js` (object) | BROWSER ONLY | Wappalyzer: global variable checks |
| `meta` | Meta tag content | Generator strings |
| `css` | CSS content | CSS framework detection |
| `url` | Page URL | Domain/path patterns |

## Testing

### Main tests: `node test/run.js`
Tests contract validation, basic detection (WordPress, PHP, Nginx), fixture inspection, extension navigation.

### New tech tests: `node test/new-tech-tests.js`
20 test cases covering framework detection, analytics, auth, privacy, false positives, edge cases.

### Adding a test
```js
const ctx = {
  url: 'https://example.com/',
  headers: { 'server': 'nginx' },
  html: '<!doctype html>...',
}
const results = scoreSignatures(ctx)
assert(results.map(r => r.name).includes('Expected Tech'), 'description')
```

## Categories Reference (key IDs used)
12: JavaScript frameworks, 18: Web frameworks, 10: Analytics, 16: Security, 88: Hosting, 69: Authentication, 36: Advertising, 42: Tag managers, 67: Cookie compliance, 83: Browser fingerprinting, 32: Marketing automation, 52: Live chat, 53: CRM, 41: Payment processors, 66: UI frameworks, 59: JavaScript libraries, 6: Ecommerce, 75: Email, 1: CMS
