---
name: nda-review-au
description: >
  Australian NDA triage — GREEN / YELLOW / RED fast sort for inbound
  confidentiality agreements under Australian law. Built for Australian
  businesses and in-house teams. Replaces US-centric NDA review with
  Australian governing law, restraint of trade, and regulatory context.
  Use when someone says "NDA review", "check this NDA", "confidentiality
  agreement", or "can I sign this".
argument-hint: "[paste or attach NDA]"
---

# NDA Review (Australia)

## Purpose

Most inbound NDAs are fine. A few have landmines. This skill sorts them in under
a minute so the solicitor only reads the ones that matter.

**The goal:** a GREEN NDA should need nothing more than a signature. A YELLOW
needs a lawyer's eyes on one or two specific things. A RED stops before anyone
wastes time.

**Australian context applies throughout.** Governing law defaults to the
jurisdiction in the practice profile. Restraint of trade analysis follows
Australian common law (narrower than US — non-competes and non-solicits face
stricter reasonableness tests). Privacy obligations reference the Australian
Privacy Act 1988 (APPs) and the Notifiable Data Breaches scheme. Consumer
protections reference the Australian Consumer Law (Schedule 2, Competition and
Consumer Act 2010).

## Load the reference

Before triaging anything, read:

1. `/Users/max/Code/vibelaw/reference/AUSTRALIAN_LEGAL_REFERENCE.md` —
   the canonical Australian legal reference (legislation, regulators, terminology)
2. The practice profile at `~/.claude/plugins/config/legal_au/commercial/CLAUDE.md`
   → `## Playbook` → `NDA triage positions`

If the practice profile doesn't exist yet, say:

> I need your team's NDA playbook before I can triage. Run the cold-start
> interview to set it up, or tell me your default positions on:
> - Preferred governing law (NSW / Victoria / Commonwealth / flexible)
> - Mutual vs one-way NDAs — when is each acceptable
> - Maximum term and survival period
> - Restraint of trade tolerance (non-solicit, non-compete)
> - Any "never accept" terms
>
> I'll record them and apply them consistently from then on.

## The triage

Classify the NDA into three buckets:

### GREEN — route to signature

The NDA satisfies every position in the team's playbook. No term triggers a RED
flag. GREEN is the only path to signature without solicitor review.

**GREEN requires a configured playbook.** Do not issue GREEN against defaults.
YELLOW is the right call when positions are missing — it surfaces to a human.

**Output:**

```markdown
## NDA Triage: [Counterparty]

GREEN — route to signature

### Executive Summary
No red flags identified under the playbook. Route for signature.

| Check | Status | Notes |
|---|---|---|
| Governing law | [NSW / Vic / etc.] | Matches profile |
| Mutuality | Mutual / One-way | [details] |
| Term + survival | [N] years + [N] years | Within limits |
| Restraints | None / Acceptable | [details] |
| Carveouts | All present | Standard |
| Privacy / data | [notes] | |

**Next step:** Route for signature.
```

### YELLOW — solicitor review needed

One or more terms deviate from the playbook but aren't categorical deal-breakers,
OR a term appears the playbook doesn't address. Surface each item individually.

**Output:**

```markdown
## NDA Triage: [Counterparty]

YELLOW — solicitor review

### Items for review

**1. [Issue]** — Clause [X]
   What: [one line]
   Why flagged: [which playbook position, or "playbook silent"]
   **Risk:** [🔴/🟠/🟡/🟢]  **Biz impact:** [details]
   Suggested resolution: [accept / push back / our paper]

### Everything else passes

| Check | Status |
|---|---|
| [checks that passed] | ✓ |

**Next step:** Discuss flagged items with [GC / solicitor], then route.
```

### RED — stop, talk to a solicitor first

The NDA hits a "never accept" position, or the structure is incompatible with
the team's posture (e.g., one-way NDA where mutual is required; perpetual term;
governing law in a jurisdiction the team won't accept).

**Output:**

```markdown
## NDA Triage: [Counterparty]

RED — do not sign, escalate to solicitor

### Critical issues

**1. [Issue]** — Clause [X]
   > "[exact quote]"
   Why this is a problem: [specific risk; cite playbook position]
   **Risk:** 🔴  **Biz impact:** [details]
   Recommended response: [use our paper | push back | walk]

**Next step:** Escalate to [GC / named solicitor]. Do not proceed.
```

## Australian-Specific Checks

These checks fire on every NDA review, regardless of what's in the playbook.
They're jurisdiction-specific — they wouldn't appear in a US playbook.

### Governing law and jurisdiction

The counterparty's choice of governing law matters more in Australia than it
might in the US. Key considerations:

- **NSW and Victoria** are the standard commercial jurisdictions. Either is
  generally acceptable unless the playbook says otherwise
- **Foreign governing law** (Delaware, New York, English) in an all-Australian
  deal is unusual — ask why
- **Exclusive vs non-exclusive jurisdiction** — exclusive locks you into their
  court. Non-exclusive preserves your ability to sue in your home jurisdiction
- **Costs follow the event** in all Australian courts — loser pays. This changes
  the risk calculus if you're the smaller party

### Restraint of trade (non-compete / non-solicit)

Australian courts take a narrower view of restraints than US courts:

- **Reasonableness test:** restraints must be reasonable in scope, geography,
  and duration to protect a legitimate business interest. Overbroad = void
- **Non-competes in NDAs are unusual** and often unenforceable unless genuinely
  ancillary to protecting confidential information
- **Non-solicits** (employees, customers) are more likely enforceable but still
  subject to reasonableness
- **Cascading clauses** (if 12 months is unreasonable, 6 months; if 6, 3) are
  common Australian drafting to survive reasonableness review
- If the NDA has a broad non-compete, flag it RED — these don't belong in NDAs
  and are a signal the counterparty is overreaching

### Privacy Act 1988 / APPs

If the NDA involves personal information:

- **APP 8 (cross-border disclosure):** if data is being sent offshore, the
  Australian discloser remains accountable. Check if the NDA acknowledges this
- **NDB scheme:** check if data breach notification obligations are addressed
- **OAIC** is the regulator — counterparties may reference "Privacy Commissioner"
  instead of OAIC (the older term)
- If the NDA involves health data or credit reporting data, additional rules apply

### Australian Consumer Law (ACL)

NDAs with individuals (not companies) may engage the ACL:

- **Consumer guarantees cannot be excluded** — if the NDA tries to exclude
  statutory consumer guarantees, it's void to that extent
- **Unfair contract terms** (s23-28 ACL) apply to small business contracts
  (≤100 employees or <$10M turnover) — including NDAs
- If the NDA is between a large company and a small business/individual, check
  for one-sided terms that could be void under the UCT regime

### Electronic Transactions Act

- **Electronic signatures** are valid in Australia (Electronic Transactions Act
  1999). The NDA doesn't need wet ink unless one party specifically requires it
- Some government counterparties still require wet ink — check

## Counterparty Context

**Large counterparty (ASX 200, government, multinational):** generally won't
negotiate NDAs. Calibrate — is the RED flag a genuine deal-breaker or just
"different from our form"? If the business relationship matters, escalate the
decision.

**Startup / small business:** will usually accept your paper. If their NDA has
issues, the fastest path is often "let's use ours" rather than redlining theirs.

**Government:** Commonwealth and state government NDAs often have additional
requirements (privacy, security, FOI acknowledgement). Don't redline these out
without checking — they're often non-negotiable.

## What This Skill Does Not Do

- It does not provide legal advice. It sorts and surfaces.
- It does not draft an NDA. If the answer is "use our paper," pull the form.
- It does not make the call on YELLOW items. It surfaces them for a solicitor.
- It does not guarantee enforceability. Australian restraint of trade law is
  fact-specific — a court decides reasonableness.

## Reference

Load before using this skill:
- `/Users/max/Code/vibelaw/reference/AUSTRALIAN_LEGAL_REFERENCE.md`
- `~/.claude/plugins/config/legal_au/commercial/CLAUDE.md` (practice profile)
