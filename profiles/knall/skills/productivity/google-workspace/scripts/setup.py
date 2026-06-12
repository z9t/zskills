#!/usr/bin/env python3
"""Google Workspace OAuth2 setup - Simplified PKCE workaround."""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
import base64
import secrets
import hashlib

HERMES_HOME = Path(os.getenv("HERMES_HOME", Path.home() / ".hermes"))
TOKEN_PATH = HERMES_HOME / "google_token.json"
CLIENT_SECRET_PATH = HERMES_HOME / "google_client_secret.json"
PKCE_CACHE = HERMES_HOME / ".google_pkce_cache.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.send",
    "https://www.googleapis.com/auth/gmail.modify",
    "https://www.googleapis.com/auth/calendar",
    "https://www.googleapis.com/auth/drive",
    "https://www.googleapis.com/auth/contacts.readonly",
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/documents.readonly",
]

REQUIRED_PACKAGES = ["google-api-python-client", "google-auth-oauthlib", "google-auth-httplib2"]
REDIRECT_URI = "http://localhost:1"


def install_deps():
    """Install Google API packages if missing."""
    try:
        import googleapiclient  # noqa: F401
        import google_auth_oauthlib  # noqa: F401
        print("Dependencies already installed.")
        return True
    except ImportError:
        pass

    print("Installing Google API dependencies...")
    try:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "--quiet", "--break-system-packages"] + REQUIRED_PACKAGES,
            stdout=subprocess.DEVNULL,
        )
        print("Dependencies installed.")
        return True
    except subprocess.CalledProcessError as e:
        print(f"ERROR: Failed to install dependencies: {e}")
        return False


def _ensure_deps():
    """Check deps are available."""
    try:
        import googleapiclient  # noqa: F401
        import google_auth_oauthlib  # noqa: F401
    except ImportError:
        if not install_deps():
            sys.exit(1)


def check_auth():
    """Check if stored credentials are valid."""
    if not TOKEN_PATH.exists():
        print(f"NOT_AUTHENTICATED: No token at {TOKEN_PATH}")
        return False

    _ensure_deps()
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request

    try:
        creds = Credentials.from_authorized_user_file(str(TOKEN_PATH), SCOPES)
    except Exception as e:
        print(f"TOKEN_CORRUPT: {e}")
        return False

    if creds.valid:
        print(f"AUTHENTICATED: Token valid at {TOKEN_PATH}")
        return True

    if creds.expired and creds.refresh_token:
        try:
            creds.refresh(Request())
            TOKEN_PATH.write_text(creds.to_json())
            print(f"AUTHENTICATED: Token refreshed at {TOKEN_PATH}")
            return True
        except Exception as e:
            print(f"REFRESH_FAILED: {e}")
            return False

    print("TOKEN_INVALID: Re-run setup.")
    return False


def store_client_secret(path: str):
    """Copy and validate client_secret.json."""
    src = Path(path).expanduser().resolve()
    if not src.exists():
        print(f"ERROR: File not found: {src}")
        sys.exit(1)

    try:
        data = json.loads(src.read_text())
    except json.JSONDecodeError:
        print("ERROR: File is not valid JSON.")
        sys.exit(1)

    if "installed" not in data and "web" not in data:
        print("ERROR: Not a Google OAuth client secret file.")
        sys.exit(1)

    HERMES_HOME.mkdir(parents=True, exist_ok=True)
    CLIENT_SECRET_PATH.write_text(json.dumps(data, indent=2))
    print(f"OK: Client secret saved to {CLIENT_SECRET_PATH}")


def _generate_pkce_pair():
    """Generate PKCE code_verifier and code_challenge."""
    # Generate a 128-char random string
    verifier = base64.urlsafe_b64encode(secrets.token_bytes(96)).decode("utf-8").rstrip("=")
    # Compute SHA256 hash
    challenge = base64.urlsafe_b64encode(
        hashlib.sha256(verifier.encode("utf-8")).digest()
    ).decode("utf-8").rstrip("=")
    return verifier, challenge


def get_auth_url():
    """Print the OAuth authorization URL and cache PKCE."""
    if not CLIENT_SECRET_PATH.exists():
        print("ERROR: No client secret stored. Run --client-secret first.")
        sys.exit(1)

    _ensure_deps()
    
    HERMES_HOME.mkdir(parents=True, exist_ok=True)
    
    # Generate PKCE pair
    verifier, challenge = _generate_pkce_pair()
    
    # Read client config
    with open(CLIENT_SECRET_PATH) as f:
        config = json.load(f)
    
    if "installed" in config:
        client_config = config["installed"]
    else:
        client_config = config["web"]
    
    # Build auth URL manually with PKCE
    from urllib.parse import urlencode
    
    params = {
        "response_type": "code",
        "client_id": client_config["client_id"],
        "redirect_uri": REDIRECT_URI,
        "scope": " ".join(SCOPES),
        "access_type": "offline",
        "prompt": "consent",
        "code_challenge": challenge,
        "code_challenge_method": "S256",
    }
    
    auth_url = f"https://accounts.google.com/o/oauth2/auth?{urlencode(params)}"
    
    # Cache verifier
    PKCE_CACHE.write_text(json.dumps({
        "verifier": verifier,
        "challenge": challenge,
    }))
    
    print(auth_url)


def exchange_auth_code(code: str):
    """Exchange auth code for token."""
    if not PKCE_CACHE.exists():
        print("ERROR: No cached PKCE data. Run --auth-url first.")
        sys.exit(1)

    _ensure_deps()
    
    # Extract code from URL if needed
    if code.startswith("http"):
        from urllib.parse import urlparse, parse_qs
        parsed = urlparse(code)
        params = parse_qs(parsed.query)
        if "code" not in params:
            print("ERROR: No 'code' parameter in URL.")
            sys.exit(1)
        code = params["code"][0]
    
    # Load PKCE verifier
    pkce_data = json.loads(PKCE_CACHE.read_text())
    verifier = pkce_data["verifier"]
    
    # Read client config
    with open(CLIENT_SECRET_PATH) as f:
        config = json.load(f)
    
    if "installed" in config:
        client_config = config["installed"]
    else:
        client_config = config["web"]
    
    # Exchange code for token directly
    import urllib.request
    import urllib.parse
    
    token_data = {
        "code": code,
        "client_id": client_config["client_id"],
        "client_secret": client_config["client_secret"],
        "redirect_uri": REDIRECT_URI,
        "grant_type": "authorization_code",
        "code_verifier": verifier,
    }
    
    req = urllib.request.Request(
        "https://oauth2.googleapis.com/token",
        data=urllib.parse.urlencode(token_data).encode("utf-8"),
        method="POST",
    )
    
    try:
        with urllib.request.urlopen(req) as response:
            token_response = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8")
        error_json = json.loads(error_body)
        print(f"ERROR: Token exchange failed: {error_json.get('error_description', error_json)}")
        print("The code may have expired. Run --auth-url to get a fresh URL.")
        sys.exit(1)
    except Exception as e:
        print(f"ERROR: Token exchange failed: {e}")
        sys.exit(1)
    
    # Save token
    HERMES_HOME.mkdir(parents=True, exist_ok=True)
    TOKEN_PATH.write_text(json.dumps(token_response, indent=2))
    PKCE_CACHE.unlink(missing_ok=True)
    print(f"OK: Authenticated. Token saved to {TOKEN_PATH}")


def revoke():
    """Revoke and delete token."""
    if not TOKEN_PATH.exists():
        print("No token to revoke.")
        return

    _ensure_deps()
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request

    try:
        creds = Credentials.from_authorized_user_file(str(TOKEN_PATH), SCOPES)
        if creds.expired and creds.refresh_token:
            creds.refresh(Request())

        import urllib.request
        urllib.request.urlopen(
            urllib.request.Request(
                f"https://oauth2.googleapis.com/revoke?token={creds.token}",
                method="POST",
            )
        )
        print("Token revoked with Google.")
    except Exception as e:
        print(f"Remote revocation failed: {e}")

    TOKEN_PATH.unlink(missing_ok=True)
    PKCE_CACHE.unlink(missing_ok=True)
    print(f"Deleted {TOKEN_PATH}")


def main():
    parser = argparse.ArgumentParser(description="Google Workspace OAuth setup")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--check", action="store_true", help="Check if auth is valid")
    group.add_argument("--client-secret", metavar="PATH", help="Store OAuth client_secret.json")
    group.add_argument("--auth-url", action="store_true", help="Print OAuth URL")
    group.add_argument("--auth-code", metavar="CODE", help="Exchange auth code for token")
    group.add_argument("--revoke", action="store_true", help="Revoke and delete token")
    group.add_argument("--install-deps", action="store_true", help="Install dependencies")
    args = parser.parse_args()

    if args.check:
        sys.exit(0 if check_auth() else 1)
    elif args.client_secret:
        store_client_secret(args.client_secret)
    elif args.auth_url:
        get_auth_url()
    elif args.auth_code:
        exchange_auth_code(args.auth_code)
    elif args.revoke:
        revoke()
    elif args.install_deps:
        sys.exit(0 if install_deps() else 1)


if __name__ == "__main__":
    main()
