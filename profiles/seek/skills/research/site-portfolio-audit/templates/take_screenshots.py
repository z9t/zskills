#!/usr/bin/env python3
"""Batch screenshot capture for audit pipeline. Uses Playwright headless Chromium.
Retry pattern: networkidle (30s) → load (60s) for heavy-JS sites."""
from pathlib import Path
from playwright.sync_api import sync_playwright

OUT_DIR = Path("/Users/max/Documents/redkey-audit/clients")

# === EDIT THIS DICT ===
CLIENTS = {
    "example": "https://example.com",
}

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 900})

    for name, url in CLIENTS.items():
        client_dir = OUT_DIR / name
        client_dir.mkdir(parents=True, exist_ok=True)
        out = client_dir / "screenshot.png"
        if out.exists():
            print(f"SKIP {name}")
            continue
        try:
            print(f"Shot: {name} -> {url}")
            try:
                page.goto(url, wait_until="networkidle", timeout=30000)
            except Exception:
                print(f"  networkidle timed out, retrying with 'load'...")
                page.goto(url, wait_until="load", timeout=60000)
            page.wait_for_timeout(3000)
            page.screenshot(path=str(out), full_page=True)
            print(f"  OK")
        except Exception as e:
            print(f"  FAIL: {e}")

    browser.close()
