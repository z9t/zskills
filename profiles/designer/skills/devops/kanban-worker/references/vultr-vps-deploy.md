# Vultr VPS Deployment — Common Pitfalls

## SSH Key Authentication: ssh_keys field is unreliable

The Vultr API's `ssh_keys` field (UUID reference to stored account keys) **does not reliably apply** keys to new instances. Even when:
- The SSH key ID is valid and present on the account
- The instance creation call returns HTTP 202
- The instance boots and returns a password

...the `ssh_keys` attachment silently fails. New instances come up with no SSH key auth, password-only.

### Working approach: cloud-init user-data with #cloud-config

Use the `user_data` field on instance creation with a cloud-config block. This reliably injects:
- SSH authorized_keys
- Users/groups
- Run commands on first boot

```python
cloud_config = """#cloud-config
ssh_authorized_keys:
  - ssh-rsa AAAAB3... user@host
runcmd:
  - systemctl restart ssh
"""

resp = vultr_api("POST", "/v2/instances", {
    "region": "ams",
    "plan": "vc2-1c-2gb",
    "os_id": 1743,  # Ubuntu 22.04 LTS
    "user_data": base64.b64encode(cloud_config.encode()).decode(),
})
```

### Adding keys post-provision (if ssh_keys failed)

If the instance is already running and you have password access via `sshpass`:

```bash
sshpass -p '<password>' ssh -o StrictHostKeyChecking=no root@<ip> <<'EOF'
mkdir -p ~/.ssh
chmod 700 ~/.ssh
echo 'ssh-rsa AAAAB3...' >> ~/.ssh/authorized_keys
chmod 600 ~/.ssh/authorized_keys
EOF
```

Then verify key auth works before proceeding.

## SSH Key account-level addition

Local `id_ed25519` pubkey must be added to Vultr account BEFORE it can be injected via cloud-init. Use the Vultr API:

```bash
# Get the pubkey content
cat ~/.ssh/id_ed25519.pub

# Add to Vultr account
curl -X POST "https://api.vultr.com/v2/ssh-keys" \
  -H "Authorization: Bearer $VULTR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name":"local-workstation","ssh_key":"ssh-rsa AAAA... user@host"}'
```

The returned `id` is the SSH key UUID for reference (not used in cloud-init, but useful for audit).

## Instance OS choice: os_id matters

- **Ubuntu 22.04 LTS (os_id 1743)**: cloud-init user-data reliable, default password returned
- **Ubuntu 24.04 LTS (os_id 2284)**: cloud-init works but some images don't return default password predictably
- Stick with 22.04 LTS for cloud-init workflows until 24.04 image stabilizes

## DNS + Cloudflare token scope

When provisioning a VPS that needs DNS updated via Cloudflare API, verify token permissions BEFORE spinning up the instance:

- `zone:read` alone → can list zones, cannot edit records
- Need `zone:edit` + `dns:edit` for A/AAAA/CNAME record create/update/delete

Test with:
```bash
curl -X POST "https://api.cloudflare.com/client/v4/zones/$ZONE_ID/dns_records" \
  -H "Authorization: Bearer $CF_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"type":"A","name":"test","content":"1.1.1.1"}'
```

If returns `{"code":10000,"message":"Invalid API Token"}` → token lacks edit permission.

## Workflow summary for a new VPS + site deploy

1. Add local pubkey to Vultr account (if not already present)
2. Create instance with cloud-init user-data (not ssh_keys field)
3. Wait for password from response → connect with sshpass
4. Install nginx, configure, upload site
5. Add SSH key to authorized_keys for future passwordless access
6. Verify SSH key auth works
7. Point DNS A record (requires CF token with zone:edit)
8. Install certbot + provision TLS

## Key IPs from this session

- **llmia.live VPS**: `95.179.130.92` (instance `a179086c-74f0-4521-a2fa-ec80edd9902c`)
- **Failed instances**: `95.179.137.119` (f54b32d6), `95.179.186.63` (b3e86fba) — destroyed
- **Cloudflare zone**: `4cee333b2e322057e2e8b390c8a14551` for llmia.live
