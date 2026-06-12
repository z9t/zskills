# SSH Config Verification

Discovered during a network audit: SSH config entries can be misleading. Always verify.

## Case: "Dad's Pi 5" was actually a Mac Mini

```
# SSH config said:
Host minidad
    HostName 192.168.4.45
    User timoshaughnessy
    IdentityFile ~/.ssh/minidad_id_ed25519

# But 192.168.4.45 returned:
Mac-mini-2.local
Darwin 25.3.0 (macOS ARM64)

# The actual Raspberry Pi was at:
raspberrypi.local → 192.168.4.75
Debian, OpenSSH 9.2
```

## Verification Steps

When auditing a machine's SSH config (`~/.ssh/config`):

1. **SSH into each host and check hostname:**
   ```bash
   ssh <host> "hostname && uname -a"
   ```

2. **Cross-reference with mDNS:**
   ```bash
   dns-sd -G v4 <name>.local  # Bonjour/mDNS discovery
   ```

3. **TCP probe port 22 for all ARP entries:**
   ```python
   import socket
   for ip in ['192.168.4.41', '192.168.4.44', '192.168.4.45']:
       s = socket.socket()
       s.settimeout(2)
       try:
           s.connect((ip, 22))
           print(f'{ip} :22 OPEN  {s.recv(256).decode()}')
       except:
           print(f'{ip} :22 closed/filtered')
       finally:
           s.close()
   ```

4. **Don't trust SSH config labels** — the `# comment` and `Host` alias may not match reality. Verify before relying on them.
