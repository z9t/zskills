---
name: privacy-review-au
description: >
  Australian privacy and data protection review — DPA, privacy policy, data
  handling against the Privacy Act 1988 (Cth), Australian Privacy Principles
  (APPs), Notifiable Data Breaches scheme, and OAIC guidance. For Australian
  businesses handling personal information. Use when someone says "review
  this privacy policy", "check our DPA", "data protection", "privacy
  compliance", or "APP audit".
argument-hint: "[paste/attach privacy document, or describe what you need]"
---

# Privacy & Data Protection Review (Australia)

## Purpose

Australian privacy law is principles-based (unlike the US sectoral approach)
and applies to most businesses with $3M+ turnover. This skill reviews privacy
documents, data handling practices, and DPAs against Australian requirements,
surfacing gaps before the OAIC does.

**The goal:** catch the things that get Australian businesses in trouble —
inadequate consent, cross-border disclosure without accountability, missing
data breach response plans, and consumer-unfriendly privacy policies.

## Load the Reference

Before reviewing, read:

1. `/Users/max/Code/vibelaw/reference/AUSTRALIAN_LEGAL_REFERENCE.md` →
   Privacy Act 1988 section, APP summary, NDB scheme, OAIC
2. The practice profile at `~/.claude/plugins/config/legal_au/privacy/CLAUDE.md`
   → `## Privacy posture`, `## Data handling`, `## Breach response`

If the practice profile doesn't exist, say:

> I need your privacy posture before I can review. Run the cold-start interview
> or tell me:
> - Your annual turnover (triggers APP entity threshold at $3M)
> - What personal information you collect
> - Whether you send data offshore (and where)
> - Your data breach response plan status
> - Your current privacy policy URL
>
> I'll record these and calibrate the review from there.

## The Review Framework

### 1. APP Coverage Check

First, determine whether the full APPs apply:

- **APP entity threshold:** annual turnover >$3M triggers full obligations
- **Exceptions:** health service providers, credit reporting bodies, TFN
  recipients, and contracted service providers to Commonwealth are covered
  regardless of turnover
- **Small business exemption:** <$3M turnover AND not in an excepted category —
  still need to comply with basic obligations but not all 13 APPs
- If the business is below threshold and not excepted, flag that the review
  is voluntary-best-practice rather than mandatory compliance

### 2. APP-by-APP Quick Check

Run a quick scan against each relevant APP:

| APP | Check | Flag if |
|---|---|---|
| APP 1 (openness) | Privacy policy exists, is accessible, clear | No policy; buried in legalese; not in plain English |
| APP 3 (collection) | Only collecting what's necessary; consent where required | Over-collection; no consent mechanism |
| APP 5 (notification) | Individuals told what's collected, why, who it goes to | No collection notice at point of collection |
| APP 6 (use/disclosure) | Only using for stated purpose; secondary use has consent | Data used for purposes not disclosed |
| APP 7 (direct marketing) | Opt-out offered; not using sensitive info for marketing | No opt-out; marketing using health data |
| APP 8 (cross-border) | Entity remains accountable for offshore disclosures | Data sent offshore without contractual protections |
| APP 10 (quality) | Data is accurate, up-to-date | No correction mechanism |
| APP 11 (security) | Reasonable steps to protect; destroy when no longer needed | No security measures; indefinite retention |
| APP 12 (access) | Individuals can access their data | No access request procedure |
| APP 13 (correction) | Individuals can correct their data | No correction mechanism |

### 3. Notifiable Data Breaches (NDB) Check

Every APP entity must have an NDB response plan. Check:

- **Breach detection capability** — can you tell when a breach happens
- **Assessment procedure** — who assesses whether a breach is "eligible"
  (likely to result in serious harm)
- **Notification timeline** — 30 days from awareness (not discovery) to
  assess and notify if eligible
- **OAIC notification** — required for eligible breaches
- **Individual notification** — required for individuals at likely risk of
  serious harm
- **Statement content** — must include description, kind of information,
  recommendations for individuals

Flag if: no plan exists, plan is generic/template-only, no one is assigned,
the 30-day clock isn't tracked.

### 4. Cross-Border Data (APP 8 Deep Dive)

This is the #1 trap for Australian internet businesses using global cloud
providers, analytics, or AI APIs:

- **APP 8.1:** before disclosing personal information to an overseas recipient,
  the APP entity must take reasonable steps to ensure the recipient does not
  breach the APPs
- **Accountability, not prohibition** — you can send data offshore, but you
  remain on the hook if the recipient mishandles it
- **Standard contractual clauses** — the typical mechanism. Check that DPAs
  with offshore providers contain APP-equivalent protections
- **Cloud providers (AWS, GCP, Azure):** Australian regions exist but check
  whether support/metadata flows cross borders
- **AI/ML APIs (OpenAI, Anthropic, etc.):** sending personal information to
  AI providers is a disclosure — check your DPA and their data processing terms
- **Consent exception:** if the individual consents to the cross-border
  disclosure after being informed that APP 8.1 won't apply, you're exempt
  from the reasonable-steps requirement — but consent must be explicit

### 5. Privacy Policy Review

Australian privacy policies have specific requirements under APP 1:

- **Must include:** kinds of PI collected, how collected, purposes, disclosure
  recipients, cross-border disclosures, access/correction rights, complaints
  process (to OAIC)
- **Plain English:** the OAIC actively enforces this. "Legalese" privacy
  policies get negative attention
- **Consent mechanisms:** cookie banners are increasingly scrutinised —
  pre-ticked boxes and bundled consent are not valid under Australian law
- **Children's data:** no specific age threshold in the Privacy Act, but the
  OAIC expects age-appropriate language and heightened care. The eSafety
  Commissioner has overlapping jurisdiction for under-18s
- **Collection notice at point of collection** — separate from the privacy
  policy. Must appear where the data is actually collected (web form, app
  signup)

### 6. Spam Act 2003 Check

Often overlooked but enforced by ACMA:

- **Commercial electronic messages** need consent (express or inferred)
- **Identification:** sender must be clearly identified
- **Unsubscribe:** functional unsubscribe facility required; must work
  for 30 days after sending
- **Penalties:** ACMA can issue infringement notices and pursue court
  penalties. Not theoretical — ACMA actively enforces

### 7. DPA / Data Processing Agreement Review

When reviewing a vendor's DPA against Australian requirements:

- **APP 8 compliance:** does the DPA contractually bind the processor to
  APP-equivalent standards
- **Subprocessor rights:** does the vendor need to notify/seek consent
  before engaging subprocessors (common in SaaS)
- **Data localisation:** does the DPA specify where data is stored and
  processed — relevant for government contracts and sensitive sectors
- **Breach notification:** does the DPA require the vendor to notify you
  of breaches within a timeframe that lets you meet your 30-day NDB
  obligation
- **Deletion/return:** does the DPA require deletion or return of data
  at contract end — APP 11 requires destruction of unneeded data
- **Audit rights:** can you verify the vendor's compliance — important
  for APP 1 (accountability)

### 8. CDR (Consumer Data Right) Awareness

If the business is in banking, energy, or telecommunications:

- **Consumer Data Right** gives individuals the right to share their data
  with accredited recipients
- Currently live for banking (Open Banking), energy, and expanding
- If the business might become a data holder or accredited data recipient,
  flag this as a separate workstream — CDR is a whole regime beyond the APPs

## Output Format

```markdown
## Privacy Review: [Document / Business Name]

**Date:** [today]
**APP entity:** Yes / No / Below threshold
**OAIC reference:** [Privacy Act 1988, APP X, NDB scheme]

### Executive Summary

[2-3 sentences — overall posture, worst gap, recommended action]

### APP Coverage

| APP | Status | Notes |
|---|---|---|
| [each relevant APP] | ✓ / ⚠️ / ✗ | [specific finding] |

### Priority Issues

**1. [Issue]** — 🔴 Critical
   Finding: [what's wrong]
   Requirement: [APP / NDB scheme / Spam Act reference]
   Fix: [specific action]

**2. [Issue]** — 🟠 Important
   [same structure]

### Cross-Border Data

[Summary of offshore data flows, APP 8 compliance status, DPA gaps]

### Breach Response Readiness

[NDB plan status, detection capability, 30-day clock awareness]

### Recommendations

1. [Fix this first — highest risk]
2. [Fix this second]
3. [Nice to have]

### Next Step

[Specific action — "brief your solicitor", "draft a DPA addendum", "update privacy policy §3"]

---

**This is not legal advice.** It is a compliance gap analysis against the
Privacy Act 1988 (Cth) and OAIC guidance. Have your solicitor review before
acting on it.
```

## Australian vs International Privacy Law

Quick reference for adapting international privacy documents:

| Concept | GDPR (EU) | CCPA (California) | Australia (APPs) |
|---|---|---|---|
| Legal basis | 6 lawful bases | Opt-out sale | Consent + purpose limitation (APP 3, 6) |
| Cross-border | Adequacy + SCCs | N/A | Accountability (APP 8) |
| Breach notification | 72 hours | No specific timeline | 30 days (NDB scheme) |
| Right to erasure | Yes (Art 17) | Delete on request | Limited (APP 11 — destroy unneeded) |
| Data protection officer | Mandatory for many | N/A | Not mandatory (but recommended) |
| Fines | 4% global turnover | $2,500-$7,500/violation | Up to $2.22M for companies (s13G) |
| Children | Under 16 consent | Under 16 opt-in | No specific age (OAIC expects care) |

## Reference

- `/Users/max/Code/vibelaw/reference/AUSTRALIAN_LEGAL_REFERENCE.md`
- Privacy Act 1988 (Cth): https://www.legislation.gov.au/C2004A03712
- OAIC: https://www.oaic.gov.au
- NDB scheme: https://www.oaic.gov.au/privacy/notifiable-data-breaches
- `~/.claude/plugins/config/legal_au/privacy/CLAUDE.md` (practice profile)
