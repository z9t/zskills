---
name: rf-netops-security
description: "Use for Red Team and Blue Team RF, wireless, and network-operations security: Wi-Fi/BLE/SDR inventory, attack-path modeling, segmentation, firewall/VPN/DNS/TLS checks, packet evidence, detection, and hardening."
version: 1.1.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [security, rf, wireless, netops, wifi, bluetooth, red-team, blue-team]
    related_skills: [sec-dept-orchestrator, memory-network-malware-forensics]
---

# RF and Network Operations Security

## Overview

Use this for RF/wireless and network operations security. The dig site is the air and the wire: Wi-Fi, BLE, SDR-adjacent inventory, VLANs, DNS, TLS, VPNs, firewall rules, routing, captures, attack paths, detections, and hardening.

## Active Red-vs-Blue Skill Refinement

Security improves by active opposition. Red and Blue are not separate static modes; they are paired teams actively battling inside a scoped arena so both sides get sharper.

- Red Team: attack, probe, chain weaknesses, evade, phish/social-engineer, stress RF/network/app/API surfaces, and produce proof-of-attack.
- Blue Team: detect, block, hunt, contain, instrument, harden, write detections/playbooks, and produce proof-of-defense.
- `soop-sec`: sets the arena, assigns Red and Blue lanes, tracks rounds, forces evidence capture, prevents stale assumptions, and turns lessons into skill/profile updates.

Every engagement should define: arena, Red objective, Blue objective, assets/targets, allowed intensity, round timing, evidence artifacts, scoring, and refinement output.

End every engagement with an after-action review:
1. What Red got through.
2. What Blue caught or blocked.
3. What both sides missed.
4. Which detection, hardening, exploit-path, or workflow changed.
5. Which skill/profile/doc needs to be patched before the next round.

## Eval Battle Report Layer

In active Red-vs-Blue engagements, Eval is the referee and professional reporter. Eval may design or review constraints/sandbox and scoring before the round, then write the battle report after the round: winner by objective, evidence, holes, retest plan, and required skill/profile/doc patches.

## Workflow

1. Define environment and mode: home/lab/company, SSIDs, subnets, devices, allowed collection/test methods.
2. Inventory: network ranges, gateways, DNS, DHCP, VPN, firewall/NAT, Wi-Fi/BLE devices, critical services.
3. Check configuration: segmentation, exposed services, weak admin surfaces, default creds, open shares, TLS/certs, logging.
4. Collect evidence according to mode: interface, timestamp, packet counts, filters, hashes of captures, tool versions.
5. For RF/Wi-Fi/BLE: record channel/device/advertisement facts, lab assumptions, and active/passive distinction.
6. Report fixes or red-team next steps: segmentation, firewall rules, DNS/TLS hardening, monitoring, backups, device isolation.

## Pitfalls

- Failing to distinguish passive inventory from active testing.
- Capturing sensitive payloads unnecessarily.
- Ignoring boring netops fixes: DNS, VLANs, logging, firmware, backups.
- Reporting scan results without reachability/impact context.

## Verification Checklist

- [ ] Mode and networks/devices scoped.
- [ ] Collection rules followed.
- [ ] Findings tie to concrete configs or packets.
- [ ] Fixes or red-team next steps are operationally implementable.
- [ ] Evidence is reproducible.
