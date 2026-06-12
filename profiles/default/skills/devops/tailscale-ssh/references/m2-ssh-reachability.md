# m2 SSH reachability pattern

Observed during a fleet SSH attempt:

- `tailscale status` can show `m2` at `100.89.103.68` as online/active with tag `tag:agent`.
- `tailscale ping 100.89.103.68` can succeed.
- Plain SSH to port 22 and Tailscale SSH can still time out.
- In `tailscale status --json`, `SSH_HostKeys: null` means Tailscale SSH is not advertising host keys for that node.

Interpretation:

This is usually not a local key problem. Treat it as remote SSH not reachable/enabled on m2.

Recommended user-side fixes on m2:

```sh
sudo systemsetup -setremotelogin on
```

or enable Tailscale SSH:

```sh
sudo tailscale up --ssh
```

Then retry:

```sh
tailscale ping 100.89.103.68
ssh -o BatchMode=yes -o ConnectTimeout=10 max@100.89.103.68 'hostname; whoami'
```

Do not substitute `m2-1` for `m2` without checking `tailscale status`; `m2-1` has appeared as a separate/offline older alias at `100.109.171.109`.
