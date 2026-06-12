# macOS Remote Login vs Tailscale SSH

Use this when a macOS host is reachable over Tailscale ping but `ssh host` is denied, hangs, or behaves unlike normal Apple Remote Login.

## Diagnostic pattern

1. Resolve both MagicDNS and local Bonjour/LAN names:
   - `tailscale status --json`
   - `tailscale ping --verbose host`
   - `ping -c 1 host.local`
   - `nc -vz -w 3 host.local 22`

2. Check the SSH banner before assuming keys are wrong:
   ```bash
   python3 - <<'PY'
import socket
for h in ['host', 'host.local']:
    s=socket.socket(); s.settimeout(5)
    try:
        s.connect((h,22)); print(h, s.recv(80))
    except Exception as e:
        print(h, type(e).__name__, e)
    finally:
        s.close()
PY
   ```

3. Interpret the banner:
   - `SSH-2.0-Tailscale` means Tailscale SSH is intercepting port 22 on the tailnet path. Tailscale ACLs decide access before macOS `sshd`/Remote Login or `authorized_keys` matter.
   - `SSH-2.0-OpenSSH...` on `host.local`/LAN means Apple Remote Login is reachable directly.

4. If Tailscale SSH says `tailnet policy does not permit you to SSH to this node`, try the Bonjour/LAN path before changing keys:
   - `ssh user@host.local`

## Session-derived example

`m2` resolved over Tailscale to `100.89.103.68` and answered `SSH-2.0-Tailscale`, then rejected with `tailnet policy does not permit you to SSH to this node`. The same machine was reachable via Bonjour as `m2.local` on `10.0.0.69`, where normal Remote Login worked with `ssh z9t@m2.local`.

## Safety

Do not modify Tailscale ACLs, turn off Tailscale SSH, or change Remote Login settings unless the user asks. First report the split-brain diagnosis: Tailscale SSH path vs Bonjour/LAN OpenSSH path.
