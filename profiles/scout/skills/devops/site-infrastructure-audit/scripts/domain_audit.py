#!/usr/bin/env python3
"""Reusable site infrastructure audit.

Checks each target for:
- DNS resolution (A/AAAA)
- HTTPS and HTTP response status/final_url/server/content-type/size
- TLS subject + SAN + expiry for HTTPS hostname
- direct origin IP checks (http/https) and basic port reachability
- lightweight summary

Usage:
  python scripts/domain_audit.py --target llmia.online:45.32.246.246 --timeout 20
  python scripts/domain_audit.py --target llmia.live --timeout 20
  python scripts/domain_audit.py --target llmia.online:45.32.246.246 --target llmia.live:95.179.130.92
"""
from __future__ import annotations

import argparse
import json
import socket
import ssl
from typing import Dict, Optional, List

import requests


def check_dns(domain: str) -> Dict:
    try:
        infos = socket.getaddrinfo(domain, None)
        ips = []
        for info in infos:
            ip = info[4][0]
            if ip not in ips:
                ips.append(ip)
        return {"status": "ok", "ips": ips}
    except Exception as e:
        return {"status": "error", "error": str(e)}


def check_url(url: str, timeout: int = 20) -> Dict:
    try:
        resp = requests.get(url, timeout=timeout, allow_redirects=True)
        headers = {k.lower(): v for k, v in resp.headers.items()}
        return {
            "status": "ok",
            "status_code": resp.status_code,
            "final_url": resp.url,
            "server": headers.get("server"),
            "content_type": headers.get("content-type"),
            "content_length": len(resp.text),
            "cache_control": headers.get("cache-control"),
            "cf_cache_status": headers.get("cf-cache-status"),
            "location": headers.get("location"),
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

def check_tls(domain: str, timeout: int = 20) -> Dict:

    try:
        ctx = ssl.create_default_context()
        with socket.create_connection((domain, 443), timeout=timeout) as sock:
            with ctx.wrap_socket(sock, server_hostname=domain) as ssock:
                cert = ssock.getpeercert()
                return {
                    "status": "ok",
                    "subject": cert.get("subject"),
                    "sans": cert.get("subjectAltName"),
                    "not_after": cert.get("notAfter"),
                }
    except Exception as e:
        return {"status": "error", "error": str(e)}


def check_direct_ip(ip: str, scheme: str, timeout: int = 20) -> Dict:
    target = f"{scheme}://{ip}/"
    try:
        resp = requests.get(target, timeout=timeout, allow_redirects=False)
        headers = {k.lower(): v for k, v in resp.headers.items()}
        return {
            "status": "ok",
            "status_code": resp.status_code,
            "server": headers.get("server"),
            "content_length": len(resp.text),
            "cache_control": headers.get("cache-control"),
            "cf_cache_status": headers.get("cf-cache-status"),
            "location": headers.get("location"),
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

def check_open_port(ip: str, port: int, timeout: int = 5) -> Dict:

    try:
        with socket.create_connection((ip, port), timeout=timeout):
            return {"status": "ok"}
    except Exception as e:
        return {"status": "error", "error": str(e)}


def parse_target(token: str) -> tuple[str, Optional[str]]:
    if ":" in token:
        domain, expected_ip = token.rsplit(":", 1)
        return domain, expected_ip
    return token, None


def inspect_target(domain: str, expected_ip: Optional[str], timeout: int) -> Dict:
    result: Dict = {
        "domain": domain,
        "expected_origin_ip": expected_ip,
    }

    dns = check_dns(domain)
    result["dns"] = dns

    # Match expectation
    if expected_ip and dns.get("ips"):
        result["dns_match_expected"] = expected_ip in dns["ips"]

    result["https"] = check_url(f"https://{domain}/", timeout)
    result["http"] = check_url(f"http://{domain}/", timeout)
    result["tls"] = check_tls(domain, timeout)

    if expected_ip:
        result["origin_http"] = check_direct_ip(expected_ip, "http", timeout)
        result["origin_https"] = check_direct_ip(expected_ip, "https", timeout)
        result["origin_port_80"] = check_open_port(expected_ip, 80, timeout=5)
        result["origin_port_443"] = check_open_port(expected_ip, 443, timeout=5)

    # Helpful status booleans
    result["likely_cdn_proxy"] = False
    if dns.get("status") == "ok" and not dns.get("ips", []):
        result["likely_cdn_proxy"] = False
    if dns.get("status") == "ok" and not result.get("dns_match_expected") and expected_ip is not None and dns.get("ips"):
        # Typical when traffic is behind CDN/proxy or record is stale
        result["likely_cdn_proxy"] = True

    return result


def main(argv: Optional[List[str]] = None) -> int:
    p = argparse.ArgumentParser(description="Run DNS + site edge/origin health checks")
    p.add_argument("--target", action="append", required=True, help="Domain or domain:expected_ip")
    p.add_argument("--timeout", type=int, default=20)
    args = p.parse_args(argv)

    results = []
    for raw in args.target:
        domain, expected_ip = parse_target(raw)
        results.append(inspect_target(domain, expected_ip, args.timeout))

    print(json.dumps(results, indent=2, sort_keys=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
