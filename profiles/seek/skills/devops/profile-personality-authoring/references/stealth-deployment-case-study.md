# Stealth Deployment — Dad's SOOP System (Worked Example)

A real case study in building a Hermes system for someone who "won't want it
if you suggest it."

## Context

Dad is bed-bound after a bike fall. Nurses in and out. Pi 5 in the garage
running Home Assistant, Tesla Powerwall, Grafana, Pi-hole. He's technical
but wouldn't ask for an AI assistant. Very particular tastes. Shy about his
classical learning (ancient Greek, Latin).

## What worked

- **Name the system something he already likes.** He had a "SOOP" terminal —
  the system became SOOP. Zero friction.
- **Ship the practical first.** Day 1: battery monitoring + calendar. That's
  it. He liked it because it was useful, not because it was AI.
- **Let personality emerge.** Day 30: a Gilgamesh quote appears naturally in
  a response. He bites. If he hadn't, we'd wait another week.
- **One entry point.** Two profiles behind the scenes (soop + dennis), but
  Dad only talks to SOOP. He never sees the routing.
- **Impress the spouse.** Tamara's flight tracking, email summaries, bill
  reminders — things she'd notice and appreciate. If Tamara likes it, Dad
  gets a bigger kick out of it than anything else.

## What didn't work / was rejected

- **Classical names (Clio, Lyricus).** Too try-hard. Dad would smell it.
  Went with normal names (SOOP, Dennis).
- **Multiple named characters.** Dad would lock in on one. Reduced to two
  profiles, one front-facing.
- **Announcing features.** "Here's your music curator" — rejected. Instead,
  Thursday night a playlist just appears. No announcement.

## Architecture decisions

- Telegram as primary interface (Dad already messages)
- Siri voice trigger for hands-free (bed-bound = can't type)
- Dashboard skinned to show only Kanban + battery + weather
- Claude Code bridge for technical tasks — single commands only (Dad's on
  normal subscription, limited credits)
- YouTube Music (not Apple Music) — yt-dlp for metadata, seeded from Max's
  92-track playlist
- WhatsApp for Tamara messaging

## Gradual rollout schedule (Max's visit)

1. Day 1-2: Deploy Hermes + gateway + Telegram. Nothing else.
2. Day 3-4: Battery monitoring + daily briefing.
3. Day 5-6: Email search + Thursday martini ritual (if Thursday).
4. Day 7: Based on reactions — deploy more or pull back.
