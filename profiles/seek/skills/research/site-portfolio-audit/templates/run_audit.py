#!/usr/bin/env python3
"""Multi-site audit pipeline driver — runs whiffler, rizzfizz, domain-intel, scrapling against a URL list.
Usage: python3 run_audit.py
Edit CLIENTS dict below with your site URLs."""
import os, json, subprocess, sys, time, re
from pathlib import Path
from urllib.parse import urlparse

AUDIT_DIR = Path("/Users/max/Documents/redkey-audit")
CLIENTS_DIR = AUDIT_DIR / "clients"
WHIFFLER_CLI = "/Users/max/Documents/Code/whiffler/src/cli/whiffler.js"
RIZZFIZZ_CLI = "/Users/max/Documents/Code/rizzfizz/bin/cli.js"

# === EDIT THIS DICT WITH YOUR SITES ===
CLIENTS = {
    "example-client": "https://example.com",
}

def run(cmd, timeout=60):
    try:
        r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=timeout)
        return r.stdout.strip(), r.stderr.strip(), r.returncode
    except subprocess.TimeoutExpired:
        return "", "TIMEOUT", -1

def run_whiffler(client_name, url, out_dir):
    print(f"  [whiffler] {url}")
    out_file = out_dir / "whiffler-scan.json"
    stdout, stderr, code = run(f"node {WHIFFLER_CLI} --json --timeout 20000 {url}", timeout=30)
    if code == 0 and stdout:
        out_file.write_text(stdout)
        try:
            data = json.loads(stdout)
            return {"status": "ok", "technologies": len(data.get("technologies", [])), "url": data.get("url", url)}
        except json.JSONDecodeError:
            return {"status": "error", "error": "Invalid JSON"}
    out_file.write_text(stdout + "\n---\n" + stderr)
    return {"status": "error", "error": stderr[:200]}

def run_rizzfizz(client_name, url, out_dir):
    print(f"  [rizzfizz] {url}")
    whiffler_file = out_dir / "whiffler-scan.json"
    out_file = out_dir / "rizzfizz-tech-context.json"
    if not whiffler_file.exists():
        return {"status": "skipped", "reason": "no whiffler output"}
    stdout, stderr, code = run(
        f"cd /Users/max/Documents/Code/rizzfizz && node bin/cli.js tech-scan --input {whiffler_file} --out {out_file}",
        timeout=30)
    if out_file.exists():
        try:
            data = json.loads(out_file.read_text())
            return {"status": "ok", "summary": data.get("summary", "")[:200]}
        except:
            return {"status": "ok", "note": "file written"}
    return {"status": "error", "error": stderr[:200]}

def run_domain_intel(client_name, url, out_dir):
    print(f"  [domain-intel] {url}")
    domain = urlparse(url).netloc.split(":")[0]
    out_file = out_dir / "domain-intel.json"
    intel = {"domain": domain, "url": url}
    whois_out, _, _ = run(f"whois {domain}", timeout=15)
    intel["whois_summary"] = "\n".join(
        [l for l in whois_out.split("\n") if any(k in l.lower() for k in
            ["registrar", "creation", "expir", "name server", "registrant", "organisation", "org-name"])]
    )[:1000]
    for rtype in ["A", "AAAA", "MX", "NS", "TXT", "CNAME"]:
        dig_out, _, _ = run(f"dig +short {rtype} {domain}", timeout=10)
        if dig_out:
            intel[f"dns_{rtype}"] = dig_out.split("\n")
    ssl_out, _, _ = run(
        f"echo | openssl s_client -servername {domain} -connect {domain}:443 2>/dev/null | openssl x509 -noout -issuer -subject -dates 2>/dev/null",
        timeout=15)
    if ssl_out:
        intel["ssl_cert"] = ssl_out
    headers_out, _, _ = run(f"curl -sI -L --max-time 10 {url} 2>/dev/null", timeout=15)
    if headers_out:
        intel["http_headers"] = headers_out.split("\n")
    out_file.write_text(json.dumps(intel, indent=2, default=str))
    return {"status": "ok", "domain": domain, "fields": list(intel.keys())}

def run_scrapling(client_name, url, out_dir):
    print(f"  [scrapling] {url}")
    out_file = out_dir / "scrapling-content.md"
    stdout, stderr, code = run(
        f"curl -sL --max-time 20 -H 'User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36' {url} 2>/dev/null",
        timeout=25)
    if stdout and len(stdout) > 100:
        title_match = re.search(r'<title[^>]*>(.*?)</title>', stdout, re.IGNORECASE)
        title = title_match.group(1).strip() if title_match else "No title found"
        (out_dir / "scrapling-raw.html").write_text(stdout)
        text = re.sub(r'<script[^>]*>.*?</script>', '', stdout, flags=re.DOTALL | re.IGNORECASE)
        text = re.sub(r'<style[^>]*>.*?</style>', '', text, flags=re.DOTALL | re.IGNORECASE)
        text = re.sub(r'<[^>]+>', ' ', text)
        text = re.sub(r'\s+', ' ', text).strip()
        md = f"# {client_name} — Content Scrape\n\n**URL:** {url}\n**Title:** {title}\n**Content Length:** {len(stdout)} chars HTML, ~{len(text)} chars text\n\n## Extracted Text\n\n{text[:2000]}...\n"
        out_file.write_text(md)
        return {"status": "ok", "title": title, "html_size": len(stdout), "text_size": len(text)}
    return {"status": "error", "error": f"No content ({len(stdout)} bytes)"}

def main():
    results = {}
    for client_name, url in CLIENTS.items():
        print(f"\n{'='*60}\nCLIENT: {client_name} -> {url}\n{'='*60}")
        client_dir = CLIENTS_DIR / client_name
        client_dir.mkdir(parents=True, exist_ok=True)
        client_result = {"url": url}
        client_result["whiffler"] = run_whiffler(client_name, url, client_dir)
        time.sleep(1)
        client_result["rizzfizz"] = run_rizzfizz(client_name, url, client_dir)
        time.sleep(1)
        client_result["domain_intel"] = run_domain_intel(client_name, url, client_dir)
        time.sleep(1)
        client_result["scrapling"] = run_scrapling(client_name, url, client_dir)
        results[client_name] = client_result
    (AUDIT_DIR / "pipeline-summary.json").write_text(json.dumps(results, indent=2, default=str))
    print(f"\nDone. {len(results)} sites. Summary: {AUDIT_DIR / 'pipeline-summary.json'}")

if __name__ == "__main__":
    main()
