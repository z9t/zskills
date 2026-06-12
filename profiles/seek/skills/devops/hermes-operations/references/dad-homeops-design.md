# Dad's HomeOps — End-User Agent Design Reference

Full design for a home automation AI system built on Hermes for a non-technical
user (Dad). Complete plan at `~/Code/dad-homeops/.hermes/plans/2026-05-20_080000-homeops-system.md`.

## System Overview

**Two profiles:**
- `soop` — the one Dad talks to. Everything routes through here.
- `dennis` — legal assistant. Dad can ask for him by name.

**Single entry point:** Telegram ("Home" contact) + Web chat UI.
Dad never sees terminals, Kanban commands, or agent names.

## What Dad Sees (Telegram)

```
📰 Monday — 18°→26° sunny
Nurse Sarah 2pm. Battery 94%.
Guardian: Vic telehealth expanded.

🍸 Thursday 6:30pm
Lights set to Martini Lounge. Tonight: Plymouth gin, dry vermouth.
Duke Pearson on the stereo.

Tim: find the email from Bairnsdale council about the rates
Home: Found it — sent 8 May, due 15 June, $1,247. Reminder set.
```

## Design Principles (Hard-Earned)

1. **One entry point.** Not 4 profiles. Not a fleet. One chat.
2. **Stealth deployment.** "If I suggest it, he won't want it." Features
   appear as natural capabilities, not announcements.
3. **Less is more on launch.** Day 1-2: just monitoring. Day 3-4: add
   briefing. Day 5-6: add email. Never launch 10 things.
4. **Names that aren't trying too hard.** No Clio, no Lyricus. "SOOP"
   because Dad already liked the branding from SOOPBar.
5. **Gilgamesh comes later.** First week: practical stuff only. Week 3:
   maybe a quiet quote. If he bites — good. If not — wait.
6. **Impress Tamara.** Strategic goal. If she likes it, Dad's sold.
   Flight tracking, email summaries, WhatsApp integration.
7. **Voice-first for bed-bound users.** "Hey Siri, talk to SOOP" →
   hands-free conversation via STT + TTS.

## Features Built / Planned

### Monitoring (Phase 1-6)
- Tesla Powerwall polling (5 min)
- Network device scan (6 hours)
- System health (15 min — disk, temp, memory)
- Energy price check (daily 3am)
- Pi-hole daily summary
- Grafana dashboard snapshots

### Personal (Phase 7-12)
- YouTube Music curation (seeded from 92-track playlist)
- Thursday night martini ritual (lights + music + recipe)
- Email assistant (iCloud + Yahoo, bill detection)
- Daily briefing (Guardian + ABC + local news)
- Calendar + nurse awareness
- Lighting scenes via Home Assistant
- Etymology + classical quotes (deferred, subtle)
- Claude Code bridge (single-command, credit-light)
- Memory database (local preferences, never shared)

### Delivery
- Telegram for push notifications
- Web chat UI for longer conversations
- Siri Shortcuts for voice control
- WhatsApp for Tamara messaging

## Cron Jobs (Minimal)

Four jobs only. Each earns its place. No spam.

| Job | Schedule | Purpose |
|---|---|---|
| `daily-briefing` | 07:30 daily | News + weather + battery + calendar |
| `thursday-martini` | Thu 18:30 | Lights + music + recipe |
| `weekly-music-digest` | Sun 10:00 | Discovery roundup |
| `email-check` | Every 2h | Urgent emails, bills |

## Music Taste (Seed Data)

Dad's preferences from Max's 92-track playlist:
- Era: 70s–80s African American music through today
- Favourites: Sly & The Family Stone, Sade, Zhané
- Female vocalists, strong bass lines, slap bass
- Funky, syncopated, not commercial
- Hard to nail — needs curated feel, not algorithmic

## Scout — Recon Profile

Temporary profile for Max. SSHes into Dad's network, maps everything,
installs Tailscale + Dennis, reports findings. Evolves into permanent
tech assistant: system health, adware scans, email cleanup.

SSH: `minidad` host alias, user `timoshaughnessy`, key `minidad_id_ed25519`.
