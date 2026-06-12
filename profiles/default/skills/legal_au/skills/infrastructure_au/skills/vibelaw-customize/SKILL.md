---
name: vibelaw-customize-au
description: >
  Australian legal AI configuration — sets jurisdiction, entity type, ABN/ACN,
  industry, GST status, risk tolerance, and output preferences. Load once per
  organisation to calibrate all practice-area skills to the user's context.
  Use when setting up VibeLaw for a new user or organisation, or when the
  user's legal context changes (new entity, different state, changed risk posture).
argument-hint: "[optional: describe your organisation — entity type, state, industry, risk tolerance]"
---

# VibeLaw Customize — Australian Legal Configuration

## Purpose

Every practice-area skill in VibeLaw works better when it knows who it's
working for. This skill builds a configuration profile that other skills
read before doing domain work — jurisdiction, entity type, ABN/ACN,
industry, risk posture, and output preferences.

**The goal:** a single source of truth so you never have to repeat "I'm
in Victoria, I'm a Pty Ltd, GST registered, balanced risk tolerance"
every time you switch between practice areas.

## ⚠️ Mandatory Disclaimer

> This is a configuration tool. It does not provide legal advice. I am an
> AI, not a solicitor or barrister. The configuration you choose affects
> how legal information is presented to you but does not constitute a
> solicitor-client relationship. I cannot be held liable for any loss or
> damage arising from reliance on information provided through this system.

## What This Builds

A configuration profile stored at `~/.hermes/profiles/dennis/settings/vibelaw-config.yaml`
(or equivalent workspace path). All VibeLaw practice-area skills reference
this file to understand:

- **Jurisdiction** — which state/territory laws apply, which tribunal
- **Entity type** — individual, sole trader, partnership, Pty Ltd, public company, trust
- **Identifiers** — ABN, ACN, GST status
- **Industry** — for sector-specific regulation
- **Risk posture** — how conservative or aggressive the advice should be
- **Output preferences** — plain English vs formal legal language, format

## The Configuration Framework

### Step 1: Jurisdiction

Which state or territory are you in? This determines:
- State legislation (Fair Trading Acts, residential tenancy, WHS, strata, etc.)
- Tribunal (NCAT, VCAT, QCAT, etc.)
- Court hierarchy and local rules
- Limitation periods (state-based for personal injury)

| Option | State | Tribunal |
|---|---|---|
| NSW | New South Wales | NCAT |
| VIC | Victoria | VCAT |
| QLD | Queensland | QCAT |
| WA | Western Australia | SAT |
| SA | South Australia | SACAT |
| TAS | Tasmania | Magistrates Court (Admin) |
| ACT | Australian Capital Territory | ACAT |
| NT | Northern Territory | NTCAT |
| CTH | Commonwealth (federal matters only) | AAT, FCA |

If you operate across multiple states, pick your primary jurisdiction and note
the others. Skills will flag where state law differs.

### Step 2: Entity Type

What's your legal structure? This affects:
- Which regulators apply (ASIC for companies, not for individuals)
- Director's duties (only for companies)
- GST obligations
- Liability exposure
- Which skills are relevant

| Entity | Key Features |
|---|---|
| **Individual** | Personal matters. No ACN. May have ABN if running a business |
| **Sole trader** | Individual ABN, unlimited liability, simpler tax |
| **Partnership** | Governed by state Partnership Act, joint and several liability |
| **Pty Ltd** | ≤50 non-employee shareholders, most common. ACN required. ASIC regulated |
| **Public company (Ltd)** | Can list on ASX, public fundraising |
| **Trust** | Trustee holds assets for beneficiaries. Discretionary or unit trust |
| **Government** | State or Commonwealth. Different procurement, FOI, probity rules |
| **Not-for-profit** | ACNC registered charity or incorporated association |

### Step 3: Identifiers

- **ABN** (Australian Business Number) — 11 digits. Required if running a business
- **ACN** (Australian Company Number) — 9 digits. Required for companies
- **GST registered** — Yes/No. If yes, GST must be included in pricing advice
- **ACNC registration** — if a charity

I can validate ABNs via the ABR lookup: https://abr.business.gov.au

### Step 4: Industry

Which sector? This triggers sector-specific regulatory checks:

| Industry | Additional Regulators | Key Legislation |
|---|---|---|
| **Financial services** | ASIC, APRA, AUSTRAC | Corps Act Ch7, AML/CTF Act |
| **Health** | AHPRA, state health departments | Health Practitioner Regulation, Privacy Act (health data) |
| **Construction** | State building authorities, QBCC (QLD) | Home Building Act, security of payment |
| **Retail / e-commerce** | ACCC, state Fair Trading | ACL, Spam Act |
| **Technology / SaaS** | ACCC, OAIC, eSafety | ACL, Privacy Act, Online Safety Act |
| **Education** | TEQSA, ASQA, state authorities | ESOS Act, child protection |
| **Real estate / property** | State Fair Trading, land registries | Property law, residential tenancy, strata |
| **Hospitality** | State liquor/gambling authorities, councils | Liquor Act, Food Act |
| **Primary industry** | DAFF, state authorities | Biosecurity, water, environmental |
| **Professional services** | Professional bodies (Law Society, CPA, etc.) | Professional standards legislation |
| **Other / general** | ACCC, ASIC (if company), state Fair Trading | General commercial law |

### Step 5: Risk Posture

How should VibeLaw calibrate its advice?

| Posture | Approach |
|---|---|
| **Conservative** | Flag every risk. Recommend solicitor review for all but trivial matters. Default to "don't do it unless clearly allowed." Suitable for risk-averse organisations, regulated industries, large enterprises |
| **Balanced** | Identify material risks, distinguish real exposure from theoretical. Recommend solicitor review for significant matters. Flag practical mitigations. Suitable for most businesses |
| **Aggressive** | Focus on what CAN be done, not what can't. Flag only high-probability enforcement risks. Assume the user is sophisticated and will get legal review on their own terms. Suitable for experienced operators, startups moving fast |

### Step 6: Output Preferences

| Preference | Options |
|---|---|
| **Language style** | Plain English (default) / Formal legal / Hybrid |
| **Citation format** | AustLII links (default) / AGLC4 / Party name only |
| **Currency** | AUD (default) |
| **Date format** | DD/MM/YYYY (default) |
| **Response length** | Concise (one screen) / Standard / Comprehensive |

### Step 7: Existing Legal Relationships

- Do you have a solicitor? (Name, firm, contact — for referral recommendations)
- Do you have a barrister? (For litigation matters)
- Do you have in-house counsel? (For escalation decisions)
- What matters are they handling currently?

This helps VibeLaw know when to say "brief your solicitor" with specific context
rather than generic advice.

## Output Format

After collecting the configuration, produce:

```yaml
# VibeLaw Configuration — Generated [date]
# Read by all practice-area skills to calibrate jurisdiction, entity, risk

profile:
  jurisdiction: VIC
  entity_type: pty_ltd
  abn: "12 345 678 901"
  acn: "123 456 789"
  gst_registered: true
  industry: technology
  risk_posture: balanced

output:
  language: plain_english
  citation_format: austlii_links
  currency: AUD
  date_format: DD/MM/YYYY

legal_contacts:
  solicitor:
    name: ""
    firm: ""
    contact: ""
  barrister: null
  in_house_counsel: null
  matters: []

# Generated by vibelaw-customize-au
# Update via: "customize my profile" or "update my VibeLaw config"
```

Then confirm:

```markdown
## Configuration Saved

**Jurisdiction:** Victoria — VCAT, VIC Supreme Court, state legislation applies
**Entity:** Pty Ltd — ASIC regulated, director's duties apply (ss180-184 Corps Act)
**ABN:** 12 345 678 901 | **ACN:** 123 456 789 | **GST:** Registered
**Industry:** Technology — ACL, Privacy Act, Spam Act, Online Safety Act
**Risk posture:** Balanced — material risks flagged, practical mitigations recommended

This configuration will now be read by all VibeLaw skills. To change it,
say "update my VibeLaw config" or "customize my profile."
```

## What Changes with Configuration

| Without Config | With Config |
|---|---|
| "Under the Fair Trading Act..." | "Under the Australian Consumer Law and Fair Trading Act 2012 (Vic)..." |
| "You may want to brief a solicitor" | "Brief your commercial solicitor at [firm] — this engages s18 ACL and may attract ACCC attention" |
| "The limitation period is generally 6 years" | "In Victoria, the limitation period for this contract claim is 6 years from the date of breach under the Limitation of Actions Act 1958 (Vic)" |
| Generic risk flags | Risk flags calibrated to your industry and posture |

## Reference

This skill is infrastructure — no legal reference required. It reads from:
- ABR lookup: https://abr.business.gov.au (ABN validation)
- ASIC register: https://connectonline.asic.gov.au (ACN validation, if needed)
- Writes to: `vibelaw-config.yaml` in the user's workspace
