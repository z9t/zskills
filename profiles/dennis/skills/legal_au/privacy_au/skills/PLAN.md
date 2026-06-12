# Privacy & Data Protection — Expansion Plan

**Status:** 1 skill built (`privacy-review`), 5 more needed
**US source:** `privacy-legal` (9 skills)
**AU directory:** `au/skills/privacy_au/` (has privacy-review)
**Reference:** `au/reference/INTERNET_DIGITAL_PRIVACY.md` (covers Privacy Act, APPs, NDB, spam, online safety)
**Priority:** ★★★ — privacy reform is the biggest legislative change coming

## Australian Context

The Privacy Act is under major reform (Privacy Legislation Amendment Bill 2024):
- **Small business exemption** — likely to be removed ($3M turnover threshold going)
- **Fair and reasonable test** — new overarching obligation on data handling
- **Right to erasure** — limited form being introduced
- **Automated decision-making** — new transparency requirements
- **Statutory tort for serious invasion of privacy** — being introduced
- **Children's privacy code** — OAIC developing
- **Notifiable Data Breaches (NDB)** — 30-day assessment, mandatory notification to OAIC + affected individuals
- **APP 8** — cross-border disclosure: Australian discloser remains accountable
- **No GDPR-style DPO requirement** — but OAIC expects privacy governance

## Skills to Build

### Human-Facing

| # | Skill Name | Priority | Notes |
|---|---|---|---|
| 1 | `dpa-review-au` | ★★★ | Data processing agreements — APP 8 cross-border, NDB obligations, contractual subrogation, data breach response coordination |
| 2 | `pia-generation-au` | ★★★ | Privacy Impact Assessment — OAIC template, APP 1.2, NDB scheme triggers, Privacy Act reforms, automated decision-making |
| 3 | `dsar-response-au` | ★★ | Data subject access — APP 12 access rights (30 days), FOI requests (government), limited erasure right (no GDPR-style right), correction (APP 13) |
| 4 | `privacy-triage-au` | ★★ | Use case triage — $3M turnover threshold (changing), health data (s6FA), credit reporting (Part IIIA), TFN data, employee records exemption |
| 5 | `privacy-gap-au` | ★ | Privacy Act gap analysis — reform proposals, comparison with GDPR, sector-specific rules (health, credit, My Health Record) |

## Build Order

1. `pia-generation-au` — most commonly requested privacy skill
2. `dpa-review-au` — every SaaS contract needs it
3. `privacy-triage-au` — quick classification before deep review
4. `dsar-response-au` — operational, growing demand
5. `privacy-gap-au` — strategic, reform-tracking

## Key AU Privacy Traps

- **$3M turnover exemption** — many businesses think they're exempt when they're not (health data, TFN, credit reporting have their own thresholds)
- **Employee records exemption** — private sector employee records exempt from Privacy Act (but not from surveillance device laws, WHS, or Fair Work)
- **APP 8 accountability** — you can't outsource privacy risk. If your cloud provider in Singapore has a breach, YOU are accountable to OAIC
- **NDB 30 days** — starts when you BECOME AWARE, not when you confirm. "Aware" means reasonable grounds to suspect. Don't wait for confirmation
- **No GDPR "legitimate interest"** — AU uses consent + other APP exceptions. Direct marketing has its own rules (APP 7)
- **Political parties exempt** — controversial, likely changing
- **State government** — covered by state privacy laws (PPIPA in NSW, PDP Act in VIC), not the federal Privacy Act
