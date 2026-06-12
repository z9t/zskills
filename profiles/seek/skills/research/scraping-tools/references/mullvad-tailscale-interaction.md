# Mullvad + Tailscale SSH interaction (z9t-hub)

When Mullvad VPN is connected on THIS machine (Max's Mac), it can block Tailscale traffic — meaning SSH to z9t-hub stops working.

## The SOCKS tunnel catch-22

If you set up a SOCKS tunnel (`ssh -D 1080 -N -C z9t-hub`) to route scraping traffic through z9t-hub's Mullvad:

1. The tunnel works for scraping (traffic routes through Mullvad on z9t-hub)
2. But if Mullvad is active on THIS machine, SSH to z9t-hub is already blocked
3. Killing the tunnel process removes the only functional connection path

**If the tunnel dies and Mullvad is blocking Tailscale, you cannot SSH back in.** The only fallback is physical/console access to z9t-hub.

## Best practice

- Before setting up a SOCKS tunnel, confirm Mullvad is NOT active on this machine
- If Mullvad IS active, use Firecrawl cloud instead (no SOCKS tunnel needed)
- If scraping directly, ask the user to handle Mullvad on their end — don't manage the tunnel yourself
- Never kill a SOCKS tunnel without checking if you still have SSH access afterward
