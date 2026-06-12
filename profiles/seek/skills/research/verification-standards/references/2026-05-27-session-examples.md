# Verification Standards — May 27 Session Examples

## "It worked" when it didn't

The agent claimed session resume was "working" when the user could see it wasn't. Multiple times.
The user repeatedly corrected: "Stop saying things work when they don't."

**Pattern:** Declaring a fix complete before verification.
**Fix:** Verify before reporting. If you can't verify, say "I queued it" or "it should run" — never "it works."

## "I told theo it's resolved" when it wasn't

NotebookLM MCP issue — agent told theo-netops "it's resolved" after a partial fix. Some notebooks still rejected sources. The user caught this: "lies."

**Pattern:** Reporting closure on a partial fix.
**Fix:** Be specific about what changed. "Restart fixed the fresh notebooks but older ones still reject sources."

## "Want me to fire it now?" — three times

The same question appeared in three consecutive sessions (4, 5, 6). Each time the agent asked, the user said yes, and the cron never fired. Root cause: the agent searched the wrong sessions in state.db and concluded the conversation didn't exist.

**Pattern:** Searching wrong scope, reporting "not found" as fact.
**Fix:** Search ALL relevant DBs. If a user says a conversation happened, it happened — you just haven't found it yet.

## Creating 7 duplicate skills

The user asked to distill GSD skills. The agent created 7 "new" skills that were exact duplicates of existing skills with different names. The user: "Are you serious?"

**Pattern:** Writing before checking. Assuming a new name means a new concept.
**Fix:** Run a content comparison before creating any skill. If >50% procedural overlap with existing, patch the existing one instead.

## The M2 MacBook Pro claim

Agent claimed the user had an "M2 Mac Mini" with certainty. The user: "I know what I own. There is no such thing as an M2 Mac Mini in this house."

**Pattern:** Speaking from assumption, not knowledge.
**Fix:** If you don't know the user's hardware, don't name it. Ask, or describe what you see.
