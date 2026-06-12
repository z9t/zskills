---
name: abn-validator
description: >
  Australian Business Number (ABN) lookup and validation via the ABR public
  register — verifies entity name, ABN status, entity type, GST registration,
  and business location. Use when you need to validate an ABN, check if a
  business is registered, verify GST status, or look up entity details.
  Call the script at ~/Code/vibelaw/scripts/abn-lookup.py. Use when user
  says "check this ABN", "validate ABN", "ABN lookup", "is this business
  registered", "GST status", "ABR lookup".
argument-hint: "[provide the ABN to look up — spaces and dashes are fine]"
---

# ABN Lookup & Validation — Australian Business Register

## Purpose

Every Australian business has an ABN. The ABR public register tells you whether
a business is real, what type of entity it is, where it's located, and whether
it's registered for GST. This skill provides ABN validation and lookup via
the official ABR public website.

**The goal:** verify an ABN in seconds and return structured data — entity name,
status, type, GST registration, and business location.

## How It Works

A Python script queries the ABR public website at `abr.business.gov.au` and
extracts structured data from the HTML response. No API key is needed — this
uses the public-facing website.

**Rate limit:** the ABR is a government service. Keep requests to ~1/second.
Don't batch thousands of lookups through this tool.

## Using the Script

### Basic Lookup

```bash
python3 ~/Code/vibelaw/scripts/abn-lookup.py 51 824 753 556
```

Output:
```
  Entity name: AUSTRALIAN TAXATION OFFICE
  ABN status: Active from 01 Nov 1999
  Entity type: Commonwealth Government Entity
  Goods & Services Tax (GST): Registered from 01 Jul 2000
  Main business location: NSW 2640
  ABN: 51 824 753 556
```

### JSON Output (for programmatic use)

```bash
python3 ~/Code/vibelaw/scripts/abn-lookup.py --json 51824753556
```

```json
{
  "Entity name": "AUSTRALIAN TAXATION OFFICE",
  "ABN status": "Active from 01 Nov 1999",
  "Entity type": "Commonwealth Government Entity",
  "Goods & Services Tax (GST)": "Registered from 01 Jul 2000",
  "Main business location": "NSW 2640",
  "ABN": "51 824 753 556"
}
```

### What the Fields Mean

| Field | Meaning |
|---|---|
| **Entity name** | Legal name of the entity (not trading name) |
| **ABN status** | Active (from date) / Cancelled (from date) / Inactive |
| **Entity type** | Pty Ltd / Public Company / Individual/Sole Trader / Partnership / Trust / Government Entity / etc. |
| **GST** | Registered (from date) / Not registered |
| **Main business location** | Postcode and state of the main business address |
| **ABN** | The ABN in formatted display (XX XXX XXX XXX) |

### ABN Format

An ABN is 11 digits. The first 9 digits are derived from the ACN (for companies)
or another identifier. The last 2 digits are check digits.

Format (display): `XX XXX XXX XXX` (spaces every 3 digits from the left, with
the last group being 2 digits).

The script accepts ABNs with or without spaces and dashes.

### When It Doesn't Work

**Inactive or cancelled ABNs:** May show limited data or a "not found" result.

**Recently registered:** ABR can take up to 28 days to update. New ABNs may
not appear immediately.

**Historical entries:** If an entity's ABN was cancelled, some fields may show
as blank — the ABR retains limited data for historical lookups.

**The script returns no results:** The ABN may be invalid (check digit fails),
cancelled with no retained data, or the website may have changed its structure.

## Practical Use Cases

### 1. Validate a Supplier or Contractor

Before engaging a new supplier, check their ABN is active and GST registered.
This confirms they're a legitimate business and you can claim GST credits on
their invoices.

### 2. Verify a Business Is Real

Before paying an invoice or entering a contract, verify the entity name matches
what they've told you. If "XYZ Pty Ltd" on the invoice shows as "ABC Pty Ltd"
on the ABR, that's a red flag.

### 3. Check GST Registration

If a business charges GST on their invoice but isn't registered for GST, you
can't claim the input tax credit. The ABR tells you whether they're registered
and from what date.

### 4. Confirm Entity Type

Is the entity a company (limited liability) or a sole trader (unlimited
liability)? The ABR tells you. This matters for credit risk and contract
counterparty assessment.

### 5. Due Diligence

ABN lookup is a basic due diligence step for any Australian business
transaction. It's free, fast, and answers most of the "who am I dealing with"
questions.

## Limitations

- **Not a credit check.** The ABR tells you registration status, not financial
  health. For credit assessment, use a credit reporting agency
- **Not ASIC.** Company details (directors, shareholders, registered office)
  are on the ASIC register, not the ABR. The ABR has entity name, type, ABN,
  GST, and location only
- **Trading names may differ.** The entity name on the ABR is the legal name.
  The business may trade under a different name (registered with ASIC).
  The ABR no longer collects trading names (stopped May 2012)
- **No director information.** For that, search the ASIC register at
  https://connectonline.asic.gov.au
- **No historical searches.** The ABR shows current or last-known data, not
  a full history of changes

## Reference

- ABR public lookup: https://abr.business.gov.au
- ABR ABN lookup tool: https://abr.business.gov.au/SearchByAbn.aspx
- ASIC register (company details): https://connectonline.asic.gov.au
- ABN format specification: https://www.ato.gov.au
- Script location: `~/Code/vibelaw/scripts/abn-lookup.py`
