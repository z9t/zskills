---
name: copyright-tech-scan-au
description: >
  Agent-side copyright scan for tech and software projects. Run this against
  a codebase, repo, or software product before launch or publication. Checks
  third-party code, open source licence compliance, API reimplementation risk,
  AI-generated code status, and platform liability exposure. Includes US
  comparison flags. Load when user says "check my codebase for copyright
  issues" or "pre-launch IP scan for my software."
argument-hint: "[point at repo/codebase, or describe the software product]"
---

# Copyright Tech Scan — Pre-Launch (Agent-Side)

## ⚠️ Disclaimer (Must Include in Every Output)

> This is not legal advice. I am an AI, not a solicitor or barrister.
> This scan identifies potential copyright issues in software based on the
> Copyright Act 1968 (Cth) and Australian legal principles, with US
> comparison where relevant. It is not a substitute for professional legal
> advice. Copyright in software is fact-specific and Australian case law on
> APIs, AI-generated code, and open source enforcement is sparse. If the
> software has significant commercial value or potential litigation risk,
> have it reviewed by an Australian IP solicitor.
>
> I cannot be held liable for any loss or damage arising from reliance on
> this scan. Even if I express confidence in an assessment, that confidence
> is probabilistic — it reflects pattern matching against legal principles,
> not professional legal judgment.

## What This Does

Scans a software project for copyright risks before launch or publication.
Identifies third-party code, open source licence conflicts, API
reimplementation issues, AI-generated code concerns, and platform liability
gaps. The human-facing `copyright-tech-au` skill explains the law. This
skill flags the risks.

## Scan Protocol

### Step 1: Inventory All Third-Party Code

For the codebase, identify every instance of:

- [ ] **Copied code** — from Stack Overflow, GitHub repos, blog posts,
  documentation examples, tutorials
- [ ] **Open source dependencies** — every package/library with its licence
  (MIT, GPL, Apache, BSD, CC, etc.)
- [ ] **Forked/modified open source code** — any code taken from an OSS
  project and modified
- [ ] **API implementations** — any reimplementation of a third-party API
  (REST, library interface, protocol, SDK)
- [ ] **Vendored/inlined dependencies** — code copied into the repo rather
  than referenced as a dependency
- [ ] **AI-generated code** — from Copilot, ChatGPT, Codex, or other AI
  coding tools
- [ ] **Snippets with unclear provenance** — any code the developer can't
  identify the source of
- [ ] **Configuration/data files** — JSON, YAML, CSV that may embed
  third-party content

### Step 2: Classify Each Item

For each item, determine the risk category:

**🟢 LOW — clearly licensed or original**
- Your own original code written by your team
- MIT, BSD, Apache 2.0 licensed dependencies with attribution included
- CC0/public domain code
- Standard library imports
- Trivial/single-line code that is purely functional (may not meet the originality threshold)

**🟡 MEDIUM — needs attention or carries conditions**
- GPL/LGPL/AGPL dependencies → check if your licence is compatible and
  whether you're distributing your code (GPL triggers on distribution)
- CC-BY-SA code → attribution given? Share-alike understood?
- AI-generated code with unclear authorship → unsettled law in Australia
- Reimplementation of an API from documentation → uncertain, Oracle v
  Google is US only
- Stack Overflow code → CC-BY-SA, attribution required, share-alike may apply
- Code with missing or unclear licence file
- Proprietary code modified from an open source original → check licence
  compliance

**🔴 HIGH — likely infringement, needs resolution before launch**
- Copied proprietary code without permission
- GPL code in a closed-source product being distributed to customers
- Scraped and republished code from another website/service
- APIs reimplemented from decompilation or reverse engineering without
  s47D compliance
- Code with known "all rights reserved" or proprietary licence but no
  permission to use
- Vendored dependencies with incompatible licences and no attribution

### Step 3: Licence Compatibility Matrix

Build a quick compatibility check using this simplified matrix:

| Your Licence | Can include MIT? | Can include GPLv2? | Can include GPLv3? | Can include Apache 2.0? |
|---|---|---|---|---|
| **MIT** | ✅ | ⚠️ Your project becomes GPL if distributed | ⚠️ Same | ✅ |
| **GPLv2** | ✅ | ✅ | ❌ (v2/v3 incompatible) | ❌ (patent grant) |
| **GPLv3** | ✅ | ❌ (v2/v3 incompatible) | ✅ | ✅ |
| **Apache 2.0** | ✅ | ⚠️ Your project becomes GPLv3 if distributed | ⚠️ Same | ✅ |
| **Proprietary** | ✅ | 🔴 Cannot distribute without source release | 🔴 Same | ✅ |
| **AGPLv3** | ✅ | ❌ | ❌ (unless GPLv3+) | ✅ |

**Flag Rule:** Any 🔴 in the matrix = stop, report, and recommend either
removing the dependency or changing your licence (if possible).

### Step 4: AI-Generated Code Assessment

For any AI-generated code in the project:

- [ ] **Which tool generated it?** (Copilot, ChatGPT, Codex, Claude, etc.)
- [ ] **What was the prompt?** Can the developer demonstrate creative input?
- [ ] **Was the output substantially modified?** The more human editing, the
  stronger the authorship claim
- [ ] **Is there training data risk?** Copilot trained on public repos —
  some of that code was GPL/CC-BY-SA. A US class action is ongoing. Under
  AU law, this is completely unsettled.
- [ ] **Can the developer prove they wrote it?** If challenged, who claims
  authorship?

**Risk flag:** AI-generated code in Australia has uncertain copyright
status. If the code is core to the product and commercially valuable,
flag it. Recommend documentation of human creative input (prompts,
design decisions, edits) to strengthen any future authorship claim.

### Step 5: API Reimplementation Check

If the project reimplements a third-party API:

- [ ] **What API?** Identify the original (Google Maps, Stripe, Twitter, etc.)
- [ ] **How was it reimplemented?**
  - From public documentation → 🟡 medium risk. Oracle v Google is US-only.
  - From decompilation or reverse engineering → check s47D compliance
  - From reading the original source code → 🔴 high risk unless licensed
- [ ] **How much was copied?** Only function signatures? Parameter names?
  The more code-level copying, the higher the risk
- [ ] **Is there an alternative?** Could the same functionality be achieved
  with a different API design? If yes, flag the choice to copy.

### Step 6: Attribution Gaps

Australian moral rights require attribution. For every third-party item:

- [ ] Is the author identified? (NOTICE file, licence headers, CREDITS)
- [ ] For MIT/Apache licensed code: licence text + copyright notice included?
- [ ] For CC-BY code: author, licence, and link to licence included?
- [ ] For Stack Overflow code: link to the specific answer?

**Flag:** missing attribution = 🟡 (moral rights breach under s193-195,
even if the licence doesn't require attribution).

### Step 7: Platform/Publication Risk

- [ ] **Distribution model:** SaaS (no code distribution) vs binary
  distribution vs source distribution
  - GPL only triggers on distribution — SaaS "loophole" exists under AU
    law (as in US) unless AGPL
- [ ] **App store distribution:** Apple App Store / Google Play — both
  have their own IP terms. Flag any GPL code → likely incompatible
- [ ] **User-uploaded code:** If the platform hosts user code (like
  GitHub, Replit, code sandbox), you need DMCA-style compliance.
  Australia has NO equivalent of the DMCA safe harbour for code
  platforms (Copyright Act ss116AA–116AJ only cover ISPs).
- [ ] **Takedown procedure:** Does the platform have a documented
  copyright complaint process? If not → 🔴 flag

## Output Format

```markdown
## Copyright Tech Pre-Launch Scan

**Project:** [name / repo path]
**Scanned:** [timestamp]
**Total third-party items:** [N]

### Risk Summary

| Risk | Count |
|---|---|
| 🔴 High | [N] |
| 🟡 Medium | [N] |
| 🟢 Low | [N] |

### Dependency Licence Matrix

| Package | Version | Licence | Your Licence | Compatible? |
|---|---|---|---|---|
| [name] | [ver] | MIT | Proprietary | ✅ |
| [name] | [ver] | GPLv3 | Proprietary | 🔴 |

### Items Requiring Action

**🔴 HIGH — must resolve before launch**

1. **[Item]:** [description]
   - **Risk:** [why it's high — e.g. "GPLv3 lib in closed-source product"]
   - **Fix:** [remove and replace, open-source your project, get commercial
     licence from author, or confirm you won't distribute (SaaS only)]

**🟡 MEDIUM — consider resolving**

1. **[Item]:** [description]
   - **Risk:** [why it's medium]
   - **Option A:** [fix it]
   - **Option B:** [accept and document — e.g. "AI code: maintain prompts
     and edit log as evidence of human authorship"]

### Attribution Gaps

[Items missing attribution — list each one with the required fix]

### AI-Generated Code Register

| File/Module | Tool | Human Creative Input Documented? | Risk |
|---|---|---|---|
| [path] | Copilot | Yes — prompt log at [...] | 🟡 |
| [path] | ChatGPT | No | 🟡 — document now |

### API Reimplementation Register

| API | Implementation Method | Risk | Notes |
|---|---|---|---|
| [Stripe API] | From docs | 🟡 | Oracle v Google US-only, AU position uncertain |

### Platform Risk (if applicable)

- [ ] Distribution model: [SaaS / binary / source / app store]
- [ ] GPL trigger: [yes/no — does the model distribute code?]
- [ ] User code hosting: [yes/no — if yes, what's the takedown process?]

### Overall Assessment

[ ] Ready to launch (all 🔴 resolved)
[ ] Launch with 🟡 risks acknowledged and documented
[ ] Do not launch (🔴 items remain)

### AU vs US Risk Differential

[For any item where US law would give a different answer — flag it]

| Item | AU Risk | Would US Risk Be Lower? | Reason |
|---|---|---|---|
| API reimplementation | 🟡 | Yes — fair use (Oracle v Google) | AU has no fair use, Oracle v Google not binding |
| Code from Copilot | 🟡 | 🟡 similar | Both jurisdictions unsettled |
```

## Reference

- Human-facing skill: `copyright-tech-au`
- Copyright Act 1968 (Cth): http://www.austlii.edu.au/au/legis/cth/consol_act/ca1968133/
- IceTV v Nine Network [2009] HCA 14
- Data Access v Powerflex [1999] HCA 49
- DMCA §512: 17 USC §512
- 17 USC §107 (US fair use)
