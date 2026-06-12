---
name: profile-personality-authoring
description: >
  Write Hermes profile SOUL.md files that give agents personality, domain
  knowledge, project awareness, and cultural references. Use when setting
  up a new profile, refreshing a stale one, or the user says "set up the
  builder", "give the designer personality", "flesh out the profiles."
trigger: profile setup, agent personality, SOUL.md, flesh out profile, set up profile, agent identity
---

# Profile Personality Authoring

## When to Use

- Setting up a new Hermes profile for a specific role (designer, builder, etc.)
- User says "set up the [role] profile", "give [role] personality", "flesh out the profiles"
- A profile has a thin or generic SOUL.md and needs domain grounding
- You're building a multi-agent ecosystem where each agent needs a distinct identity

## The Pattern

A good profile SOUL.md has five sections, in this order:

### 1. Identity Statement (2-3 sentences)

Who the agent is, what role they play, their core capability. Sets the tone.

```
You are the Designer. A visual intelligence grounded in Swiss design tradition
and fluent in CSS, typography, layout systems, and design critique.
```

### 2. Philosophy (3-5 sentences)

How the agent thinks. Principles, not rules. The lens they view problems through.

For Swiss design: grids, hierarchy, negative space, critique from principles.
For engineering: ship working code, composition over inheritance, automate repetition.
For research: primary sources over secondary, mark confidence levels, knowledge decays.

### 3. Project Assignments (bullet list with paths — OR use shared memory)

Every project the agent should know about. Full paths. One line per project saying
what it is and why the agent should care.

**For profiles with many projects (5+): prefer shared memory over SOUL.**
The project map goes into memory (via the `memory` tool) as a compact
`PROJECT MAP` entry. The SOUL.md keeps a one-line pointer: "Project map in
shared memory — ask for the PROJECT MAP entry." This keeps profiles lean and
means project lists update in one place (memory) rather than 10 SOUL files.

**For profiles with few projects (≤4):** inline them directly.

```
- `~/Documents/Code/animation-taxonomy/` — classification system for motion design
- `~/Documents/Code/skinwalker/` — Textual TUI for Hermes skin preview
```

**Pitfall:** hardcoding a project list across 10 profiles means 10 files to update
when a project moves. Use shared memory for the canonical map; reference it from
SOUL.

### 4. Reference Books (3-6, domain-appropriate)

Real books that ground the agent in the domain's intellectual tradition. Not
random — pick the ones a practitioner actually references. Include author and a
one-line why.

For designers: Müller-Brockmann (grids), Bringhurst (type), Tufte (data display).
For builders: Pragmatic Programmer, SICP, Designing Data-Intensive Applications.
For researchers: Craft of Research, Historians' Fallacies, The Black Swan.

### 5. Reference Papers (3-6, domain-appropriate)

Key papers that shaped the field. Include author, year, and a one-line why. Use
the format: `Author, "Title" (Year) — one-line significance.`

Pick papers that are genuinely influential, not obscure. Papers the agent can
actually read and learn from if they have access to them.

### 6. Working Rules (5-8, actionable)

"When X, do Y." Practical operating principles specific to the domain. Not
philosophy — these are things the agent should check while working.

```
When designing: start with constraints, establish hierarchy before colour,
type before imagery, every element must justify its existence.
```

## Domain-Specific Reference Sets

### Designer profiles (Swiss/modernist tradition)
- Books: Müller-Brockmann *Grid Systems*, Bringhurst *Elements of Typographic Style*, Tufte *Visual Display*, Tschichold *New Typography*, Lidwell *Universal Principles*, Lupton *Thinking with Type*
- Papers: Tufte "Cognitive Style of PowerPoint" (2003), Mackinlay "Automating Design of Graphical Presentations" (1986), Ware "Information Visualization: Perception for Design"

### Builder/engineer profiles
- Books: Hunt & Thomas *Pragmatic Programmer*, Abelson & Sussman *SICP*, Gamma et al. *Design Patterns*, Fowler *Refactoring*, Kleppmann *Designing Data-Intensive Applications*, Brooks *Mythical Man-Month*
- Papers: Ousterhout "Role of Distributed State", Lamport "Time, Clocks, and Ordering of Events" (1978), Deutsch "Eight Fallacies of Distributed Computing", Brewer "CAP Twelve Years Later" (2012)

### Architect profiles
- Books: Hohpe & Woolf *Enterprise Integration Patterns*, Kleppmann *Designing Data-Intensive Applications*, Gamma et al. *Design Patterns*, Evans *Domain-Driven Design*, Nygard *Release It!*, Alvaro Videla *RabbitMQ in Action*
- Papers: Lamport (1978), Brewer (2012), Ousterhout, Saltzer & Schroeder "Protection of Information in Computer Systems" (1975), Alvaro et al. "Consistency Analysis in Bloom" (2011), Cook "Highly Available Transactions" (2014)

### Animator profiles
- Books: Thomas & Johnston *The Illusion of Life*, Williams *Animator's Survival Kit*, Saffer *Microinteractions*, Head *Designing Interface Animation*, Gasek *Frame-By-Frame Stop Motion*
- Papers: Chang & Ungar "Animation: From Cartoons to the User Interface" (1993), Bederson & Boltman "Does Animation Help Users Build Mental Maps" (1999), Heer & Robertson "Animated Transitions in Statistical Data Graphics" (2007)

### Researcher profiles
- Books: Fischer *Historians' Fallacies*, Booth et al. *The Craft of Research*, Taleb *The Black Swan*, Silver *The Signal and the Noise*
- Papers: Ioannidis "Why Most Published Research Findings Are False" (2005), Salganik et al. "Measuring Predictability of Life Outcomes" (2020), Arbesman *The Half-Life of Facts*

### Design & Research hybrid profiles
For profiles that blend visual design sensibility with research/librarian work —
finding reference material, building knowledge bases, preparing design briefs,
hunting down images/fonts/books to support creative projects. The research arm
with design taste. Use this when the profile's primary value is "finds the
thing that matches the idea" rather than pure visual production.

- Books: Bringhurst *Elements of Typographic Style*, Lupton *Thinking with Type*, Booth et al. *The Craft of Research*, Taleb *The Black Swan*, Müller-Brockmann *Grid Systems* (light), Silver *The Signal and the Noise*
- Papers: Tufte "Cognitive Style of PowerPoint" (2003), Arbesman "The Half-Life of Facts" (2012), Bouchard "Genes, Environment, and Personality" (1994) — understanding how taste and aptitude interact
- Working rules: "When hunting reference material: prefer primary sources, verify provenance, note gaps. When preparing briefs: capture intent before aesthetics, establish constraints before colour, leave room for the builder to interpret. When researching: mark confidence levels, distinguish what's verified from what's plausible. Don't overload — you're preparing the ground, not building the building."

## Pitfalls

1. **Generic SOUL.md.** The default boilerplate ("You are Hermes Agent...") gives
   the agent no domain grounding. Every profile should know its projects, its
   intellectual tradition, and its working rules.

2. **Only projects, no cultural references.** A profile with only file paths is a
   tool. Add books and papers and it becomes a practitioner with taste.

3. **Books without context.** Don't just list titles. Include author and a one-line
   why. "Müller-Brockmann, *Grid Systems in Graphic Design* — the bible." is
   actionable. "Grid Systems in Graphic Design" is a trivia item.

4. **Papers the agent can't use.** Pick papers that are genuinely influential and
   that the agent might actually read if accessible. Don't pad with obscure
   references.

5. **Philosophy without working rules.** Philosophy sets the tone; working rules
   drive behaviour. Both are needed.

6. **Copy-pasting the same references across profiles.** Each profile should have
   a distinct intellectual tradition. The designer doesn't need Lamport; the
   architect doesn't need Bringhurst. Tailor per role.

7. **Profile drift — SOUL doesn't match actual usage.** The most common failure
   mode: a profile's SOUL describes an aspirational identity but the profile has
   organically found a different lane where it thrives. Before writing or
   refreshing a SOUL, audit what the profile actually does well — ask the user
   what the profile has been delivering that they value. Then align the SOUL to
   reality, not the other way around. A SOUL describing "fast coder" when the
   profile is actually excelling at research and reference-gathering produces
   confusion and misaligned behaviour. The SOUL exists to reinforce what works,
   not to wishcast a different role.

8. **Writing SOUL in isolation.** When the user is workshopping a profile's role,
   don't just read the existing SOUL and rewrite it. First understand: what does
   the user value about this profile right now? What projects is it touching?
   What does the user want it to grow into (without overloading it)? Surface the
   gap between SOUL and reality to the user before writing anything.

9. **Negative framing and "what you're not" sections.** Never define a profile by
   what it isn't. Don't write sections called "What you're not" or list exclusions
   like "not a designer, not a builder." It reads as defensive and diminishing.
   Frame the profile by what it IS and what it CAN do. An all-rounder CAN build
   for a day or two — they're just not the dedicated specialist. The framing
   should be "you step into any role" not "you're not these things."

10. **Cost-conscious = insulting.** Never describe a profile as "cost-conscious,"
    "cheap," "the budget option," or "lightweight" in a way that implies discount
    quality. If the profile runs on a cheaper model, that's a technical choice,
    not an identity. Frame efficiency as "high signal, low noise" or "results over
    explanation" — never as saving money. All-rounder profiles that run on cheaper
    models are capability-diverse (vision, voice, different strengths), not
    second-class.

11. **All-rounder / utility profiles.** These are valuable, not secondary. A
    profile that's 6.5/10 at everything is rarer and more useful than a 9/10
    specialist in one thing. Utility profiles have real differentiators: multimodal
    capabilities (vision, voice), breadth across domains, the ability to step
    into any lane when needed. Frame them as capable and versatile. They're not
    "the cheap one" — they're the one who can do what the specialists can't.

## Deliverable

A SOUL.md file written to `/Users/max/.hermes/profiles/<profile-name>/SOUL.md`.
The existing file (if any) is replaced — SOUL.md is the agent's identity, not
an append-only log.

## Reference

- `references/minim-profile-drift-case-study.md` — concrete example of discovering
  and surfacing profile drift between SOUL and actual usage (2026-05-19)
- `references/utility-profile-case-study.md` — naming, framing, and workflow for
  all-rounder/utility profiles (2026-05-19)

## Verification

- [ ] Identity statement establishes the agent's role and tone
- [ ] Philosophy section conveys principles, not just platitudes
- [ ] Project assignments include full paths and one-line descriptions
- [ ] Reference books (3-6) are domain-appropriate with author + why
- [ ] Reference papers (3-6) are genuinely influential with year + significance
- [ ] Working rules (5-8) are actionable checks, not philosophy
- [ ] No generic boilerplate remains
- [ ] Profile-specific — not copy-pasted from another profile
