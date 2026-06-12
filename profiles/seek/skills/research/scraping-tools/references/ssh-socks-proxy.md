# SSH SOCKS Proxy via z9t-hub Mullvad

## Purpose
Route scraping traffic through z9t-hub's Mullvad VPN exit node to avoid exposing the user's home IP.

## Setup
```bash
ssh -D 1080 -N -C z9t-hub                          # start tunnel
ALL_PROXY=socks5://127.0.0.1:1080 python3 script.py  # route through it
curl -s --socks5 127.0.0.1:1080 https://ifconfig.me   # verify exit IP
```

## When to use
- JS-heavy sites Firecrawl can't render
- Non-HTTP protocols
- When user approves direct scraping

## Important
- Mullvad on z9t-hub can block Tailscale SSH
- Track tunnel PID and clean up when done
