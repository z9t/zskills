# Network Discovery — Multi-Layer Probe Strategy

When mapping a local network where devices may block ICMP (macOS firewall, etc.),
use these layers in order. Each layer catches what the previous one missed.

## Layer 1: Ping Sweep (fast, ICMP)

```python
import subprocess, ipaddress
net = ipaddress.ip_network('192.168.4.0/22', strict=False)
for ip in net.hosts():
    r = subprocess.run(['ping', '-c', '1', '-t', '1', str(ip)],
                       capture_output=True, timeout=2)
    if r.returncode == 0:
        print(f'{ip} ALIVE')
```

Pitfall: macOS and some Linux distros block ICMP by default. A device that
doesn't respond to ping may still be online. Ping sweep is fast but incomplete.

## Layer 2: ARP Cache (passive, post-ping)

After any ping activity, the ARP table contains entries for devices the router
tried to reach, even if they didn't respond:

```bash
arp -a
```

Look for entries that aren't `(incomplete)` — these are reachable at L2 even if
ICMP is blocked. On a local switched network, ARP is highly reliable.

## Layer 3: mDNS / Bonjour (service discovery)

Most Apple devices and many Linux devices (Avahi) advertise via mDNS:

```bash
dns-sd -G v4 raspberrypi.local    # Query specific hostname
dns-sd -B _ssh._tcp local.        # Browse SSH services
```

Pitfall: dns-sd runs forever. Use `&`, sleep 2-3s, kill. mDNS only works for
hosts on the same broadcast domain.

## Layer 4: TCP Port Probe (targeted, definitive)

For hosts that appear in ARP but don't answer ping, probe specific ports:

```python
import socket
for ip in ['192.168.4.41', '192.168.4.44', '192.168.4.75']:
    s = socket.socket()
    s.settimeout(2)
    try:
        s.connect((ip, 22))
        banner = s.recv(256).decode().strip()
        print(f'{ip}:22 OPEN  {banner}')
    except socket.timeout:
        print(f'{ip}:22 filtered')
    except ConnectionRefusedError:
        print(f'{ip}:22 refused (host online, no SSH)')
    finally:
        s.close()
```

This is the most reliable method — TCP connection success/failure reveals:
- **OPEN**: host online, service running
- **ConnectionRefusedError**: host online, port closed
- **timeout**: filtered (firewall) or host offline

## Real Example (Dad's Network, 2026-05-29)

Subnet 192.168.4.0/22:
- Ping found 8 hosts (.1, .20, .23, .25, .32, .38, .50, .59)
- ARP revealed 7 MORE (.41, .44, .45, .72, .75, .86, .93)
- mDNS resolved .75 as `raspberrypi.local`
- TCP probe on .75 showed OpenSSH 9.2 Debian (identified Pi)
- TCP probe on .45 showed OpenSSH 10.2 (macOS — Mac mini)

Without the full 4-layer approach, dad's Pi (.75) would have been missed entirely
(ICMP blocked, but port 22 open).
