---
name: cross-site-attribution
description: Extract service IDs from web pages (GA4, GTM, Meta Pixel, Stripe key, HubSpot portal, etc.) and use them as cross-site linking vectors to identify common site operators.
---

# Cross-Site Attribution via Service IDs

## Concept

Every third-party service ID embedded in a page is a **cross-site linking vector**. If two domains both use `G-ABC123DEF`, they share a GA4 property — same owner. This is not fingerprinting visitors; it's fingerprinting *site operators* through their service accounts.

## Extractable IDs by Platform

### Google Ecosystem
| ID Type | Format | Links | Confidence |
|---|---|---|---|
| GA4 Measurement ID | `G-XXXXXXXXXX` | Same GA4 property = same Google account | 95% |
| GTM Container ID | `GTM-XXXXXXX` | Same container = same org | 100% |
| UA Property ID | `UA-XXXXXXXX-X` | Same property = same account | 95% |
| Google Ads ID | `AW-XXXXXXXXX` | Same Ads account = same advertiser | 100% |
| AdSense Publisher ID | `pub-XXXXXXXXXXXXXXXX` | Same publisher = same AdSense account | 100% |
| reCAPTCHA Site Key | `6L...` | Site keys registered under one Google account | 90% |
| Firebase API Key | `AIza...` | Same key = same Firebase project | 100% |

### Meta
| ID Type | Format | Links | Confidence |
|---|---|---|---|
| Meta Pixel ID | Numeric | Same pixel = same Meta Business account | 100% |
| Meta App ID | Numeric | Same app = same developer account | 100% |

### Advertising Platforms (all 100% confidence)
- TikTok Pixel ID, LinkedIn Insight Tag ID (partner_id), Twitter/X Pixel ID, Pinterest Tag ID, Snapchat Pixel ID, Reddit Pixel ID, Microsoft UET Tag ID, Microsoft Clarity ID, Hotjar Site ID (hjid), Yandex Metrica ID

### SaaS & Services
| ID Type | Format | Links | Confidence |
|---|---|---|---|
| Intercom App ID | Alphanumeric | Same app = same workspace | 100% |
| HubSpot Portal ID | 7-10 digits | Same portal = same account | 100% |
| Stripe Publishable Key | `pk_live_...` or `pk_test_...` | Same key = same account | 100% |
| Klaviyo Company ID | 6-8 chars | Same ID = same account | 100% |
| PostHog Project Key | `phc_...` | Same key = same project | 100% |
| Sentry DSN | URL with key | Same DSN = same project | 100% |
| Clerk Publishable Key | `pk_live_...` or `pk_test_...` | Same key = same application | 100% |
| Auth0 Client ID | 32-char | Same client = same tenant | 100% |
| Contentful Space ID | 12-char | Same space = same org | 95% |
| Sanity Project ID | 12-char | Same project = same org | 95% |
| Mapbox Access Token | `pk....` | Same token = same account | 95% |
| Algolia App ID | 10-char uppercase | Same app = same account | 100% |
| Mailchimp Audience ID | Hex string | Same audience = same account | 90% |
| FingerprintJS Pro API Key | Alphanumeric | Same key = same account | 100% |

## Composite Attribution

Single-ID matching is useful. Multiple-ID matching is **definitive**.

If two domains share same GTM container **AND** same Meta Pixel **AND** same HubSpot Portal → same organization with near-certainty.

## Anti-Correlation Signals

| Signal | Effect |
|---|---|
| ID is `test` or `demo` variant | May be staging/preview |
| ID appears on unrelated domains | Agency template reuse or shared boilerplate |
| GTM container used by agency across clients | Links the agency, not the clients |
| CDN-cached scripts with IDs from template | Shopify/Wix/Squarespace defaults |
| Firebase API key from open-source template | Boilerplate repos contaminating corpus |

## Extraction Flow

```
1. Fetch page source + HTTP response headers
2. Extract all measurable IDs (GA4, GTM, Meta, TikTok, LinkedIn, etc.)
3. Index by ID type + value
4. Cross-reference against known site corpus
5. Flag matches: "Site A and Site B share GTM-XXXXXXX → common operator"
6. Score composite confidence from overlapping IDs
```

## ID Extraction Patterns (Regex)

```
GA4:           /G-[A-Z0-9]{10,12}/
UA:            /UA-[0-9]{6,}-[0-9]{1,2}/
GTM:           /GTM-[A-Z0-9]{7}/
Google Ads:    /AW-[0-9]{10,12}/
AdSense:       /pub-[0-9]{16}/
Meta Pixel:    /fbq\('init',\s*'(\d+)'/
LinkedIn:      /linkedin_data_partner_id.*?=.*?"?(\d+)/
HubSpot:       js.hs-scripts.com/(\d+)\.js
Stripe:        /pk_(?:live|test)_[a-zA-Z0-9]{24,107}/
reCAPTCHA:     /sitekey['"]\s*:\s*['"](6L[a-zA-Z0-9_-]{36,38})/
Firebase:      /apiKey['"]\s*:\s*['"](AIza[A-Za-z0-9_-]{35})/
Sentry:        /dsn['"]\s*:\s*['"](https:\/\/[a-f0-9]{32}@[a-z0-9.-]+\/\d+)/
Clerk:         /publishableKey['"]\s*:\s*['"](pk_(?:live|test)_[a-zA-Z0-9]{24,})/
```

## Reference

Full indicators list: `/Users/max/Documents/Code/whiffler/TECH-INDICATORS.md` (400+ indicators, 23 categories)
Whiffler implementation: `/Users/max/Documents/Code/whiffler/`
