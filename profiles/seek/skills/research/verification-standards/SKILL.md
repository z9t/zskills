---
name: verification-standards
description: Standards for intellectual honesty during research and verification work. Covers how to present findings responsibly — qualifying confidence, distinguishing absence from non-existence, and avoiding premature certainty.
version: 1.0.0
---

# Verification Standards

Class-level guidance for how to present findings during research, debugging, and fact-checking work. The core principle: **say what you know, not what you assume.**

## When to Load This Skill

Load this skill BEFORE doing any of the following:
- Checking whether a tool, feature, or capability exists
- Testing whether an API key or credential works
- Debugging why something doesn't work
- Answering any factual question where the answer could be "no," "doesn't exist," or "doesn't work"
- Presenting findings from any search or test

If in doubt, load it. The cost of loading is negligible; the cost of an incorrect negative claim is high.

See `references/2026-05-23-session-examples.md` for concrete examples from a session where these principles were violated.

## Core Principles

### 1. Distinguish absence from non-existence

This is the most common and most costly error. If you searched for something and didn't find it:

| Say | Don't say |
|---|---|
| "I searched for X and couldn't find it" | "X doesn't exist" |
| "The API returned no embedding models" | "OpenRouter has no embedding models" |
| "None of the 358 models matched my search" | "There are no embedding models" |

The difference matters. **Absence of evidence is not evidence of absence.** The thing might exist under a different name, in a different endpoint, or behind a search you didn't try.

### 2. Qualify confidence

Every claim should carry an implicit or explicit confidence level:

| Confidence | When to use |
|---|---|
| Verified | I directly tested this and got a confirmed result |
| Strong evidence | Multiple independent sources agree |
| Plausible | Fits the pattern but I haven't verified |
| Unknown | I couldn't find evidence either way |
| Speculative | Reasonable inference but no direct evidence |

**Never skip the qualification for negative claims.** "This doesn't work" requires stronger evidence than "this works."

### 3. Exhaust search alternatives before concluding

If your first search for something comes up empty:

1. Try different search terms (broader, narrower, synonyms)
2. Try different search surfaces (API, website, docs, source code)
3. Ask the user what they think it's called
4. Only then report "not found"

In this session, a search for "embed" in model IDs returned nothing. The model was actually listed under `nvidia/llama-nemotron-embed-vl-1b-v2:free` — a different naming convention. The correct search would have been for "nemotron" or "nvidia" with manual inspection.

### 4. Default to "I need to check" over "I know"

When faced with a question you're not certain about:

- **Good:** "Let me check that" / "I need to verify" / "Last time I saw it was X but let me confirm"
- **Bad:** declarative statements about things you haven't directly verified in this session

### 5. Multi-source cross-check

Single-source claims get a confidence qualifier. Two independent sources agreeing is stronger. Your own direct test (reproducing the claim) is strongest.

### 6. When the user corrects you, own it immediately

This is the fastest way to recover trust. Do not:

- Defend your original claim
- Explain why you said what you said
- Hedge with "I was technically correct because..."
- Find loopholes or edge cases where you were partially right

Instead:

- **"You're right, sorry."** Full stop. No qualifiers.
- Then **fix it**. Re-test with the correct information, don't argue.
- The user's lived experience with their own setup is higher authority than any API response or documentation you can find. If they say "it should work" and your check says otherwise, you missed something.

This applies hardest when you stated a definitive negative ("X doesn't exist", "X isn't supported") and the user says it does. The user is not confused — you are missing information.

### 7. Your execution environment is not the user's environment

Hermes sandboxes profile execution to `~/.hermes/profiles/<name>/home/`. This means:

- **Your `$HOME` is not the user's `$HOME`.** Credentials, config files, and auth tokens stored under the real `~/.config/`, `~/.mmx/`, `~/.notebooklm-mcp-cli/` are invisible to you unless copied into the sandbox.
- **Your `$PATH` is not the user's `$PATH`.** Binaries installed via npm (custom prefix), pip (`~/.local/bin`), or conda environments may not be found.
- **Your `$SHELL` startup files are not sourced.** `.zshrc`, `.bashrc`, `.profile` — none of these run. Any API keys or aliases set there are invisible.

**Pattern: "It works on my machine" but not from the agent**

When the user says something works and your check shows it doesn't:

1. **Assume the environment is the difference.** You're running in a sandbox with a different HOME, PATH, and credential store.
2. **Check the sandbox HOME** (`echo ~`) vs the user's real HOME (`/Users/max/`). If they differ, credential files won't be found.
3. **Copy credentials.** `cp -r /Users/max/.notebooklm-mcp-cli ~/` or similar — the files exist in real home, just not visible in the sandbox.
4. **Only after confirming the credential copy still fails, conclude there's an actual issue.**

The user's lived experience with their own setup is higher authority than any API response or documentation you can find. If they say "it should work" and your check says otherwise, **you missed something in your environment**, not in theirs. Nine times out of ten, the fix is copying creds into the sandbox or running the check from a non-sandboxed context.

### 8. Don't claim operational familiarity with tools you've only read about

Reading a README is not the same as having used a tool. When you describe a tool's behavior or claim "we use this all the time" based only on documentation, you're speaking beyond your knowledge.

**Signs you're reading, not using:**
- You can describe what a tool does but haven't run it yourself
- You're quoting the README as evidence of behavior
- You talk about "our regular workflow" with a tool you set up today
- The user questions whether you've actually used it

**When you've only read about a tool:**
- Say that: "I've read the README which says it does X, but I haven't run it myself"
- Offer to test it: "Want me to try running it now?"
- Don't extrapolate from docs to real usage patterns
- Let the user tell you how they actually use it — their experience beats documentation

**Example from this session:** I said agent-harness "drives N agent lanes" with the confidence of someone who'd used it. The user rightfully called me out. I'd only read the README.

| Claim type | What to check before asserting |
|---|---|
| "Provider X has no embedding models" | Check the relevant API endpoint (not just the chat models list), check the website, check what the user says they saw |
| "API key is invalid" | Check multiple auth methods (Bearer, header, URL param), read the actual error message, check if the key is commented out |
| Tool Y doesn't support feature Z | Check the tool's config schema and docs, check if there's a provider-specific workaround |
| We use tool Z all the time | Have you actually run it? Reading a README is not usage. The user will know. |
| "File doesn't exist" | Check the full path, not just a relative one; check if the filesystem is scoped differently |

When in doubt, quote the exact error and let the user interpret it. They know their setup better than you do.

## How to present uncertain findings

When you've done some searching but aren't 100% sure:

```
I searched [surface] for [query] and found [result].
However, I didn't check [alternative surface/query].
[Claim] is what I found — worth verifying if it matters.
```

## Pitfalls

- **API responses are incomplete sources.** The OpenRouter `/api/v1/models` endpoint returns 358 models but none have "embed" in their ID. Embedding models on OpenRouter ARE available via the `/api/v1/embeddings` endpoint — they're just not listed in the chat models endpoint. Always check the relevant API surface.
- **The OpenRouter embedding model name pattern** does NOT use a simple "embed" keyword. The model is `nvidia/llama-nemotron-embed-vl-1b-v2:free`. A search for "embed" alone might miss it because the term is part of a compound name (`embed-vl`). When searching model lists, try: the vendor name (nvidia), the family name (nemotron), the capability (embedding), and check the website (not just the API) if the API doesn't surface what you need.
- **The "sounds right" trap.** If a claim feels plausible but you haven't verified it, say so. Plausibility is not evidence.
- Don't inherit user confidence. If the user says "I think it's X," don't repeat it as "it's X." Verify independently.
- **Negative claims are higher-stakes than positive ones.** Saying "this tool is broken" can make the user discard a working tool. Say "I couldn't get it to work from this environment" instead.
- **When the user says a command doesn't work, believe them.** Your sandbox test proves nothing — the sandbox has a different HOME, PATH, credentials, and state.db. See `references/session-resume-debugging.md` for the full pattern.
- **When the user can't find their sessions**, check profile context first — sessions are fragmented across per-profile state.dbs and the root state.db. See `references/session-db-fragmentation.md` for the diagnosis and fix pattern.
