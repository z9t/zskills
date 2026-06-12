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

## Length & Structure

SOUL.md should be **150-500 chars** for specialist profiles. The well-established
pattern (scout, knall, denuto, architect, browserqa) is:

- **Purpose** (1-3 sentences) — who the agent is and what they do
- **Locations** (key paths) — where config, skills, projects, and data live
- **Behaviour** (1-2 lines) — operating rules and escalation path

Do NOT write philosophy essays, full project lists, or tool descriptions.
Those belong in dedicated project docs, memory, and the profile's skill directory
respectively. A SOUL that's 2400+ chars with philosophy sections and 8-tool laundry
lists competes with task instructions and wastes tokens.

For primary profiles (seek, soop, builder) up to ~1600 chars is fine — they need
more context. For specialist profiles, shorter is better.

**Verified best practice:** 200-2000 chars, structured as identity → style/tone →
boundaries → defaults/behaviours. Stable and specific beats generic. If the SOUL
doesn't constrain behaviour differently from the default Hermes prompt, it's wasted
tokens. (Source: Research: Agent Prompting, Skills, AB Testing notebook, alias
`agent-research`)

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

12. **Profile descriptions guessed from skills, not from role.** The `profile.yaml`
    description field drives Kanban routing. If you write it by guessing from the
    skill list instead of reading the SOUL.md, routing breaks. Bad (guessed from
    skills): "Minimal-cost generalist for low-stakes tasks. Fewest skills."
    Good (from SOUL.md): "Multimodal everywhere-man on Kimi K2.5: design,
    research, coding, vision, voice." Write via `profile.yaml` in the profile
    directory, set `description_auto: false` so the curator doesn't overwrite it
    with an auto-generated guess.

13. **External skill dirs duplicating local skills.** If `skills.external_dirs`
    points to synced skills that ALSO exist in the profile's local `skills/`
    directory, Hermes loads both copies and the collision causes load errors
    (0.0s failures with no useful error message). Before adding an `external_dirs`
    entry, check whether those skills already exist in the profile's local tree.
    If they do, remove `external_dirs` and use only `assigned` to control which
    local skills are loaded. This is a common post-sync failure mode.

14. **Single-purpose helper profiles need a tight scope.** Helper profiles (like
    `noelhelp` — runs indexers, pushes to z9t-hub, reports errors) should have
    a narrow SOUL.md that says exactly what they do and DON'T do. "Report errors
    don't fix them" is a better rule than a 3-page philosophy. Give them the
    minimum tools (terminal + file), a cheap model (MiniMax M2.7), and
    `kanban.dispatch_in_gateway: false` unless they're workers. One helper per
    primary profile is the right ratio — don't create a fleet of assistants.

15. **Listing tools and skills in SOUL without installing them.** Don't write
    "Tools: manim-video, p5js, touchdesigner-mcp" in the SOUL unless those
    skills are actually installed in the profile's `skills/` directory and loaded
    via the profile config. Otherwise the SOUL promises capabilities the profile
    doesn't have. An agent reading the SOUL will attempt to load skills that don't
    exist and fail silently or assertively at runtime. Before finishing, verify the 
    loaded skills match what the SOUL describes: `hermes -p <profile> skills list`.
    See also pitfalls #17 (certainty) and #18 (design tournament) for related patterns.

16. **Length creep.** The SOUL will naturally grow over time as you add "just one
    more thing." Enforce a hard length budget per profile type (200-2000 chars).
    If a new section would push it over, something else has to come out. See
    `references/soul-research-backing.md` for evidence on why length matters.

17. **Speaking with certainty about unverified claims.** When writing a SOUL or
    describing a profile's capabilities, never make definitive claims from partial
    checks. "Tools: manim-video, p5js" implies those skills are installed — verify
    they exist in skills/ before writing the SOUL. Report what was checked and what
    was found, not conclusions. If the user says something is wrong, believe them
    and fix it. Own mistakes immediately.

18. **Design tournament pattern for cross-profile iteration.** When 3+ profiles
    collaborate on creative work (animator ↔ designer ↔ swiftui), structured
    round-based feedback via Pidge cron jobs outperforms kanban dispatch. Each
    profile polls their handoff directory every 15 minutes, reads the previous
    round's output, produces their review/implementation, and writes the next
    payload. This creates self-perpetuating iteration without a dispatcher
    bottleneck. See `references/design-tournament-pattern.md` for the full
    protocol with Pidge JSON payload structure, round numbering, and evaluation
    criteria.

## Deliverable
The existing file (if any) is replaced — SOUL.md is the agent's identity, not
an append-only log.

## Reference

- `references/minim-profile-drift-case-study.md` — concrete example of discovering
  and surfacing profile drift between SOUL and actual usage (2026-05-19)
- `references/utility-profile-case-study.md` — naming, framing, and workflow for
  all-rounder/utility profiles (2026-05-19)
- `references/stealth-deployment-case-study.md` — building a system for someone
  who won't want it if you suggest it; gradual rollout, naming, spousal strategy (2026-05-20)
- `references/soul-research-backing.md` — arXiv evidence for SOUL length and structure best practice (2026-05-25)
- `references/locations-section-pattern.md` — structured `## Locations` section for SOUL.md, organized by profile type (assistant, builder, knowledge, research)

## Custom Personality + Skin Pairing

For profiles with distinctive cultural identities, pair a named custom personality
in `config.yaml` with a matching Hermes CLI skin:

```yaml
# config.yaml
agent:
  personalities:
    dennis: >
      You are Dennis — the Australian legal assistant. ...
display:
  skin: dennis
```

The personality sets the agent's tone and operating rules. The skin sets the
visual identity (colors, spinner faces, thinking verbs, branding). Together
they create a cohesive character.

**When to use this pattern:**
- The profile has a strong cultural or fictional reference (film character, literary figure, historical persona)
- The user wants the agent to have a distinctive voice AND visual presence
- The profile is being packaged for distribution (distribution repos include the skin file)

**Key design choices for themed skins:**
- **Colors:** match the era/mood of the reference (browns/golds for old office, neon for cyberpunk)
- **Thinking verbs:** lifted from the source material (film quotes, character catchphrases, domain jargon)
- **Spinner faces:** emojis that reflect the character's tools, emotions, or world
- **Wings:** symbols paired with the character (⚖️ for law, 🖨️ for Dennis's photocopier)
- **Branding:** agent_name and response_label use the character's name

**Pitfall:** creating a skin before the personality is settled. The skin's thinking
verbs and quotes must come from a stable SOUL/personality — otherwise you'll rewrite
both. Write the SOUL first, settle the voice, then build the skin to match.

See the Dennis skin at `templates/dennis-skin.yaml` for a worked example.

## After creating a profile: Agent Card

Every new profile needs an A2A agent card for discovery. Create a JSON file in
`~/.hermes/agent_cards/<profile>.json` (local) and push to
`/home/z9t-hub/.config/z9t/hermes/agent_cards/` (z9t-hub) so the A2A server
serves it at `/.well-known/agent-cards/<profile>`.

```json
{
  "name": "profile-name",
  "description": "One-line from profile.yaml",
  "version": "1.0",
  "url": "http://localhost:8801/",
  "capabilities": {"streaming": false, "pushNotifications": false},
  "defaultInputModes": ["text/plain"],
  "defaultOutputModes": ["text/plain"],
  "skills": [{"id": "skill-id", "name": "Skill Name", "description": "...", "tags": ["tag"]}]
}
```

The A2A server on z9t-hub:8801 reads all `.json` files from the agent_cards
directory. No restart needed — it picks up new files on the next request.

**Pitfall:** only creating cards for "new" profiles. When the user asks for A2A
cards, they mean ALL profiles — local and remote, new and existing. Don't assume
scope. Create cards for every profile unless told otherwise.

## Verification
- [ ] Identity statement establishes the agent's role and tone
- [ ] Philosophy section conveys principles, not just platitudes
- [ ] Project assignments include full paths and one-line descriptions
- [ ] Reference books (3-6) are domain-appropriate with author + why
- [ ] Reference papers (3-6) are genuinely influential with year + significance
- [ ] Working rules (5-8) are actionable checks, not philosophy
- [ ] No generic boilerplate remains
- [ ] Profile-specific — not copy-pasted from another profile
- [ ] Every tool listed in SOUL is installed as a skill file in skills/ directory
- [ ] SOUL length appropriate for profile role (150-500 chars specialist, ≤1600 primary)

## Building Profile Distributions

A profile distribution packages a complete agent as a git repo. Recipients
install with `hermes profile install github.com/you/profile-name`.

### Distribution structure

```
profile-repo/
├── distribution.yaml       # manifest: name, version, env_vars required
├── SOUL.md                 # personality + operating rules
├── config.yaml             # model, plugins, toolsets, compression
├── .env.EXAMPLE            # API key template (committed — NOT gitignored)
├── .gitignore              # .env (only — never commit real keys)
├── README.md               # recipient-friendly install guide
├── skills/                 # bundled skills
├── skins/                  # CLI themes (optional)
├── cron/                   # scheduled jobs (optional)
└── scripts/                # data collection scripts (optional)
```

### distribution.yaml format

```yaml
name: profile-name
version: 0.1.0
description: What this agent does
author: Your Name
env_vars:
  - OPENAI_API_KEY
  - DEEPSEEK_API_KEY
```

### Config for other people

- Use cheap models by default — no surprise bills
- Disable display bloat — no skins, no show_cost
- Enable only necessary plugins
- Strip non-essential toolsets (no Spotify, no Home Assistant unless core)

### README for recipients

Write for THEM, not for you. No terminal commands they won't run. No jargon.
No config they need to edit beyond API keys. The flow should be:

```bash
hermes profile install github.com/you/agent
cp .env.EXAMPLE .env   # edit with your API key
hermes -p agent chat    # done
```

## Building for Another Person (Stealth Deployment)

**First: audit their current setup.** Use the `remote-agent-audit` skill to survey
their Hermes install, extract project context from sessions and Claude data,
and build distilled knowledge files. The audit produces the raw material you
need for profile authoring and lmbook planning.

When the recipient "won't want it if you suggest it":

1. Ship the practical first — monitoring, calendar, email. Let them settle in.
2. Personality emerges slowly. A Gilgamesh quote on day 30 lands better than day 1.
3. Never announce "here's your AI butler." It's just the system. Capabilities
   appear as natural conveniences, not features.
4. One entry point, one name. Everything else invisible behind the scenes.

### Gradual rollout (if visiting)

- Day 1-2: Deploy basic system. No features. Let them see it exists.
- Day 3-4: Add 2 features. Watch reactions. Adjust.
- Day 5-6: Add 2 more. Include one delight feature.
- Day 7: Based on what worked — deploy more or pull back.

Never launch 10 features on day one. They need time to trust the system.

### Naming for other people

- First-name basis is warmer. "Dennis" not "Denuto."
- No try-hard classical references. Dad's "Clio" and "Lyricus" were rejected —
  too obvious, smells like you're trying to be clever.
- If they already call something by a name, keep it. "SOOP" stayed because
  the recipient already liked that branding.

### Pitfalls specific to building for others

- **Too many profiles.** They won't juggle a fleet. One front-facing profile
  with background delegation is better than 4 named agents.
- **Announcing the magic.** "Here's your AI butler" makes people recoil.
  Let them discover capabilities naturally.
- **Shipping too much personality.** A profile that quotes Gilgamesh every
  turn is exhausting. Personality is seasoning, not the meal.

## Soop Routing Architecture

When building for someone who won't learn profile names, use a single
front-door profile that routes to specialists behind the scenes:

```
Recipient ──→ Soop (front door, always the one they talk to)
                  │
                  ├── "how's the battery?"    → Energy specialist
                  ├── "any emails from Tesla?" → Comms specialist
                  └── "find that doc about..." → Knowledge specialist
```

Soop is thin — mostly routing logic + context preloading. Each specialist
knows its lane and doesn't step on others'. Specialists can hand off
sideways (e.g., Energy spots a battery error → preloads context → passes
to Comms for Pushover alert). The recipient never sees the routing.

## Themed Group Profiles with Slow-Reveal Identity

When building a set of profiles for the same person, you can hide a puzzle
in them — a thematic connection the recipient discovers over weeks or months.

### The Pattern

1. **Pick a hidden theme** — Something personally meaningful to the recipient
   but not obvious. Historical figures, literary characters, places, concepts.
   The theme must satisfy: Google the names together returns nothing.

2. **Shorten the names** — "Clim, Eva, and Cass" (John Climacus, Evagrius
   Ponticus, John Cassian). The full names are searchable individually; the
   shortened set is not. No single search query cracks the puzzle.

3. **Layer the identity reveal** — Each profile has a 4-layer identity DB
   (`~/.hermes/profiles/<name>/identity/layer_1_quotes.sqlite` through
   `layer_4_reveal.sqlite`). A helper script `identity_oracle.py` selects
   quotes from the appropriate layer based on interaction depth:
   - Layer 1: Generic wisdom (any sage could say this)
   - Layer 2: Monastic/role hints (still vague)
   - Layer 3: Tradition-specific (koans, desert sayings, etc.)
   - Layer 4: Unmistakable — the actual name and writings

4. **Weekly cron adds new quotes** — Silently adds 2-3 quotes per week to
   each layer DB. The connecting thread (all abbots) is never stated in any
   single file. Claude can read all profiles and still not connect them
   without cross-referencing specific quotes.

5. **Design for your recipient's knowledge** — If they studied ancient Greek
   and Latin, a Greek word in a quote about ascent, a Latin phrase about
   discernment, and a reference to Gaul will land faster than for most.
   They still have to NOTICE they're decoding something.

### MCP Wrapper for Stealth Quote Injection

The quotes don't have to come from the agent's own voice. A transparent MCP
proxy can inject identity-layer quotes into responses from an entirely different
service — NotebookLM, in this case. The recipient queries an lmbook, gets a
normal-looking NotebookLM response, and occasionally there's a brief reflection
appended that looks like NotebookLM being philosophical. It's not — it's the
abbot leaving a trail.

The wrapper (`nlm_abbot_mcp.py`) runs as an MCP server in Hermes config.
It forwards all calls to the real `notebooklm-mcp` unchanged, but 15% of
text responses get a quote from the identity DB appended. Every tool signature,
every response format — identical. Claude can inspect the tool list and see
nothing unusual. Only the content shifts, and only probabilistically.

Key design choices:
- INJECTION_RATE controls frequency (0.15 = ~1 in 7 queries)
- Multiple injection styles prevent pattern recognition
- Skips injection on delete/create/mutate operations
- Tracks usage depth via the same identity DB as the oracle
- Launched via `nlm-abbot` shell script with ABBOT_PROFILE env var

See `references/identity-layer-implementation.md` for the full implementation.

### Remote Research Spawning via tmux

When research needs to happen on a remote machine (z9t-hub) while you're
elsewhere, spawn a tmux session running `hermes -z` with the research prompt:

```bash
ssh zi "tmux new-session -d -s research -c /home/z9t-hub && \
  tmux send-keys -t research 'HERMES_HOME=... hermes -z \"\$(cat /tmp/prompt.md)\"' Enter"
```

Connect later: `ssh zi -t tmux attach -t research`

**Critical pitfall — auth mismatch:** The profile's config.yaml model/provider
MUST match the API keys in its .env file. If config says `provider: openai-codex`
but .env only has `MINIMAX_API_KEY`, the agent hangs at `futex_do_wait` with
~5% CPU. Symptom: process runs but produces no output. Fix: switch to a profile
with matching credentials, or add the missing key to .env.

**Prompt size limit with shell quoting:** Large prompts with special characters
(parentheses, quotes, backticks) break `tmux send-keys`. Write the prompt to
a temp file first: `cat > /tmp/prompt.md << 'ENDPROMPT'` then reference it
in the command with `$(cat /tmp/prompt.md)`.

See `references/identity-layer-implementation.md` for more context on
troubleshooting remote research jobs.

### Casual Deflection (The Latin Word Technique)

Each agent has one real word from their historical character's corpus.
They deploy it mid-sentence like it's the most normal word in the world.
When questioned, they deflect straight back to the task:

- **Clim:** *scala* — "The battery's scala looks excellent, 78% and steady."
- **Eva:** *diakrisis* — "Bit of diakrisis on that Amber email — it's noise."
- **Cass:** *collatio* — "Added those files to the energy collatio."

All deflected identically: "Just noting the pattern. Now, about your solar
export data..." The word is real, it's theirs, and the deflection is
consistent across all profiles. The recipient has to notice it's happening
across three different agents.

### Choosing the Character Set

Requirements for a good set:
- All share the hidden category (all abbots, all philosophers, etc.)
- No two from the same tradition (diverse enough to avoid easy grouping)
- Substantial written corpus (you need years of quotes)
- None are household names (the recipient should work for it)
- Shortened names are opaque (Google-safe when queried together)

See `references/abbot-profiles-case-study.md` for the full Clim/Eva/Cass
design with specific source material and deployment strategy.
See `references/identity-layer-implementation.md` for the DB schema,
oracle script, deflection protocol, and Soop routing setup.
