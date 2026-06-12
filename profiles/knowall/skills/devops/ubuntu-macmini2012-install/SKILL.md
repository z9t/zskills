---
name: ubuntu-macmini2012-install
description: Install Ubuntu 22.04 LTS on a 2012 Mac Mini (Macmini6,2) with Intel HD 4000 graphics. Headless setup via SSH. Covers Ubuntu version choice (22.04 vs 24.04), and full hermes-agent hub setup.
category: devops
tags: [linux, mac-mini, ubuntu, intel-hd-4000, bare-metal, hermes]
---

# Ubuntu 22.04 LTS on Mac Mini 2012 (Intel HD 4000) Install Guide

## Hardware
- Mac Mini 6,2 (Ivy Bridge, 2012)
- Intel HD Graphics 4000
- Ubuntu 22.04.5 LTS desktop amd64 (NOT 24.04 — see below)

## Critical: Ubuntu Version Choice

**Use Ubuntu 22.04.5 LTS, NOT 24.04.**

24.04's kernel 6.8+ has a regression that breaks Intel HD 4000 initialization — even `nomodeset` doesn't fix it. The screen goes black and stays black.

22.04.5's kernel 5.15 handles Ivy Bridge Intel HD Graphics natively — boots cleanly without any kernel parameters.

Download: https://releases.ubuntu.com/22.04.5/ubuntu-22.04.5-desktop-amd64.iso

## Common Issues

### 1. SQUASHFS errors on boot
- **Symptom**: Boot hangs at `SQUASHFS error: Unable to read...`
- **Cause**: Corrupted USB write
- **Fix**: Use BalenaEtcher (most reliable on macOS). Verify ISO checksum. Try a lighter ISO (Xubuntu/Lubuntu) if it persists.

### 2. Black screen on boot
- **With 22.04**: Should work out of the box. No `nomodeset` needed.
- **With 24.04**: Will not work. Reinstall with 22.04.
- **Machine running headless**: If screen is black but you can't SSH, the machine is likely online — check router DHCP client list for the IP.

## Post-Install Setup (Headless via SSH)

### 1. Create user and enable sudo
After SSH'ing in as `ubuntu` (default live session user/pass: `ubuntu`/`ubuntu`):
```bash
sudo adduser z9t
sudo usermod -aG sudo,adm,cdrom,dip,plugdev,lpadmin,lxd,sambashare z9t
echo "z9t ALL=(ALL) NOPASSWD: ALL" | sudo tee /etc/sudoers.d/z9t
sudo chmod 440 /etc/sudoers.d/z9t
```

### 2. Install Python 3.11+ (hermes-agent requires ≥3.11)
```bash
sudo apt-get update
sudo apt-get install -y python3.11 python3.11-venv python3.11-dev
python3.11 -m venv ~/.hermes/venv
source ~/.hermes/venv/bin/activate
pip install --upgrade pip
```

### 3. Install Node.js 20
```bash
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo bash -
sudo apt-get install -y nodejs
node --version   # v20.x
```

### 4. Install Tailscale
```bash
# If curl available:
curl -fsSL https://tailscale.com/install.sh | sh
# If only wget available:
wget -qO- https://tailscale.com/install.sh | sh
# Authenticate with an auth key (from login.tailscale.com/admin/settings/keys):
sudo tailscale up --authkey=tskey-auth-YOUR_KEY_HERE
tailscale status
```

### 5. Clone hermes config from GitHub
On Mac Mini (needs SSH key added to GitHub first):
```bash
git clone git@github.com:z9t/dothermes.git ~/.hermes
```
Then restore sensitive files from existing machine:
```bash
scp existing_machine:~/.hermes/.env z9t@<MACMINI_IP>:~/.hermes/.env
scp existing_machine:~/.hermes/auth.json z9t@<MACMINI_IP>:~/.hermes/auth.json
scp existing_machine:~/.hermes/google_token.json z9t@<MACMINI_IP>:~/.hermes/google_token.json
```

### 6. Install hermes-agent
```bash
source ~/.hermes/venv/bin/activate
cd ~/.hermes/hermes-agent
pip install .   # NOT -e . (pyproject.toml build backend doesn't support editable install)
hermes --version  # Should show: Hermes Agent v0.8.0
```

### 7. SSH key auth from other machines
On each client machine, add SSH public key to GitHub, then on Mac Mini:
```bash
mkdir -p ~/.ssh && chmod 700 ~/.ssh
echo "ssh-ed25519 AAAA... user@host" >> ~/.ssh/authorized_keys
chmod 600 ~/.ssh/authorized_keys
```

### 8. Git identity and PATH
```bash
git config --global user.email "z9t@users.noreply.github.com"
git config --global user.name "z9t"
git config --global init.defaultBranch main
echo 'export PATH=$HOME/.local/bin:$HOME/.hermes/venv/bin:$PATH' >> ~/.bashrc
echo 'export HERMES_CONFIG=$HOME/.hermes/config.yaml' >> ~/.bashrc
```

## Mac Mini Hardware Specs (2012)
- CPU: Intel Ivy Bridge (4 cores)
- RAM: 7.6GB
- Disk: ~219GB (2.5" HDD), ~196GB free after install
- Graphics: Intel HD Graphics 4000

## Useful Mac Mini Commands
```bash
ssh z9t@<LAN_IP>        # LAN access (e.g. 10.0.0.45)
ssh z9t@100.111.88.69  # Tailscale (z9t-macmini)
hostname               # Should show: z9t-Macmini
df -h /                # Disk usage
free -h                # Memory usage
tailscale status       # Tailscale connection
hermes --version       # hermes-agent version
```

## Vision API limitation
Local image files via path fail with vision. Workaround: upload to catbox first:
```bash
curl -s -F "reqtype=fileupload" -F "fileToUpload=@/tmp/img.jpg" https://catbox.moe/user/api.php
```
Then use the returned URL with vision_analyze.
