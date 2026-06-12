---
name: copyright-scan-au
description: >
  Agent-side copyright scan — run this against content before publication.
  Checks third-party material for fair dealing compliance, attribution,
  linking practices, and risk flags. Does NOT explain the law (that's the
  human-facing copyright-publishing skill). This is the operational scanner.
argument-hint: "[paste the content to scan, or point at file/URL]"
---

# Copyright Scan — Pre-Publication (Agent-Side)

## What This Does

Scans content for copyright risks before publication. Load this when a user
says "check this for copyright issues", "can I publish this", "scan my post
for legal risks", or "pre-flight check."

Output a structured report. Do NOT explain the law unless asked — the human-
facing `copyright-publishing-au` skill does that. This is the scanner.

## ⚠️ Disclaimer (Must Include in Every Output)

> **This is not legal advice.** I am an AI assistant, not a solicitor or
> barrister. This scan identifies potential copyright issues based on the
> Copyright Act 1968 (Cth) and Australian legal principles, but it is not
> a substitute for professional legal advice. Copyright law is fact-specific
> and fair dealing is always context-dependent. If the content involves
> significant commercial value, potential litigation risk, or complex
> fair dealing questions, have it reviewed by an Australian solicitor
> experienced in intellectual property law.
>
> I cannot be held liable for any loss or damage arising from reliance on
> this scan. Even if I express confidence in an assessment, that confidence
> is probabilistic — it reflects pattern matching against legal principles,
> not professional legal judgment. The decision to publish is yours.

## Scan Protocol

### Step 1: Inventory All Third-Party Material

Extract every instance of:

- [ ] **Direct quotes** from books, films, songs, articles, speeches
- [ ] **Images** — photographs, illustrations, film stills, album art, memes
- [ ] **Video embeds** — YouTube, Vimeo, TikTok
- [ ] **Audio clips** — music samples, podcast excerpts
- [ ] **Code blocks** — from other repos, Stack Overflow, documentation
- [ ] **Data/tables** — charts, datasets, infographics from other sources
- [ ] **Screenshots** — of websites, apps, social media posts
- [ ] **AI-generated content** — from ChatGPT, Midjourney, etc. (flag separately)

For each item, capture: what it is, where it came from, how much is used.

### Step 2: Classify Each Item

For each item, determine the risk category:

**🟢 LOW — clearly fair dealing or no copyright issue**
- Short quote (1-2 lines) used for criticism/review, with attribution → s41
- Link (not embed) to official source → no reproduction
- Your own original content → you own it
- Public domain (author died before 1955 → life+70 expired)
- Creative Commons licensed with attribution given
- Factual data (not creative expression) — facts aren't copyrightable

**🟡 MEDIUM — fair dealing arguable but not clear-cut**
- Quote longer than a few lines but used for criticism/review → s41 may apply
- Film still used for commentary (not poster art, not high-res) → likely s41
- Meme using copyrighted image — arguable parody/satire (s41A), untested
- Embed from official source (YouTube official channel) → probably fine
- Multiple quotes from same source → "substantial portion" risk
- AI-generated content derived from unknown training data → unsettled law

**🔴 HIGH — likely infringement, needs permission or rethink**
- Reproducing an entire article, image, or substantial portion → NOT fair dealing
- Using album art / poster art / key promotional imagery → marketing use, not commentary
- Using a photograph without permission (not for criticism/review) → infringement
- Music sample without licence → APRA/AMCOS licence needed
- Republishing someone else's content as your own → straightforward infringement
- Code copied without respecting the licence → licence violation

### Step 3: Attribution Check

For every third-party item:

- [ ] Is the creator/source identified?
- [ ] Is the attribution visible (not buried in fine print)?
- [ ] For images: alt text and/or visible caption with attribution?
- [ ] For quotes: source + author + link where possible?

**Flag:** missing attribution on any third-party material = 🟡 (moral rights breach under s193, even if copyright is fine)

### Step 4: Linking Check

- [ ] Are links to official/legitimate sources (not pirate sites)?
- [ ] Are embeds from the official platform (YouTube official, not reupload)?
- [ ] Any framing of third-party content? → 🔴

### Step 5: Indigenous Content Check (Australia-Specific)

If the content involves Aboriginal or Torres Strait Islander material:

- [ ] Are images of deceased people used? → flag for cultural warning
- [ ] Does the content reference sacred sites or secret/sacred knowledge? → flag
- [ ] Is traditional cultural expression reproduced? → ICIP protocols apply on top of copyright

## Output Format

```markdown
## Copyright Pre-Flight Scan

**Document:** [title / URL]
**Scanned:** [timestamp]
**Total third-party items:** [N]

### Risk Summary

| Risk | Count |
|---|---|
| 🔴 High | [N] |
| 🟡 Medium | [N] |
| 🟢 Low | [N] |

### Items Requiring Action

**🔴 HIGH — must resolve before publication**

[Item 1]
- What: [description]
- Source: [where it came from]
- Risk: [why it's high — e.g., "reproducing entire photograph without permission — not fair dealing"]
- Fix: [get permission, remove, replace with licensed alternative, or reduce to fair dealing excerpt]

**🟡 MEDIUM — consider resolving**

[Item 1]
- What: [description]
- Risk: [why it's medium]
- Option A: [fix it]
- Option B: [publish as-is and accept the risk — explain what the risk actually is]

### Attribution Gaps

[Items missing attribution — list each one]

### Indigenous Content Flags

[If applicable]

### Overall Assessment

[ ] Ready to publish (all 🔴 resolved)
[ ] Publish with 🟡 risks acknowledged
[ ] Do not publish (🔴 items remain)

### If Published: Takedown Preparedness

[ ] Takedown email template ready (see protecting-content-au skill)
[ ] Platform DMCA/complaint process known
[ ] Evidence of creation/publication date preserved
```

## Edge Cases to Flag

- **Satire/parody:** you're using copyrighted material for humour. s41A covers this but it's the least tested fair dealing category. Flag as 🟡 even if it feels safe.
- **"It's on the internet"** — not a defence. Flag content scraped from the web without licence.
- **Stock images with unclear licence** — if the user doesn't have a receipt/licence record, flag as 🔴.
- **Screenshots of paywalled content** — reproducing substantial text from behind a paywall. Flag as 🔴.
- **AI-generated content trained on unknown data** — emerging area. Flag as 🟡 with note that Australian law is unsettled.
- **Architectural works / public art** — copyright in buildings and public sculptures exists in Australia. Photos of buildings are generally fine (s65-68), but photos of public art as the main subject may not be.

## Reference

- Human-facing skill: `copyright-publishing-au`
- Copyright Act 1968 (Cth): http://www.austlii.edu.au/au/legis/cth/consol_act/ca1968133/
- Australian Copyright Council factsheets: https://www.copyright.org.au
