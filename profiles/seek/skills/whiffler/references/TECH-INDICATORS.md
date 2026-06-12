# Modern Web Technology Detection Indicators — Quick Reference
# Source: /Users/max/Documents/Code/whiffler/TECH-INDICATORS.md (full catalog)

## Detection Channels
H = HTTP Response Header | C = Cookie | G = HTML meta generator | S = Script src URL
I = Inline JS pattern | P = HTML pattern | R = CSS class pattern | D = DNS TXT

## Priority Tiers

### P0 — Blockers
- Next.js (6 channels: H, P, I, S, C, F)
- Vercel error/auth states (DEPLOYMENT_NOT_FOUND, __vercel_sso_nonce)
- Auth.js / NextAuth (authjs.csrf-token cookie)
- GA4 / GTM (measurement ID + container ID extraction)
- Meta Pixel ID extraction (fbq init)
- Analytics ID extraction (GA4, UA, AW, AdSense, GMC)
- Top CMPs (OneTrust, Cookiebot, Didomi, Quantcast)
- IAB TCF/CCPA framework
- Top tracking cookie families (GA, Meta, TikTok)
- Service ID extraction (Stripe, Intercom, HubSpot, reCAPTCHA, Firebase, Sentry)
- Cross-site attribution via shared service IDs

### P1 — High Impact
- React, Remix, Nuxt
- Other pixel IDs (TikTok, LinkedIn, Twitter, Pinterest, Snapchat, Reddit, Clarity, UET)
- Analytics absence / server-side detection
- Fingerprinting libraries (FingerprintJS, ClientJS)
- Google Consent Mode v2
- Cookie security flags
- Other tracking cookie families
- Supercookie detection

### P2 — Completeness
- Other hosting platforms (Netlify, Cloudflare Pages, Fly, Railway, Render, Deno Deploy)
- UI frameworks (Tailwind, Bootstrap, Chakra, shadcn/ui, Mantine)
- Ad networks & retargeting (AdRoll, Criteo, Outbrain, Taboola, RTB House)
- Full fingerprinting surface (WebGL, audio, font, WebRTC, Battery API)
- Privacy policy & legal indicators
- Privacy-preserving analytics alternatives (Plausible, Umami, Matomo, Fathom, GoatCounter)
- Anti-tracking & security headers (Permissions-Policy, CSP, COEP/COOP/CORP)

## Key Extraction Patterns (Regex)

| Target | Pattern |
|---|---|
| GA4 ID | `G-[A-Z0-9]{10,12}` |
| GTM ID | `GTM-[A-Z0-9]{7}` |
| UA ID (legacy) | `UA-\d{6,}-\d{1,2}` |
| Google Ads | `AW-\d{10,12}` |
| AdSense | `pub-\d{16}` |
| Meta Pixel | `fbq\('init',\s*'(\d+)'` |
| TikTok | `ttq\.track|ttq\.page` |
| LinkedIn | `linkedin_data_partner_id.*?(\d+)` |
| HubSpot | `portalId.*?(\d{7,10})` |
| Stripe | `pk_(live|test)_[a-zA-Z0-9]{24,107}` |
| reCAPTCHA | `sitekey.*?(6L[a-zA-Z0-9_-]{36,38})` |
| Firebase | `apiKey.*?(AIza[A-Za-z0-9_-]{35})` |
