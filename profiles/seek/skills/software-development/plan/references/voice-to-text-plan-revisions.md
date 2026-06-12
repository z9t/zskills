# Handling Voice-to-Text Plan Revisions

Max uses dictation (voice-to-text). Feedback on plans often arrives as a long stream-of-consciousness with multiple corrections interleaved. This is a pattern, not an exception.

## The Pattern

1. **Write the initial plan** — be thorough, concrete, include directory trees and tables
2. **User responds with a voice-to-text stream** — dense feedback, corrections, additions
3. **Your job**: parse, apply, flag

## How to Parse

### Clear Corrections (apply immediately)
- Concrete facts: "M1 Max 32GB not M2", "Bitwarden not 1Password"
- Placement commands: "put X in Y folder", "move Z to dept A"
- Naming: "call it t-perfeng, prefix t- like zsoop"
- Structure: "isolate Dr Tim, link don't inline"

### Ambiguous Sections (flag, don't guess)
Voice-to-text garbles. Common garbling patterns:
- "no" could be "know" (department name)
- "Zed" could be "z" (z9t-hub) or "said"
- Names run together: "Danuto" = "denuto"
- Hardware specs get scrambled: "2916" = "2016"

When unclear, ask with specific options:
  "denuto → know (legal-based) or → drtim (sent to him)?"
Not:
  "where should denuto go?" (too vague)

### Resolved/Remaining Tracker
After each revision round, include:
```
**Resolved**: [list]
**Remaining**: [numbered questions]
```
This keeps the conversation tight and avoids re-litigating settled points.

## When to Push Back

- Contradictions: "denuto in know" + "denuto to Dr Tim" — flag the contradiction
- Missing info: "you mentioned 6 profiles but only listed 4"
- Hardware/credential conflicts: if memory says one thing and user says another, note the discrepancy

## File Updates

When a plan revision changes facts stored elsewhere:
- Update the plan file (primary)
- Update memory files (memory.md, user.md)
- Update org-ref/ reference files if they exist
- Note what was changed in your response

Don't silently update — tell the user "updated X, Y, Z files."
