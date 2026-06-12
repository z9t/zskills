# Large Datasets in p5.js

## The Problem

`loadStrings()` and `loadJSON()` are **async** — they return `undefined` in synchronous `setup()` code. You can't do:

```javascript
// BROKEN — domains is undefined when draw() runs
function setup() {
  createCanvas(800, 800);
  domainLines = loadStrings('/path/to/450k-lines.txt'); // async, returns undefined
}
```

## Solution: Pre-load as a Script Tag

**Step 1:** Pre-process the data file into a JS const array using Python:

```python
import json, random
with open('/path/to/large-file.txt', 'r') as f:
    lines = [l.strip() for l in f if len(l.strip()) > 2]
random.seed(42)
random.shuffle(lines)
with open('/path/to/data.js', 'w') as f:
    f.write('const DOMAINS = ' + json.dumps(lines[:1000]) + ';\n')
```

**Step 2:** Include before p5.js CDN in HTML:

```html
<script src="/path/to/data.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/p5.js/1.11.3/p5.min.js"></script>
```

**Step 3:** Use synchronously — `DOMAINS` is already in memory:

```javascript
function setup() {
  createCanvas(800, 800);
  console.log(DOMAINS.length); // works
}
```

## Alternatives

| Approach | When to use | Drawback |
|----------|-------------|----------|
| `<script>` tag + const | Large arrays (domains, words, coords) | Requires preprocessing step |
| `loadStrings` + `await` in `async setup()` | p5.js 2.x only | Version dependency |
| `fetch` + `.then()` | API responses, dynamic URLs | Callback complexity |
| `fetch` in `preload()` | One-time load before sketch starts | Still async |

## Performance Notes

- 450k lines → ~900 shuffled domains: ~8KB JS, near-instant load
- For >10MB files, consider server-side sampling or sql.js WASM instead of shipping full data as a JS array
- If shuffle/sampling is needed, do it in the Python preprocessing step with a fixed seed for reproducibility

## Session Context

Created for: domain-wall viz of 450k .com.au domains.
Data: `/Users/max/Desktop/viewdns-com-au-domainlist.450k.1.txt`
Output sketch: `/Users/max/domain-wall.html`
Pre-processed data: `/Users/max/domains-data.js`
