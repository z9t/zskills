# Australian Government Register Lookup Patterns

## ABR (Australian Business Register) — Working

**Endpoint:** `https://abr.business.gov.au/SearchByAbn.aspx?abn=XXXXXXXXXXX`

**Method:** GET request, HTML response. No API key. No authentication. No session.

**Rate limit:** ~1 request/second. This is a public government service — be respectful.

**Parsing approach:**
```python
import re
# Extract th/td pairs from the detail page
pattern = r'<th>(.*?)</th>\s*<td[^>]*>(.*?)</td>'
matches = re.findall(pattern, html, re.DOTALL | re.IGNORECASE)

for label, value in matches:
    label = re.sub(r'<[^>]+>', '', label).strip().rstrip(':').strip()
    label = label.replace('&nbsp;', ' ').replace('&amp;', '&')
    value = re.sub(r'<[^>]+>', '', value).strip()
    value = value.replace('&nbsp;', ' ').replace('&amp;', '&')
```

**Returns:** Entity name, ABN status (Active/Cancelled), Entity type (Pty Ltd, Public Company, etc.), GST registration, Main business location (postcode + state).

**Name search:** `https://abr.business.gov.au/Search.aspx?SearchText=commonwealth%20bank`
Returns: ABN + Status + Location. Entity names are only on detail pages, not in search results — a second lookup per ABN is needed if entity names are required.

**JSON API — requires GUID:** The JSON endpoints at `abr.business.gov.au/json/` require a registered GUID. Registration is free but the public HTML endpoint works without authentication.

**Script:** `~/Code/vibelaw/scripts/abn-lookup.py` — usable from CLI or as a Python import.

## ASIC (Australian Securities and Investments Commission) — Not Scrapeable

**Why it fails:** ASIC Connect (`connectonline.asic.gov.au`) is an Oracle JSF (ADF Faces) application. It requires:
- Session state (JSESSIONID)
- JavaScript execution (page is an empty shell without JS)
- reCAPTCHA on the search form
- POST-based form submission with JSF view state tokens

**What `curl` returns:** A 60KB+ page of JavaScript bootstrap code with no search results. The content is rendered client-side by the ADF framework.

**What IS available for free:** The landing page offers "Organisation & Business Names" search, but this requires browser interaction (reCAPTCHA + JSF postbacks). It returns: company name, ACN, status, registration date, registered address. No director/officeholder data.

**What requires payment ($9-17):** Director names, shareholder details, officeholders, full company extracts, document images.

**Recommendation:** Don't attempt to scrape ASIC. Direct users to https://connectonline.asic.gov.au for browser-based searches. For programmatic access, ASIC offers a paid API — see https://asic.gov.au/online-services/search-asic-registers/.

## Courts and Tribunals

**AustLII:** https://www.austlii.edu.au — Cloudflare bot protection. `curl` gets a JS challenge page. Workarounds:
- Browser tools (`browser_navigate`) if Camofox is running
- Google cache or Jade.io as secondary sources
- Note verification gaps in reference files when cases can't be confirmed

**NSW Caselaw:** https://www.caselaw.nsw.gov.au — more permissive, often scrapeable with curl.

**Jade (BarNet):** https://jade.io — searchable case database, requires registration for some features.

## General Pattern for Government HTML Scraping

When scraping Australian government websites:

1. **Try the obvious GET first** — many gov sites still serve HTML without auth
2. **Check for JSON API** — some sites have undocumented `.json` or `/api/` endpoints
3. **If blocked by Cloudflare** — don't waste turns trying curl. Try browser tools or acknowledge the limitation
4. **If using JSF/ADF/React** — skip scraping. These frameworks render client-side
5. **Respect rate limits** — 1 req/sec is a good default for government services
6. **Use a descriptive User-Agent** — "Vibelaw-ABN-Lookup/1.0 (respectful, ~1 req/sec)"
7. **Parse HTML with regex, not BeautifulSoup** — government HTML is simpler than you think. `<th>/<td>` pairs and regex work reliably
8. **Clean entities** — always handle `&nbsp;`, `&amp;`, `&mdash;` after extraction
9. **Build once, reuse** — the script goes in `scripts/`, the SKILL.md in the relevant practice area
