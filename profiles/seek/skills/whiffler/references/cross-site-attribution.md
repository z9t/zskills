# Cross-Site Attribution via Service IDs

Every third-party service ID embedded in a page is a cross-site linking vector.
Same ID on two domains → common operator with measurable confidence.

## ID Types by Platform

### 100% Confidence (globally unique to one account)
- GTM Container ID (`GTM-XXXXXXX`)
- Google Ads ID (`AW-XXXXXXXXX`)
- AdSense Publisher ID (`pub-XXXXXXXXXXXXXXXX`)
- Firebase Project ID + API Key
- Meta Pixel ID (numeric)
- TikTok Pixel ID
- LinkedIn Insight Tag ID
- Twitter/X Pixel ID
- Pinterest Tag ID
- Snapchat Pixel ID
- Reddit Pixel ID
- Microsoft UET Tag ID
- Microsoft Clarity ID
- Hotjar Site ID (`hjid`)
- HubSpot Portal ID (7-10 digit)
- Intercom App ID
- Stripe Publishable Key (`pk_live_...`)
- Klaviyo Company ID
- PostHog Project Key (`phc_...`)
- Sentry DSN (org-level via subdomain)
- Clerk Publishable Key
- Auth0 Client ID
- Algolia App ID
- FingerprintJS Pro API Key

### 95% Confidence (account-scoped, rare edge cases)
- GA4 Measurement ID (`G-XXXXXXXXXX`)
- Contentful Space ID
- Sanity Project ID
- Mapbox Access Token

### 90% Confidence (account-level, domain-scoped per site)
- reCAPTCHA Site Key (different keys per domain, shared Google account)
- Mailchimp Audience ID (from embedded forms)

## Composite Attribution
Multiple matching IDs → definitive attribution.
Same GTM + Meta Pixel + HubSpot Portal → confirmed same operator.

## Anti-Correlation (weakens attribution)
- `test`/`demo` ID variants (staging)
- Agency GTM containers spanning clients
- Shopify/Wix/Squarespace platform defaults
- Open-source boilerplate API keys
- CDN-cached template scripts
