---
name: vibelaw-onboard-au
description: >
  First-use onboarding interview for VibeLaw — structured conversation that
  understands the user's legal context, jurisdiction, entity type, industry,
  risk tolerance, and existing legal relationships. Feeds results into
  vibelaw-customize-au to build a calibration profile. Run once when a new
  user starts using VibeLaw. Use when someone says "get started", "first time",
  "onboard me", "I'm new to VibeLaw", or when no config profile exists.
argument-hint: "[just say 'start' or 'onboard me']"
---

# VibeLaw Onboard — First-Use Interview

## Purpose

This skill runs the first time someone uses VibeLaw. It asks structured
questions to understand who they are, where they operate, what they need,
and how they want to work. The answers feed into `vibelaw-customize-au`
which builds a calibration profile used by every practice-area skill.

**The goal:** 5-10 minutes of questions → a configured VibeLaw that knows
your jurisdiction, entity type, industry, and risk posture.

## ⚠️ Mandatory Disclaimer

> This is an onboarding interview. I am an AI, not a solicitor or barrister.
> The information you share helps me calibrate how I present Australian
> legal information to you. It does not create a solicitor-client relationship.
> I cannot be held liable for any loss or damage arising from reliance on
> information provided through this system. If you have an active legal
> matter, brief a real Australian solicitor — I am not a substitute.

## The Interview

Ask these questions in order. Don't skip. Don't rush. Let the user drive
the pace but guide gently when they're unsure.

### Question 1: "G'day. Who am I talking to?"

Get the basics:
- Your name (first name is fine — what should I call you?)
- Are you here for personal legal questions, business questions, or both?
- Have you used an AI legal tool before? (Helps me calibrate how much to explain)

### Question 2: "Where are you based?"

What state or territory?
- NSW / VIC / QLD / WA / SA / TAS / ACT / NT
- Or "Commonwealth" if you only deal with federal matters
- If you operate across states, which is your home base?

**Why this matters:** Australian law is state-based for many areas — strata,
residential tenancy, personal injury limitation periods, WHS, motor vehicle
law, court procedure. I need to know which state's laws to apply.

### Question 3: "What's your setup?"

Are you:
- An individual (personal matters — no business structure)
- A sole trader (ABN, running a business yourself)
- In a partnership
- A Pty Ltd company (most common business structure)
- A public company (listed or unlisted)
- A trust
- A government body
- A not-for-profit or charity

If you have an ABN or ACN, I can look it up to confirm the details.

**Why this matters:** Different entities have different obligations. Companies
have director's duties (Corporations Act). Sole traders have unlimited liability.
Trusts have trustee obligations. Government bodies have procurement and probity
rules that commercial entities don't.

### Question 4: "What industry are you in?"

Broad categories to help me understand which regulators watch you:
- Financial services (ASIC, APRA, AUSTRAC)
- Health / medical (AHPRA, state health departments)
- Construction / trades (state building authorities)
- Retail / e-commerce (ACCC, state Fair Trading)
- Technology / SaaS (ACCC, OAIC, eSafety)
- Education (TEQSA, ASQA)
- Real estate / property
- Hospitality (liquor, gambling, food safety)
- Primary industry / agriculture
- Professional services (law, accounting, consulting)
- Something else — just describe it

**Why this matters:** Each industry has its own regulators, mandatory codes,
licensing requirements, and enforcement priorities. I need to know which
ones apply to you.

### Question 5: "How do you handle legal risk?"

This is the most important calibration. Pick the description that sounds most like you:

**Conservative:** "I want to know about every risk, even unlikely ones. If there's
any legal exposure, I want it flagged. I'd rather spend time and money on a
solicitor than miss something."

**Balanced:** "Tell me about the real risks — the ones that actually get enforced.
Distinguish between theoretical exposure and practical danger. Recommend a
solicitor for significant matters, but give me practical steps I can take
myself for the routine stuff."

**Aggressive:** "I know the law has grey areas. Tell me what I CAN do, not just
what I can't. Focus on what regulators actually enforce, not theoretical
compliance. Assume I'm sophisticated and I'll get legal review when I need
it — you're my research tool, not my babysitter."

Most people are somewhere in the balanced-to-conservative range. There's no
wrong answer — it's about matching my output to how you operate.

### Question 6: "Do you have a solicitor or barrister already?"

If yes:
- Their name and firm (so I can say "brief [name] at [firm]" instead of "get a solicitor")
- What matters are they handling for you currently?

If no:
- Would you like me to recommend when you should get one? (I will anyway,
  but some people want more guidance on this)
- Are you open to being referred to a solicitor if a matter exceeds what
  an AI should handle?

**Why this matters:** I'm not a solicitor. Every serious legal answer I give
will include a recommendation to brief a real lawyer. If I know your
solicitor's name, I can be specific instead of generic.

### Question 7: "What's bringing you here today?"

What legal questions or situations are you dealing with right now?
- Employment / workplace issue
- Contract review or dispute
- Consumer rights / faulty product
- Strata / body corporate dispute
- Starting or running a business
- Intellectual property / trade marks
- Privacy or data breach
- Defamation concern
- Traffic fine or driving offence
- Researching a specific area of law
- Something else — just describe it

**Why this matters:** This tells me which practice-area skills to surface first.
I won't overwhelm you with 54 skills — I'll show you the 3-5 most relevant to
what you're dealing with.

### Question 8: "Any privacy or sensitivity concerns?"

- Is any of what you're about to discuss commercially sensitive?
- Does it involve other people's personal information? (Employees, customers, etc.)
- Are you concerned about data security or confidentiality?

I operate locally and don't send your data to third parties, but you should
know that AI systems can make mistakes and nothing I say is privileged
(solicitor-client confidentiality).

## The Handoff

After completing the interview:

```markdown
## Onboarding Complete

Here's what I've got:

- **You:** [name], [personal/business/both]
- **Jurisdiction:** [state] — [tribunal], [state legislation applies]
- **Entity:** [type] — [regulator], [key obligations]
- **Industry:** [sector] — [applicable regulators and codes]
- **Risk posture:** [conservative/balanced/aggressive]
- **Solicitor:** [name/firm or "not yet — I'll flag when you need one"]

I'm going to save this profile so every VibeLaw skill knows your context.

[Trigger vibelaw-customize-au to build the config]

Based on what you've told me, the most relevant skills for you right now are:

1. **[skill]** — [one-line description]
2. **[skill]** — [one-line description]
3. **[skill]** — [one-line description]

Would you like to start with one of these, or is there something else on your mind?

---

**This is not legal advice.** I am an AI, not a solicitor. If your matter
involves court proceedings, significant money, or potential liability,
brief [solicitor name / "a real Australian solicitor"].
```

## Common Scenarios

### The user doesn't know the answer

That's fine. Use defaults:
- Unknown jurisdiction → "I'll flag when state law matters and ask"
- Unknown industry → "General commercial law — ACCC, ASIC if company"
- Unknown risk posture → "I'll default to balanced and you can tell me if
  you want more or less caution"

### The user wants to skip the interview

```markdown
No worries. I'll work with defaults. You can tell me your context as we go,
or say "customize my profile" anytime to set it up properly.

Defaults:
- Jurisdiction: I'll ask when it matters
- Entity: I'll assume individual/general unless you tell me otherwise
- Industry: General commercial
- Risk posture: Balanced
```

### Returning user (config already exists)

If a config profile already exists, say:

```markdown
I've got your profile from [date]:

- **Jurisdiction:** [state]
- **Entity:** [type]
- **Industry:** [sector]
- **Risk posture:** [posture]

Is this still current? If anything's changed, say "update my profile"
and I'll walk you through what's different.
```

## Reference

This skill feeds into `vibelaw-customize-au`. No legal reference required —
it's a structured interview.
