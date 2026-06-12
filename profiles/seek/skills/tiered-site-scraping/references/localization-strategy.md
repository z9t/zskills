# Site Localization Strategy

**Goal:** Determine geographic location of a website without self-reported address text. Useful for confirming AU sites are actually Australian, understanding global distribution of gallery/awwwards sites, and routing/rate-limiting by region.

## Data Points (in order of reliability)

### 1. IP Geolocation (most reliable)
```python
domain → DNS A record → IP → GeoIP (MaxMind GeoLite2)
```
- Free GeoLite2 database, updated monthly
- Works for ~90% of domains with visible IP
- Cache results to avoid re-resolving

### 2. CDN Detection
- Cloudflare → origin anywhere, edge PoPs hint at audience
- Fastly → strong US/EU presence
- Bunny CDN → Oceania PoP suggests AU audience
- Akamai → global, but contract region matters
- Already partially done via whiffler header analysis

### 3. DNS Clues
- NS records → name server country
- CNAME → CDN or hosting provider
- MX records → mail server location (often same country as business)

### 4. TLD + Registrar
- .com.au / .au → strong AU signal (requires ABN/ACN)
- .co.uk → UK
- .gov.au → Australian government
- TLD alone is a weak signal (many .com sites are AU-hosted)

### 5. Linguistic Clues
Leverage the existing `localiser` skill. Expand to detect:
- Spelling: colour vs color, centre vs center, organise vs organize
- Currency: $AUD, A$ vs $USD, £
- Phone: +61 prefix, (02) NSW area codes
- Address: postcode format, state abbreviations
- Dates: DD/MM/YYYY vs MM/DD/YYYY

### 6. Address Text Extraction
- Regex for address patterns in page text
- Match against known AU suburb/postcode database
- Confidence scoring: full address > just a suburb mention

## Linguistic Geolocation via Reddit (Future)

Build a per-city dictionary of non-Oxford vocabulary by scraping Reddit city subreddits:

1. Baseline: Oxford English Dictionary (standard English)
2. Scrape r/sydney, r/london, r/nyc, r/toronto, r/berlin etc (~50 cities)
3. Extract tokens NOT in the baseline dictionary
4. Score by frequency + specificity + stability
5. Build semantic classifier: `{"city": "sydney", "markers": [{"word": "arvo", "score": 0.92}, ...]}`
6. Classify unknown text by matching against each city's marker set

Full plan at `~/Code/localiser/plans/linguistic-geolocation.md`.

## Integration with Pipeline

Run at Tier 1 (headers + DNS) before downloading page content:
1. Resolve DNS → get IP
2. GeoIP lookup (cheapest, highest value)
3. Check CDN headers
4. Store in `site_eval.db` — `location` column as JSON

## Implementation Priority
1. GeoIP lookup (highest value, lowest cost)
2. CDN detection (already partially done)
3. Localiser expansion for linguistic clues
4. Address extraction (most complex, lowest priority)
