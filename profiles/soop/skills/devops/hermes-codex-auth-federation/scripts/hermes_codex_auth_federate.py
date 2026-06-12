#!/usr/bin/env python3
"""Federate Hermes OpenAI Codex auth across profiles.

Dry-run by default. Use --apply to promote one source profile's Codex auth to
~/.hermes/auth.json and clear per-profile openai-codex shadows so profiles use
Hermes' built-in global fallback.
"""
from __future__ import annotations

import argparse, base64, datetime as dt, hashlib, json, os, shutil, subprocess, sys
from pathlib import Path
from typing import Any

try:
    import yaml
except Exception:
    yaml = None

def real_user_home() -> Path:
    """Return the actual account home even when Hermes sets HOME to a profile sandbox."""
    home = Path.home()
    parts = home.parts
    if ".hermes" in parts:
        idx = parts.index(".hermes")
        # /Users/max/.hermes/profiles/runner/home -> /Users/max
        if idx >= 1:
            return Path(*parts[:idx])
    return home


USER_HOME = real_user_home()
ROOT = USER_HOME / ".hermes"
PROFILES = ROOT / "profiles"
BACKUPS = USER_HOME / "know" / "fleet" / "backups"
PROVIDER = "openai-codex"
DEFAULT_CODEX_BASE_URL = "https://chatgpt.com/backend-api/codex"
DEFAULT_CODEX_MODEL = "gpt-5.5"


def load_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"version": 1, "providers": {}}
    return json.loads(path.read_text())


def save_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    data["version"] = data.get("version") or 1
    data["updated_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
    tmp = path.with_name(f"{path.name}.tmp.{os.getpid()}")
    fd = os.open(str(tmp), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        json.dump(data, f, indent=2)
        f.write("\n")
    os.replace(tmp, path)


def digest(value: str | None) -> str:
    return hashlib.sha256((value or "").encode()).hexdigest()[:12] if value else ""


def jwt_exp_minutes(token: Any) -> int | None:
    if not isinstance(token, str) or token.count(".") < 2:
        return None
    try:
        payload = token.split(".")[1]
        payload += "=" * ((4 - len(payload) % 4) % 4)
        claims = json.loads(base64.urlsafe_b64decode(payload.encode()))
        exp = claims.get("exp")
        if not isinstance(exp, (int, float)):
            return None
        return int((float(exp) - dt.datetime.now(dt.timezone.utc).timestamp()) / 60)
    except Exception:
        return None


def home_for(name: str) -> Path:
    return ROOT if name == "default" else PROFILES / name


def homes() -> list[tuple[str, Path]]:
    out = [("default", ROOT)]
    if PROFILES.exists():
        out += sorted((p.name, p) for p in PROFILES.iterdir() if p.is_dir())
    return out


def codex(auth: dict[str, Any]) -> tuple[dict[str, Any] | None, list[dict[str, Any]]]:
    providers = auth.get("providers") if isinstance(auth.get("providers"), dict) else {}
    state = providers.get(PROVIDER) if isinstance(providers.get(PROVIDER), dict) else None
    pool = auth.get("credential_pool") if isinstance(auth.get("credential_pool"), dict) else {}
    raw_entries = pool.get(PROVIDER)
    entries = [e for e in raw_entries if isinstance(e, dict)] if isinstance(raw_entries, list) else []
    return state, entries


def cfg_provider(path: Path) -> str:
    if yaml is None or not path.exists():
        return ""
    try:
        data = yaml.safe_load(path.read_text()) or {}
        model = data.get("model") if isinstance(data.get("model"), dict) else {}
        return str(model.get("provider") or "")
    except Exception:
        return ""


def summary(name: str, home: Path) -> str:
    auth = load_json(home / "auth.json")
    state, entries = codex(auth)
    toks = state.get("tokens") if isinstance(state, dict) else None
    access = toks.get("access_token") if isinstance(toks, dict) else None
    refresh = toks.get("refresh_token") if isinstance(toks, dict) else None
    sources = ",".join(str(e.get("source", "?")) for e in entries)
    return f"{name:14} cfg={cfg_provider(home/'config.yaml') or '-':14} active={auth.get('active_provider') or '-':14} state={'yes' if state else 'no':3} pool={len(entries):2} exp_min={jwt_exp_minutes(access) if access else '-':>6} refresh={digest(refresh) or '-':12} sources={sources}"


def backup(path: Path, root: Path) -> None:
    if path.exists():
        dest = root / path.relative_to(ROOT)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, dest)


def update_config(path: Path) -> bool:
    if yaml is None or not path.exists():
        return False
    data = yaml.safe_load(path.read_text()) or {}
    model = data.get("model") if isinstance(data.get("model"), dict) else {}
    before = json.dumps(model, sort_keys=True, default=str)
    model["provider"] = PROVIDER
    model["base_url"] = DEFAULT_CODEX_BASE_URL
    if not model.get("default") or "/" in str(model.get("default")):
        model["default"] = DEFAULT_CODEX_MODEL
    data["model"] = model
    if before == json.dumps(model, sort_keys=True, default=str):
        return False
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True))
    return True


def run_z_companion(args: argparse.Namespace, local_exit: int) -> int:
    """Run the same federation on z9t-hub from a local invocation.

    This is intentionally one-way. It lets Max validate local soop and Z zsoop,
    then run one local command that updates both machines' profile sets. Tokens
    are not copied between machines; Z uses its own source profile.
    """
    if not getattr(args, "also_z", False):
        return local_exit
    if local_exit != 0:
        print("\nSkipping Z companion because local federation failed.", file=sys.stderr)
        return local_exit

    remote_script = getattr(args, "z_script", "") or "/home/z9t-hub/.hermes/profiles/zsoop/skills/devops/hermes-codex-auth-federation/scripts/hermes_codex_auth_federate.py"
    remote_python = getattr(args, "z_python", "") or "/home/z9t-hub/.hermes/hermes-agent/venv/bin/python"
    remote_host = getattr(args, "z_host", "") or "z9t-hub"
    remote_source = getattr(args, "z_source_profile", "") or "zsoop"

    remote_cmd = [remote_python, remote_script, "--source-profile", remote_source]
    if getattr(args, "apply", False):
        remote_cmd.append("--apply")
    if getattr(args, "set_codex_config", False):
        remote_cmd.append("--set-codex-config")
    # Deliberately do not forward --profiles: local and Z profile names differ.

    print(f"\n=== Z companion: {remote_host} source={remote_source} ===")
    ssh_cmd = ["ssh", remote_host, " ".join(shlex_quote(x) for x in remote_cmd)]
    return subprocess.call(ssh_cmd)


def shlex_quote(value: str) -> str:
    """Tiny shlex.quote equivalent to avoid depending on shell interpolation."""
    if not value:
        return "''"
    safe = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_@%+=:,./-"
    if all(ch in safe for ch in value):
        return value
    return "'" + value.replace("'", "'\"'\"'") + "'"


def federate_local(args: argparse.Namespace) -> int:

    src_home = home_for(args.source_profile)
    src_auth = load_json(src_home / "auth.json")
    src_state, src_pool = codex(src_auth)
    if not src_state and not src_pool:
        print(f"Source profile has no {PROVIDER}: {args.source_profile}", file=sys.stderr)
        return 2

    print("Current Codex auth summary (secrets hashed):")
    for name, home in homes():
        print("  " + summary(name, home))
    print("\nPlan: promote source Codex auth to global and clear local profile Codex shadows.")
    if not args.apply:
        print("DRY RUN ONLY. Re-run with --apply to write.")
        return 0

    stamp = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    broot = BACKUPS / f"hermes-codex-auth-federate-{stamp}"
    broot.mkdir(parents=True, exist_ok=True)

    global_auth_path = ROOT / "auth.json"
    backup(global_auth_path, broot)
    global_auth = load_json(global_auth_path)
    global_auth.setdefault("providers", {})[PROVIDER] = src_state
    if src_pool:
        global_auth.setdefault("credential_pool", {})[PROVIDER] = src_pool
    global_auth["active_provider"] = PROVIDER
    save_json(global_auth_path, global_auth)

    selected = set(args.profiles or [])
    changed: list[str] = []
    for name, home in homes():
        if name in {"default", args.source_profile} or (selected and name not in selected):
            continue
        auth_path = home / "auth.json"
        auth = load_json(auth_path)
        state, entries = codex(auth)
        cfgp = cfg_provider(home / "config.yaml")
        should_active = auth.get("active_provider") == PROVIDER or cfgp == PROVIDER
        touched = False
        if state or entries or should_active:
            backup(auth_path, broot)
            providers = auth.get("providers") if isinstance(auth.get("providers"), dict) else {}
            pool = auth.get("credential_pool") if isinstance(auth.get("credential_pool"), dict) else {}
            if PROVIDER in providers:
                providers.pop(PROVIDER, None); auth["providers"] = providers; touched = True
            if PROVIDER in pool:
                pool.pop(PROVIDER, None); auth["credential_pool"] = pool; touched = True
            if should_active:
                auth["active_provider"] = PROVIDER; touched = True
            if touched:
                save_json(auth_path, auth)
        if args.set_codex_config and (cfgp == PROVIDER or should_active):
            backup(home / "config.yaml", broot)
            touched = update_config(home / "config.yaml") or touched
        if touched:
            changed.append(name)

    print(f"Applied. Backup: {broot}")
    print("Changed profiles:", ", ".join(changed) if changed else "(none)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Federate Hermes OpenAI Codex auth across all profiles on this machine, optionally also z9t-hub.")
    ap.add_argument("--source-profile", default="soop", help="Local source profile whose Codex auth becomes this machine's global fallback")
    ap.add_argument("--apply", action="store_true", help="Write changes. Default is dry-run.")
    ap.add_argument("--set-codex-config", action="store_true", help="Also normalize Codex config for profiles already configured/active for Codex")
    ap.add_argument("--profiles", nargs="*", help="Optional local profile names to update instead of all matching profiles")
    ap.add_argument("--also-z", action="store_true", help="From the local Mac, also run the z9t-hub copy after local federation")
    ap.add_argument("--z-source-profile", default="zsoop", help="Z source profile when --also-z is used")
    ap.add_argument("--z-host", default="z9t-hub", help="SSH host for --also-z")
    ap.add_argument("--z-python", default="/home/z9t-hub/.hermes/hermes-agent/venv/bin/python", help="Remote Python for --also-z")
    ap.add_argument("--z-script", default="/home/z9t-hub/.hermes/profiles/zsoop/skills/devops/hermes-codex-auth-federation/scripts/hermes_codex_auth_federate.py", help="Remote script path for --also-z")
    args = ap.parse_args()

    local_exit = federate_local(args)
    return run_z_companion(args, local_exit)


if __name__ == "__main__":
    raise SystemExit(main())
