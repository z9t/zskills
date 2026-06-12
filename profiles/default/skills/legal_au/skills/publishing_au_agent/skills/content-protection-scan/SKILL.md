---
name: content-protection-scan
description: >
  Agent-side content protection scan — checks takedown options, DMCA workarounds,
  Copyright Act enforcement, moral rights, eSafety Commissioner takedown powers,
  and platform-specific reporting for Australian content creators. Use when
  content has been copied or misused, or when user says "someone stole my
  content", "takedown", "DMCA Australia", "copyright enforcement".
argument-hint: "[describe content copied — what, where, by whom, which platforms]"
---

# Content Protection Scan — Takedown & Enforcement (Agent-Side)

## ⚠️ Disclaimer

> **This is not legal advice.** I am an AI assistant, not a solicitor. This
> scan identifies options for enforcing copyright and removing infringing
> content under Australian law. Copyright enforcement involves legal claims
> and potential costs. Brief an IP solicitor before sending legal demands.

## What This Does

Scans a content infringement situation and identifies enforcement options:
platform takedowns, DMCA-equivalent processes, eSafety Commissioner powers,
cease-and-desist letters, and court remedies.

## Scan Protocol

### Step 1: Identify the Content

- [ ] What type of content was copied?
  - Text (articles, blog posts, books)
  - Images (photographs, illustrations, graphics)
  - Video (films, clips, animations)
  - Music / audio
  - Software / code
  - Database / compilation
  - Design / product

- [ ] Is the content protected by Australian copyright?
  - [ ] Original work (author's own intellectual creation — skill and labour)
  - [ ] In material form (written, recorded, saved)
  - [ ] Author is Australian citizen/resident, or work first published in Australia,
    or author is citizen of Berne Convention country (most countries)

- [ ] Who owns the copyright?
  - [ ] The creator (default)
  - [ ] Employer (if created in course of employment — Copyright Act s35(6))
  - [ ] Client (if assigned in writing — s196)
  - [ ] Was there an assignment? Check employment contract, contractor agreement

### Step 2: Identify the Infringement

- [ ] What was taken? (Exact copy, substantial part, adaptation)
- [ ] Where is the infringing content? (Website, social media, marketplace, print)
- [ ] Who is the infringer? (Individual, business, platform, anonymous)
- [ ] What's the scale? (Single post, systematic copying, commercial exploitation)
- [ ] What's the harm? (Lost revenue, reputational, competitive)

### Step 3: Platform Takedown Options

Unlike the US (DMCA), Australia has NO statutory safe harbour notice-and-takedown
system for user-generated content on most platforms. However, platforms
voluntarily provide reporting mechanisms:

| Platform | Takedown Tool | Notes |
|---|---|---|
| YouTube | Copyright match tool, DMCA notice | US-based. DMCA notice works for Australians |
| Facebook/Instagram | IP reporting form | Rights Manager for large creators |
| TikTok | Copyright reporting | DMCA compliant |
| Twitter/X | Copyright complaint form | DMCA |
| eBay | VeRO program | Verified Rights Owner |
| Amazon | Brand Registry (trade mark), copyright complaint | Separate processes |
| Google Search | DMCA removal | Removes from search results, not source |
| Domain hosts | Abuse complaint to host (GoDaddy, AWS, etc.) | Hosts may suspend sites for repeat infringement |

- [ ] **No Australian DMCA equivalent** — Australia's safe harbour scheme
  (Copyright Act ss116AA-116AJ) is limited to carriage service providers
  (ISPs, universities, libraries). It does NOT apply to Facebook, YouTube,
  TikTok, or other content platforms operating in Australia. Use their
  US-based DMCA processes or voluntary reporting tools
- [ ] **Copyright Act s115A** — injunction against carriage service provider
  to disable access to online location infringing copyright (site blocking).
  Must be sought by copyright owner in Federal Court. Used against
  Pirate Bay, Kickass Torrents, etc.

### Step 4: eSafety Commissioner

The eSafety Commissioner has takedown powers for specific content types:

| Content Type | eSafety Power | Notes |
|---|---|---|
| Cyberbullying (child) | Removal notice to platform | Applies to social media, messaging, gaming. 48 hours to respond |
| Adult cyber abuse | Removal notice | "Intended to cause serious harm" — high threshold |
| Image-based abuse | Removal notice + civil penalties | Non-consensual intimate images |
| Child sexual abuse material | Mandatory reporting + removal | Criminal |

- [ ] If the content involves harassment of an individual (not just copyright
  infringement), eSafety may be a faster path than copyright enforcement
- [ ] Not for commercial copyright disputes — eSafety is for personal harm

### Step 5: Cease-and-Desist Options

- [ ] **Letter of demand** — see `ip-demand-au` skill. Must not be groundless
  threats (Copyright Act s202)
- [ ] **DMCA counter-notice risk** — if you send a DMCA takedown, the recipient
  can counter-notify. Platform may restore content. Be prepared to file
  proceedings if counter-notified
- [ ] **Platform abuse report** — if the infringement also violates platform
  ToS (impersonation, spam, harassment), dual report speeds resolution

### Step 6: Evidence Gathering

- [ ] Screenshots with date/time stamps
- [ ] Archive URLs (Internet Archive / archive.today)
- [ ] WHOIS lookup for domain owner
- [ ] Purchase/receipt of infringing product (if sold)
- [ ] Download and preserve infringing content
- [ ] Record dates of infringement first observed (limitation — 6 years)

### Step 7: Escalation Matrix

| Level | Action | Cost | Speed |
|---|---|---|---|
| 1 | Platform takedown request | Free | Days to weeks |
| 2 | DMCA notice (US platforms) | Free | Days |
| 3 | Cease-and-desist letter | $500-2,000 (solicitor) | 14-28 days |
| 4 | eSafety complaint | Free | Days to weeks |
| 5 | Federal Court (s115A site block) | $10K-50K+ | Months |
| 6 | Copyright infringement proceedings | $50K-200K+ | 1-3 years |

## Output Format

```markdown
## Content Protection Scan

**Content:** [type — text/image/video/etc.]
**Infringement:** [what was taken, where, by whom]
**Owner:** [copyright owner — client / employer / assigned]

### Available Actions

| Action | Platform/Route | Timeline | Success Likelihood |
|---|---|---|---|
| [e.g., YouTube DMCA] | YouTube copyright tool | 1-7 days | High |
| [e.g., eSafety complaint] | eSafety Commissioner | 1-4 weeks | Medium |
| [e.g., Letter of demand] | Solicitor | 14-28 days | Medium-High |

### Evidence Checklist
- [ ] Screenshots (dated) — [done/missing]
- [ ] URL archived — [done/missing]
- [ ] Ownership documentation — [done/missing]

### Recommended Action
1. [First action — fastest, lowest cost]
2. [Escalation if first fails]
3. [Legal action if commercial harm is significant]

---

**This is not legal advice.** Copyright enforcement involves legal claims.
Groundless threats expose you to liability. Brief an IP solicitor.
```

## Reference

- Copyright Act 1968 (Cth) — s36 (infringement), s115A (site blocking), ss116AA-116AJ (safe harbour — limited)
- eSafety Commissioner: https://www.esafety.gov.au
- DMCA (US) — applicable to US-based platforms
- `/Users/max/Code/vibelaw/au/reference/INTELLECTUAL_PROPERTY.md`
