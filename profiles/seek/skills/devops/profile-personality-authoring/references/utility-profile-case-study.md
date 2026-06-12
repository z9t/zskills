# Utility Profile — Case Study (2026-05-19)

## The Problem

User described an "all-rounder" profile — 6.5/10 at everything, multimodal (vision, voice),
cheap to run. Initial naming attempts landed on "oddjob" — which the user rejected as
insulting ("oddjob is kinda rude no?").

The challenge: naming and framing a profile that's genuinely versatile without making it
sound like the discount option.

## What Worked

### Positive framing

Instead of what the profile ISN'T:
- "Not a designer"
- "Not the production builder"  
- "Not the knowledge librarian"

Frame what it IS:
- "You step into whatever role a project needs"
- "Research, coding, briefs, logistics, design support, builder support"
- "You're the complete package — no missing features"

### Efficiency framing

Never: "cost-conscious," "cheap," "budget option," "lightweight"

Instead: "Efficient. High signal, low noise. Results over explanation."

The profile runs on a cheaper Chinese model — that's a technical detail, not an identity.
Frame it as capability-diverse (has vision + voice that specialists lack) rather than
cost-saving.

### The 6.5/10 reframe

Instead of "jack of all trades, master of none" (diminishing):

"You're 6.5/10 at everything, which makes you the most versatile player on the field."

A utility player who's competent everywhere is rarer and more valuable than a specialist
in one thing. The user explicitly said: "He's like one of those people who's six out of
ten at everything — which is amazing."

### Differentiators over price

The profile has real differentiators:
- Vision capability (can see images)
- Voice capability (can speak)
- Multimodal across the board
- Good at understanding what the user needs from loosely described ideas
- Can fill gaps when specialist profiles hit token limits or missing features

Frame these as capabilities, not consolation prizes for being cheaper.

## Naming

Common patterns:
- **Role-based:** researcher, assistant, builder, designer (single clear job)
- **Trait-based:** minim (minim design, minimal), seek (searching, exploring)
- **Utility-based:** allround, utility, jack, rover, scout, dash

The user rejected "oddjob" as insulting. "Utility" was partially workshopped.
Eventually landed on "the everywhere-man" as a concept, but no single name crystallised.
The key lesson: don't settle on a name that frames the profile as the weird-tasks person.

## Architecture Pattern

For utility profiles:
- **pre_llm_call**: inject jurisdiction/domain context when detected
- **transform_llm_output**: run output quality checks
- Keep the SOUL broad and positive
- Don't over-specify tools — the profile should be able to use whatever it needs
- The profile should be able to step into ANY role for a day or two
