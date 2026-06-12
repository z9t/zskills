# Mullvad + Tailscale Interop Notes

## Known Issues

### DNS blocking when Mullvad is connected
When Mullvad is connected on z9t-hub, its DNS routing can block resolution of external hostnames (github.com, etc.) even when LAN Sharing is enabled and Tailscale SSH works via LAN IP.

**Symptoms:**
- `git pull` fails with "Could not resolve host: github.com"
- `curl https://github.com` fails
- SSH via LAN IP still works (Tailscale bypasses Mullvad)
- DNS resolution for internal/Tailscale names works fine

**Fix:** Disconnect Mullvad on z9t-hub:
```bash
mullvad disconnect
```

**Possible permanent fix:** Set custom DNS in Mullvad settings (e.g., 1.1.1.1 or 8.8.8.8) instead of Mullvad's default DNS servers. Mullvad's settings has a DNS section where you can specify custom resolvers. This hasn't been tested yet.

### LAN Sharing required for Tailscale SSH
Mullvad's "Local network sharing" setting must be ON for Tailscale SSH to work while Mullvad is connected:
```bash
mullvad lan set allow
```
This allows traffic to/from private IP ranges (10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16).

### SSH via LAN IP vs Tailscale IP
When Mullvad is connected on this machine, `Allowed IPs: 0.0.0.0/0` routes ALL traffic through Mullvad by default, including Tailscale's 100.x.x.x range. However, specific routes like `100.123.250.84 -> utun7` (Tailscale) persist in the routing table even when Mullvad is active. SSH via LAN IP (e.g., 10.0.0.17) works reliably. SSH via Tailscale IP (100.123.250.84) may flap.

**Recommended SSH config:**
```
Host z9t-hub
    HostName 10.0.0.17   # LAN IP, not Tailscale IP
```
