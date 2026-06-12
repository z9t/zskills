# Idiot Check Hook — Setup & Reference

Post-output validation hook for the denuto (Australian legal) profile.
Runs after every turn via `transform_llm_output`.

## Hook Location

Canonical: `~/Code/vibelaw/scripts/idiot-check`
Runtime: `/Users/max/.hermes/agent-hooks/idiot-check`

## Config (denuto config.yaml)

```yaml
hooks:
  transform_llm_output:
    - command: "/Users/max/.hermes/agent-hooks/idiot-check"
      timeout: 10
```

## What It Checks

1. **Defamation risk** — named individuals appearing with negative descriptors
   (lied, stole, fraud, corrupt, criminal, incompetent, dishonest, etc.)
2. **Citation format** — flags `[YEAR] COURT NN` citations for AustLII verification.
   Hallucinated citations are a known AI failure mode.
3. **Unsupported claims** — bare assertions like "courts have held" or "the law
   requires" without specific legislation sections or case citations.

## What It Doesn't Check

- Does NOT verify whether citations actually exist on AustLII (that's the agent's job)
- Does NOT check for professional conduct/complaints issues
- Does NOT check state-specific law variations
- Does NOT block the response — it appends a warning block, doesn't prevent output

## Output Format

When issues found, appends:

```
---
### ⚠ Idiot Check

- ⚠ Defamation risk: named individual 'X' appears with potentially defamatory term 'Y'.
  Verify the statement is true, fair comment, or remove the name.
- 📋 Citation found: [2023] HCA 999 — verify this case exists on AustLII.
- 📋 Unsupported: response makes legal claims without citing legislation or case law.
```

## Testing

```bash
# Synthetic test
hermes -p denuto hooks test transform_llm_output

# Direct test with sample response
echo '{"extra":{"assistant_response":"Mr X stole code. Courts have held this is illegal."}}' \
  | /Users/max/.hermes/agent-hooks/idiot-check | python3 -m json.tool
```
