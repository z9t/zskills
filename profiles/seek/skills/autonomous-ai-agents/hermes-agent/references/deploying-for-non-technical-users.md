# Deploying Hermes for Non-Technical Users

Patterns from building Dad's HomeOps system. Applicable to any situation where
you're deploying AI agents to someone who won't open a terminal.

## Core Principles

1. **Single entry point.** The user opens ONE thing. One chat, one app, one
   contact in Telegram. Behind the scenes, profiles and skills handle
   everything. The user never sees agent names, routing, or Kanban commands.

2. **Deploy without announcing.** If you tell them "here's your AI butler,"
   they'll reject it. The system appears as a natural capability of something
   they already use — "oh, the monitoring dashboard can also play music."

3. **Personalities emerge, don't announce.** A classical quote here, a music
   suggestion there. Never "I'm your research agent with expertise in Greek
   etymology." Let the user discover the depth over time.

4. **Two features per session.** Ship 2 things. Watch how the user reacts.
   Adjust. Never dump 10 features on day one. The user needs time to trust
   the system before it gets clever.

5. **Names that don't try too hard.** Normal names. Not "Lyricus the Music
   Curator." Just "the system" or a natural short name. If the user smells
   artifice, they'll tune out.

6. **Impress their partner.** If the non-technical user's spouse/partner
   thinks the system is useful, adoption is guaranteed. Target features
   the partner will appreciate: calendar, reminders, flight tracking, email
   summaries.

## Architecture Pattern

```
┌─────────────────────────────────┐
│     SINGLE ENTRY POINT          │
│   (Telegram chat / Web UI)      │
└───────────┬─────────────────────┘
            │
┌───────────┴─────────────────────┐
│     ORCHESTRATOR PROFILE        │
│   Routes to skills/sub-agents   │
│   Never exposes routing to user │
└───────────┬─────────────────────┘
            │
    ┌───────┼───────┐
    │       │       │
┌───┴──┐ ┌──┴──┐ ┌──┴──┐
│Music │ │Legal│ │Email│  ← skills load on orchestrator,
│      │ │     │ │     │    user never sees switching
└──────┘ └─────┘ └─────┘
```

**Key:** The user talks to one thing. Everything else is invisible.

## Gradual Rollout Plan

| Day | Features | Rationale |
|---|---|---|
| 1-2 | Nothing visible. Set up infrastructure. Test. | User hasn't seen anything yet. |
| 3-4 | 2 practical features (battery monitor, morning briefing) | Useful but not clever. Build trust. |
| 5-6 | 2 more features (email search, one personality hint) | Add utility + one subtle personal touch |
| 7+ | Based on what worked — deploy more or pull back | Never push features that didn't engage |

**Principle:** Ship 2 features at a time. Watch. Adjust.

## What the User Never Sees

- Agent names or profile switches
- Kanban board management (unless they ask)
- Cron job configs
- "I'm routing this to the sub-agent"
- Technical jargon
- Any indication there's more than one AI behind the interface

Just: one chat. One name. Everything else is invisible.

## Pitfalls

- **Too many scheduled messages = spam.** Three cron jobs max for user-facing
  output. Each must earn its place.
- **Too many agents = confusion.** Two profiles behind the scenes. One the user
  talks to. One for specialist tasks (legal, music). Never more than 3 total.
- **Obvious AI = rejection.** Classical names, flowery language, announcing
  capabilities — all signals that trigger non-technical users to dismiss the
  system as "one of those AI things."
- **Creepy = permanent rejection.** Anticipatory features must feel like a
  helpful friend, not surveillance. Never reference data the user didn't
  explicitly share. Patterns are learned locally, never uploaded.
