# Session Knowledge — Awwwards Scraper

Session 2026-05-24. Reference for the scraping-javascript-sites umbrella.

## Database on z9t-hub
- Location: ~/know/fleet/data/site_eval.db (SQLite)
- Schema: sites table with url, domain, source, tech_list, is_promoted, tool_done flags, tool_result JSON, run timestamps
- Import: ~/know/fleet/data/import-master.py
- eval docs: ~/know/fleet/eval/ (83 files across 20 projects)

## Cron Schedule
- Awwwards scraper: Sun 4AM on this machine (Mullvad check → run → push to z9t-hub)
- Gallery URL refresh: Mon 5AM

## The 7 Original Tech Lists (txt files)
These are high-quality: GSAP (4,134), elementor (226), tween-js (195), motion (161), threejs (127), anime-js (78), rellax.js (17). The scraper supplements these with 108 more categories.

## Mullvad & Tailscale
- LAN IP (10.0.0.17) works for SSH even with Mullvad on
- Tailscale IP (100.123.250.84) flaps — avoid
- "Local Network Sharing" setting must be ON in Mullvad on both machines
- ~/.ssh/config updated to use LAN IP for z9t-hub, Z, z Host entries
