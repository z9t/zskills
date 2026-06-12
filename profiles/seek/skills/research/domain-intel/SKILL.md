---
name: domain-intel
description: "Passive OSINT for domains — subdomain discovery (crt.sh), SSL, WHOIS, DNS records, domain availability checks. Uses Python stdlib. No external dependencies."
---

# Domain Intelligence

Passive OSINT via Python stdlib. No external dependencies.

## Script location

`/Users/max/.hermes/skills/research/domain-intel/scripts/domain_intel.py`

## Commands

```bash
python3 domain_intel.py subdomains example.com   # via crt.sh Certificate Transparency
python3 domain_intel.py ssl example.com           # SSL certificate inspection
python3 domain_intel.py whois example.com         # WHOIS lookup
python3 domain_intel.py dns example.com           # DNS records
python3 domain_intel.py available example.com     # domain availability check
python3 domain_intel.py bulk example.com github.com google.com --checks ssl,dns
```

All output is structured JSON.

## Use in eval pipelines

When running multi-tool site analysis (whiffler + designlang + domain-intel + rizzfizz), domain-intel provides:
- Subdomain discovery (crt.sh Certificate Transparency logs)
- SSL certificate details
- DNS records (A, AAAA, MX, NS, TXT)
- WHOIS registrar and expiry
- Domain availability

## Use case: gallery site evaluation

When evaluating gallery sites from minimal.gallery or land-book.com, run domain-intel alongside whiffler to get the full picture of each site:
- whiffler: frontend tech detection
- domain-intel: infrastructure + hosting + registration
- designlang: design language extraction
