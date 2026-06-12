---
name: strata-scan-au
description: >
  Agent-side strata scan — run this against a strata dispute, building issue,
  or OC interaction to identify legal obligations, responsibility allocation,
  and practical remedies. Checks common property vs lot property, OC repair
  duties, by-law breaches, and dispute resolution pathways. Operational scanner,
  not legal education. Use when user says "scan this strata situation", "who's
  responsible for this", "is my OC breaking the law", "check this strata issue".
argument-hint: "[describe the strata dispute/situation to scan]"
---

# Strata Scan — Owners Corporation Disputes (Agent-Side)

## ⚠️ Disclaimer (Must Include in Every Output)

> **This is not legal advice.** I am an AI assistant, not a solicitor or
> barrister. This scan identifies potential issues under Australian strata
> title legislation but is not a substitute for professional legal advice.
> Strata disputes can involve significant property interests and NCAT/VCAT
> proceedings.
>
> I cannot be held liable for any loss or damage arising from reliance on
> this scan. The decision to take action — and the legal strategy — is
> yours, and the liability is yours. If the issue involves significant
> property damage, large levies, compulsory sale, or court proceedings,
> speak to a strata solicitor.

## What This Does

Scans a strata situation for legal issues. Identifies who is responsible,
what duties are breached, what remedies exist, and the practical pathway.
The human-facing `strata-disputes-au` skill explains the law. This skill
flags what needs action.

## Scan Protocol

### Step 1: Identify State and Legislation

- [ ] Which state? → determines legislation, tribunal, and specific provisions
- [ ] NSW: Strata Schemes Management Act 2015, NCAT
- [ ] VIC: Owners Corporations Act 2006, VCAT
- [ ] QLD: Body Corporate and Community Management Act 1997, QCAT
- [ ] Other states: see STRATA_TITLE.md reference

### Step 2: Classify the Property

- [ ] What is the item/area in dispute? (describe physically)
- [ ] Is it common property or lot property?
  - Common = external walls, roof, structure, shared pipes/wiring, common areas
  - Lot = interior of unit, fixtures serving one lot only
  - Check strata plan for specifics — this is determinative
- [ ] If unclear → flag as "needs strata plan check" and state both possibilities

### Step 3: Identify the Legal Duty

Map the problem to the specific statutory duty:

| Issue | NSW Provision | VIC Provision |
|---|---|---|
| OC must repair common property | s106 | s28, s46 |
| OC must insure building | s132 | s54 |
| Owner must not cause nuisance | s153 | s129 |
| By-laws must not be harsh/oppressive | s139(1) | s140 |
| OC may enter lot for inspection/repairs | s108-109 | s58-60 |
| OC must keep accounts | Part 5 | Part 5 |

- [ ] Is the duty **strict** (must do it, no excuses) or **qualified** (reasonable steps)?
  - Repair and maintain → strict duty
  - Noise/nuisance → reasonableness standard
- [ ] Has the duty been breached?

### Step 4: Responsibility Matrix

Map out who is responsible for what:

| Item | Category | Responsible Party | Evidence Needed |
|---|---|---|---|
| [e.g., Roof leak] | Common property | OC — s106 duty to repair | Photos, plumber report |
| [e.g., Interior water damage from leak] | Consequential damage | OC — Ridis principle | Photos, quote for repair |
| [e.g., Own carpet damage] | Lot property (if not caused by common property) | Lot owner | — |

Distinguish between:
- **Source defect** (what caused the problem)
- **Resulting damage** (what was damaged as a result)
- They may have different responsible parties depending on the source

### Step 5: By-Law Scan

If the issue involves by-laws:

- [ ] Is there a by-law (or model by-law) that applies? Check:
  - Noise/nuisance → model by-law 1 (NSW) / rule 1 (VIC)
  - Hard flooring → usually specific by-law requiring approval + acoustic underlay
  - Pets → check OC's by-laws for specific rules
  - Parking → designated parking by-laws
  - Short-term letting → NSW: s137A framework applies
- [ ] Has the by-law been breached? What's the evidence?
- [ ] Is there a notice to comply from the OC?
- [ ] If challenging a by-law: is it harsh, unconscionable, or oppressive?
  (nsW s139(1), VIC s140)
  - *Cooper* [2020] NSWCATAP 96 — blanket pet ban invalid
  - Test: does the by-law go beyond what's necessary for the OC's proper functions?

### Step 6: Notice and Procedure Check

Has proper procedure been followed?

- [ ] Did the owner give the OC written notice of the defect? (Not always required — OC's
  duty is strict — but it affects timing and evidence)
- [ ] Has the OC responded? If so, what did they say?
- [ ] For levy disputes: was the meeting properly convened? Quorum? Proper resolution passed?
- [ ] For by-law enforcement: did the OC issue a notice to comply before going to tribunal?
  Tribunal may not hear a matter if internal steps weren't taken first
- [ ] For renovation refusals: did the OC give reasons? Were they reasonable?

### Step 7: Remedy Identification

For each issue, identify:

| Issue | Remedy |
|---|---|
| OC refusing to repair common property | NCAT/VCAT order under s232 (NSW) or Part 11 (VIC) compelling OC to repair + compensation for consequential damage |
| By-law breach by neighbour | Notice to comply → NCAT/VCAT order for compliance + penalty |
| Unreasonable by-law | NCAT/VCAT order declaring by-law invalid |
| Irregular levy | Challenge validity at NCAT/VCAT |
| Building defects | Expert report → OC commences proceedings against developer (statutory warranty claim) |
| Water damage from common property | OC must fix source + repair resulting lot damage. NCAT/VCAT order if refused |

### Step 8: Urgency Triage

| Urgency | Situation | Action |
|---|---|---|
| 🔴 Urgent | Water actively leaking into lot, safety hazard (loose balcony railing, exposed wiring), fire safety defect | Emergency works — OC can enter without notice. Document everything. Contact strata manager immediately (phone, then confirm in writing) |
| 🟠 High | OC refusing to repair known defect causing ongoing damage | Formal written notice to OC, cite specific statutory duty, set deadline. File NCAT/VCAT if deadline passes |
| 🟡 Medium | Noise complaint, by-law breach, levy dispute, pet issue | Follow standard dispute resolution: written complaint → OC response → mediation → tribunal |
| 🟢 Low | Minor irritations, aesthetic issues, neighbour personality clash | Consider whether legal action is proportionate. Most strata irritations aren't legal problems |

### Step 9: Evidence Checklist

Tell the user what to gather:

- [ ] **Photos and videos** — dated, showing the problem clearly
- [ ] **Correspondence** — all emails, letters, texts with the OC, strata manager, neighbours
- [ ] **Strata plan** — shows what's common property vs lot property (available from Land Registry)
- [ ] **By-laws/rules** — the OC's registered by-laws (not model by-laws — the actual ones)
- [ ] **Noise diary** (if applicable) — dates, times, duration, description
- [ ] **Expert reports** — plumber, engineer, building consultant (for defects, leaks, structural issues)
- [ ] **Quotes** — for repair costs (to quantify your claim)
- [ ] **Levy notices** — to confirm amounts are properly resolved
- [ ] **AGM minutes** — to check whether issues were raised and how the OC responded

### Step 10: Red Flags — Escalate to Solicitor

Flag these immediately:

- The OC is threatening to sell your lot for unpaid levies
- Significant structural defects (cracking, movement, waterproofing)
- The building may be uninhabitable
- Personal injury from a common property defect
- The OC is insolvent or the strata manager has misappropriated funds
- The dispute involves multiple owners on both sides (factional dispute)
- You've been served with NCAT/VCAT proceedings
- The claim value exceeds the tribunal's jurisdictional limit
- The developer has gone into administration/liquidation (building defects)

## Output Format

```markdown
## Strata Scan: [Situation]

**Building/Plan:** [address or strata plan number]
**State:** [NSW / VIC / etc.]
**Urgency:** [🔴 / 🟠 / 🟡 / 🟢]

### Property Classification
| Item | Type | Owner/Responsible |
|---|---|---|
| [e.g., Roof membrane] | Common property | OC |
| [e.g., Living room ceiling] | Lot property — but damaged by common defect | OC (consequential) |

### Breaches Found

| # | Provision | What | Who's in Breach |
|---|---|---|---|
| 1 | s106 (NSW) | OC refused to repair roof leak | OC |
| 2 | s232 (NSW) | Owner entitled to NCAT order | — (remedy provision) |

### Detailed Finding

**1. OC Failure to Maintain Common Property**
   **Facts:** [what happened — factual]
   **Duty:** s106 SSMA 2015 — strict duty to maintain and repair common property
   **Breach:** OC aware of leak since [date], no action taken. No defence available
   **Consequential damage:** Water damage to lot interior — OC liable (Ridis principle)
   **Remedy sought:** Order compelling OC to repair roof + compensation for lot damage

### Responsibility Summary
- OC must: [specific action, statutory basis]
- Owner should: [what to do now]
- Strata manager must: [if they have a role]

### Next Steps
1. **Immediately:** [action — e.g., formal written notice to OC]
2. **If no response within 14 days:** [escalation — e.g., NCAT application]
3. **Evidence to gather now:** [checklist of key items]

### If OC Argues...
- [Likely defence] → [Why it won't work / might work]

### Red Flags
[Any issues requiring solicitor — injury, insolvency, compulsory sale, etc.]

---

**This is not legal advice.** It is a strata dispute risk scan. NCAT/VCAT can
make binding orders but representing yourself in a tribunal hearing requires
preparation. If the stakes are high, get a strata solicitor.
```

## Reference

- `/Users/max/Code/vibelaw/au/reference/STRATA_TITLE.md` — full strata reference
- `/Users/max/Code/vibelaw/au/reference/VCAT_STRATA.md` — Victorian precedents, 5-tier system, causes of action, litigation framework
- `/Users/max/Code/vibelaw/au/reference/AUSTRALIAN_LEGAL_REFERENCE.md`
- `/Users/max/Code/vibelaw/au/reference/PERSONAL_INJURY_NEGLIGENCE.md`
- NSW: Strata Schemes Management Act 2015 — https://www.austlii.edu.au/au/legis/nsw/consol_act/ssma2015242/
- VIC: Owners Corporations Act 2006 — https://www.austlii.edu.au/au/legis/vic/consol_act/oca2006296/
