# Tailscale Connectivity Debugging

Flow for when a machine shows as connected but SSH times out. Learned live 2026-05-23.

## Diagnostic Ladder

Run in order. Each step rules out a layer.

### 1. Is Tailscale actually routing?
```bash
# On the TARGET machine (Dad's):
tailscale ping <Max's Tailscale IP>   # e.g. 100.104.64.99
```
If this fails → Tailscale tunnel is blocked. Likely causes:
- Router/WAP blocking UDP port 41641 (Tailscale direct)
- Relay/DERP only — will be slower but should still work
- Firewall on either end

### 2. Is the machine visible from Max's side?
```bash
# On Max's machine:
tailscale status | grep <IP or hostname>
```
If NOT visible: the node may be tagged (check API), or ACL rules may hide it, or Tailscale hasn't synced yet (wait 30s).

### 3. Is SSH listening on the target?
```bash
# On the TARGET machine:
sudo lsof -i :22 | grep LISTEN
```
If no LISTEN: `sudo systemsetup -setremotelogin on` (macOS) or `sudo systemctl start ssh` (Linux).

### 4. Are keys authorized?
```bash
# On the TARGET machine:
cat ~/.ssh/authorized_keys | grep "minidad"
```
If missing: append the public key.

### 5. Is macOS firewall blocking?
```bash
# On the TARGET machine (macOS):
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --listapps | grep ssh
```
If sshd not listed: `sudo /usr/libexec/ApplicationFirewall/socketfilterfw --add /usr/sbin/sshd`

### 6. Node conflict ("already exists")
```
register request: http 400: node nodekey:<key> already exists
```
Fix:
- macOS: `sudo tailscale down && sudo rm -rf /Library/Tailscale && sudo tailscale up --authkey=<key>`
- Linux: `sudo tailscale down && sudo rm -rf /var/lib/tailscale && sudo tailscale up --authkey=<key>`

### 7. App Store Tailscale limitations
The sandboxed macOS App Store build does NOT support:
- `tailscale up --ssh`
- Unix socket at /var/run/tailscale/tailscaled.sock

Workaround: use regular SSH on port 22 (after enabling Remote Login).

### 8. Router/WAP blocking UDP 41641
If `tailscale ping` fails: Tailscale uses UDP port 41641 for direct connections. Some routers/WAPs block it.
- Check router firewall settings
- Tailscale falls back to DERP relays (slower but works)
- Test: `tailscale netcheck` to see DERP latency

### 9. Reverse tunnel via z9t-hub (last resort)
When all else fails and you need in NOW:
```bash
# Pre-req: tim account on z9t-hub with authorized_keys already set up
# On Dad's machine:
ssh -N -R 2222:localhost:22 -o StrictHostKeyChecking=no tim@100.123.250.84
# On Max's machine:
ssh z9t-hub "ssh -p 2222 timoshaughnessy@localhost"
```
Note: requires `tim` account on z9t-hub. Created 2026-05-23 with minidad key.

## Quick pre-flight for Dad's machines

**Mac Mini:**
```bash
sudo systemsetup -setremotelogin on
echo "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIB4Aag4frTpAds8JRamB5ttf95ksjwcPguDHOuBzZi5l" >> ~/.ssh/authorized_keys
chmod 700 ~/.ssh && chmod 600 ~/.ssh/authorized_keys
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --add /usr/sbin/sshd
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --unblockapp /usr/sbin/sshd
```

**Pi:**
```bash
sudo systemctl enable ssh && sudo systemctl start ssh
# Key already distributed via SCP during onboarding
```
