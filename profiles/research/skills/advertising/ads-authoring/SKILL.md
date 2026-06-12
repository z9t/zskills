---
name: ads-authoring
description: >
  Cross-platform ad authoring skill for turning strategy and creative direction into
  structured ad copy, briefs, scripts, RSA assets, UGC prompts, landing-page message
  match, and testing matrices for Google, Meta, LinkedIn, TikTok, Reddit, YouTube,
  and display.
version: 1.0.0
metadata:
  hermes:
    tags: [advertising, ad-copy, creative, paid-ads, google-ads, meta-ads, linkedin-ads, tiktok-ads, reddit-ads]
---

# Ads Authoring

Use this skill when the user needs ad copy, creative briefs, ad variants, platform-specific executions, landing-page message match, or a structured creative test matrix.

This skill assumes the strategic direction may come from `ads-creative-director`, but it can also work from a rough user note, product URL, campaign brief, or previous ad performance.

## Core rule

Do not produce generic “high-converting” copy. Produce platform-native variants tied to specific hypotheses.

Each ad variant should answer:
- Who is this for?
- What belief, pain, desire, objection, or intent are we targeting?
- What proof makes the claim credible?
- What action should the user take?
- What will this variant teach us?

## Required intake

Extract or ask for:
- offer/product
- target audience
- platform(s)
- funnel stage
- conversion goal
- proof assets
- brand voice constraints
- prohibited claims or regulated category concerns
- existing winners/losers if available

If the user says “just make ads from this URL,” infer the first draft and include assumptions.

## Authoring workflow

1. Brief compression
   Summarize the offer, audience, and conversion job in 5 bullets.

2. Message architecture
   Build a map of:
   - pains
   - desired outcomes
   - objections
   - proof assets
   - urgency / trigger events
   - differentiation

3. Variant taxonomy
   Generate variants by angle, not synonym swaps:
   - pain-led
   - outcome-led
   - proof-led
   - objection-led
   - comparison-led
   - mechanism-led
   - contrarian/educational
   - social proof
   - offer/urgency
   - creator/demo/story

4. Platform formatting
   Convert winning angles into each platform’s native format.

5. Testing matrix
   Attach hypothesis, primary metric, secondary metric, and minimum read condition.

## Platform patterns

### Google Search / RSA
Produce:
- 12-15 headlines grouped by angle
- 4 descriptions
- path suggestions
- keyword intent group
- landing-page message match
- negative keyword watchouts

Rules:
- Match search intent precisely.
- Include qualifiers when needed to reduce bad clicks.
- Use proof and specificity over cleverness.
- Do not stuff every headline with the same claim.

### Google Performance Max / Display
Produce:
- asset group theme
- audience signal assumption
- image/video brief
- short headlines
- long headlines
- descriptions
- CTA
- landing page recommendation

Rules:
- Keep asset groups coherent by audience/use case.
- Avoid mixing unrelated creative hypotheses.

### Meta
Produce:
- primary text variants
- headlines
- descriptions
- UGC brief
- static image brief
- short video script
- angle label

Rules:
- Prioritize concept diversity.
- Make first line stop the scroll.
- Pair text and creative; do not treat image as decoration.

### LinkedIn
Produce:
- role-specific variants
- business outcome framing
- proof-led copy
- lead gen form copy if applicable
- document/ad creative outline if applicable

Rules:
- Be specific about role, business pain, and buying committee.
- Avoid consumer hype.
- Use credible proof and professional language.

### TikTok
Produce:
- 5 hook options
- 3 short creator scripts
- shot list
- on-screen text
- caption
- creator notes
- do/don’t list

Rules:
- Show the problem visually in the first seconds.
- Use natural spoken language.
- Avoid polished brand-deck tone.
- Design for rapid concept testing, not one perfect hero video.

### Reddit
Produce:
- post-style ad copy
- comment-aware response notes
- community fit notes
- claims/proof note
- title variants

Rules:
- Sound useful, specific, and non-corporate.
- Avoid fake authenticity.
- Respect subreddit/community norms.
- Lead with problem context or practical value.

### YouTube
Produce:
- skippable ad hook
- 15s script
- 30s script
- bumper concept
- visual proof moments

Rules:
- Put the tension and brand relevance early.
- Do not bury the offer after a long cinematic opening.

## Claims and compliance

Mark each strong claim as one of:
- Proven: supported by provided evidence
- Plausible: likely but needs source before launch
- Risky: should not run without legal/client approval
- Forbidden: do not use

Never fabricate reviews, awards, results, certifications, scarcity, guarantees, or customer logos.

Personalization and AI-generated creative need extra gates:
- do not infer or target sensitive traits from user data
- keep audience sources, consent, and suppression lists explicit
- flag political, health, finance, employment, housing, credit, and other regulated categories before launch
- disclose or route AI-generated/creator-like assets according to platform and client policy
- prefer cohort/segment relevance over creepy one-to-one persuasion

## Eval gates

Pass only if each ad set includes angle labels, hypothesis, proof need, primary metric, minimum-read condition, platform-native format, and claim status. Fail if variants are synonym swaps, unsupported claims are launch-ready, Reddit/TikTok/LinkedIn tone is flattened into generic ad copy, or personalization ignores privacy/policy constraints.

## Output format

Default:
- Assumptions
- Message architecture
- Platform-ready ads
- Creative briefs/scripts
- Test matrix
- Claims requiring proof
- Recommended next tests

## Quality checklist

Before finalizing:
- Does each variant have a distinct angle?
- Is the copy native to the platform?
- Is the claim/proof relationship explicit?
- Is TikTok written like spoken creator content?
- Is Reddit written with community respect?
- Is Google intent-aligned?
- Is LinkedIn business-specific?
