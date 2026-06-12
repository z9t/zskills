# macOS SSH + Tailscale Connection Troubleshooting

Real-world issues hit during Dad's Mac Mini 2 onboarding (2026-05-23).

## Problem 1: SSH Timeout After Tailscale Connection

**Symptom:** Machine appears on tailnet at 100.109.172.7, but `ssh timoshaughnessy@<IP>` times out immediately.

**Root causes (tested in order):**
1. Remote Login (SSH server) not enabled on macOS
2. SSH key not in `~/.ssh/authorized_keys` on target
3. macOS application firewall blocking `/usr/sbin/sshd`
4. App Store Tailscale doesn't support `--ssh` flag

**Fix order:**
```bash
# On target Mac:
sudo systemsetup -setremotelogin on
echo "ssh-ed25519 AAA..." >> ~/.ssh/authorized_keys
chmod 700 ~/.ssh && chmod 600 ~/.ssh/authorized_keys
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --add /usr/sbin/sshd
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --unblockapp /usr/sbin/sshd
```

## Problem 2: "node already exists" Error

**Symptom:** `sudo tailscale up --authkey=<key>` fails with:
```
register request: http 400: node nodekey:4eeae... already exists
```
`sudo tailscale logout` also fails with the same error.

**Root cause:** Stale node state from a previous connection attempt. The coordination server has a node registered with that key, but the local machine can't authenticate to remove it.

**Fix:**
```bash
# macOS:
sudo tailscale down
sudo rm -rf /Library/Tailscale
sudo tailscale up --authkey=<key>

# Linux:
sudo tailscale down
sudo rm -rf /var/lib/tailscale
sudo tailscale up --authkey=<key>
```

## Problem 3: Bitdefender Misdiagnosis

**Assumption:** Bitdefender firewall blocking incoming SSH.
**Reality:** Bitdefender's firewall features only apply to Windows. On Mac, the native `socketfilterfw` is the only firewall.

**Lesson:** Check OS-native firewall before third-party AV. `sudo /usr/libexec/ApplicationFirewall/socketfilterfw --listapps` shows what's blocked.

## Problem 4: App Store Tailscale Limitations

**Symptom:** `sudo tailscale up --ssh` returns "The Tailscale SSH server does not run in sandboxed Tailscale GUI builds."

**Fix:** Tailscale from the App Store runs in a sandbox. For `--ssh` flag, install from tailscale.com. For SSH access without `--ssh`, enable macOS Remote Login and use direct SSH on port 22.

## Successful Flow

1. Dad runs pre-flight commands (SSH server, key, firewall)
2. Dad runs `sudo tailscale up --authkey=<key>`
3. If conflict: `sudo tailscale down && sudo rm -rf /Library/Tailscale && sudo tailscale up --authkey=<key>`
4. Max sees machine in `tailscale status` within 30 seconds
5. `ssh -i ~/.ssh/minidad_id_ed25519 timoshaughnessy@<tailscale-ip>` connects
