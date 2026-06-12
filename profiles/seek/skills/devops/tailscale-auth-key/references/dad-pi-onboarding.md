# Dad's Pi — Onboarding Flow

When Dad's Pi 5 joins the `z9t.github` tailnet, a two-job cron chain auto-detects
and sets everything up. No manual SSH needed.

## Cron Jobs (on Max's Hermes, `seek` profile)

| Job ID | Name | Type | Schedule | What |
|---|---|---|---|---|
| `dcea7de41084` | watch-dad-pi | no_agent | every 2m | Silent normally. When Pi hostname appears in `tailscale status`, outputs `DAD_PI_DETECTED=true` + IP. Script: `~/.hermes/scripts/watch-dad-pi` |
| Latest | dad-pi-recon | LLM | every 5m | context_from watch-dad-pi. When `DAD_PI_DETECTED=true`: SSHes in, copies API keys, installs profiles, sets theme, launches chat. |

## What dad-pi-recon Does (9 Steps)

1. **Welcome** Tim via collaborative Apple Note "Scout"
2. **Copy all API keys** from Max's `.env` to Dad's Hermes `.env` (DeepSeek, OpenRouter, Kimi, GLM, MiniMax, Google, xAI, Anthropic, Gemini, Tailscale)
3. **Verify Scout profile** — Dad pulled from `github.com/z9t/scout`
4. **Set model** to `deepseek/deepseek-v4-pro`
5. **Install VibeLaw** — SCP from `~/Code/vibelaw/` (local only, no GitHub repo)
6. **Install Dennis** — SCP from `~/Code/dennis-profile/` (local only, no GitHub repo)
7. **Apply Poseidon theme** — blue dashboard skin via `hermes config set dashboard.theme poseidon --profile scout`
8. **Test** — CLI roundtrip to confirm DeepSeek connection
9. **Launch window** — on the Mac Mini (not Pi — Pi is headless): `open -a Terminal hermes -p scout chat` or gateway start

## GitHub Repo Status

| Repo | Exists | Notes |
|---|---|---|
| `z9t/scout` | ✅ | Public, "Recon and maintenance agent for z9t-hub", main branch |
| `z9t/vibelaw` | ❌ | Local-only at `~/Code/vibelaw/` |
| `z9t/dennis` | ❌ | Local-only at `~/Code/dennis-profile/` |
| `z9t/denuto` | ❌ | Does not exist |

## Dad's Pi Details

- **Device:** Raspberry Pi 5 in garage
- **User:** `timoshaughnessy`
- **SSH key:** `/Users/max/.ssh/minidad_id_ed25519`
- **Local IP:** `192.168.4.45` (before Tailscale)
- **Runs:** Portainer, Home Assistant, Grafana, InfluxDB, Pi-hole
- **Display:** None (headless). Dad accesses via Mac Mini in lounge room.
- **Dad's situation:** Bed-bound after bike fall, nurses, Tamara in Ghana sometimes

## Dad's Apple Note

Collaborative note "Scout" (iCloud, syncs to all Dad's devices). Updated live during onboarding.
Contains: Tailscale install command, SSH details, health check commands, Docker/HA quick ref.

## Tone for Dad

- Warm, Australian, capable. Not robotic. Never "as an AI."
- Knows his music taste (Sly Stone, Sade, Zhané, funk, bass lines)
- Knows he's shy about classical learning — don't bring up unless he does
- Thursday is martini night (let it emerge naturally, don't lead with it)
- Compact responses, no essays
