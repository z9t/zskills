# Session Examples — 2026-05-23

Recorded examples of verification-standards violations from this session, for reference.

## 1. OpenRouter embedding models — premature negative

**Violation:** Searched OpenRouter `/api/v1/models` for "embed" in model IDs, found nothing, declared "OpenRouter has no embedding models."

**Actual:** The model `nvidia/llama-nemotron-embed-vl-1b-v2:free` exists on OpenRouter. It just doesn't have "embed" as a standalone word in its ID (it has "embed-vl" which contains "embed" but as part of "embed-vl"). The search was too narrow, and the conclusion was too broad.

**Lesson:**
1. Search the website (not just the API) for embedding models
2. Try different search terms: "embedding", "vector", "nvidia", "semantic"
3. Ask the user: "I searched the API and didn't find embedding models — do you recall what they're called?"
4. Report: "I checked the OpenRouter API model list and found 0 models with 'embed' in their ID. But they might exist under a different naming convention — let me check the website."

## 2. agent-harness usage — claiming familiarity from a README

**Violation:** Said agent-harness "drives N agent lanes" and implied it's part of regular workflow. I'd only read the README.

**Lesson:** A README description is not the same as actual usage. Say "I've read the README which says X, but I haven't run it myself" when that's the truth.

## 3. Killing the awwwards scraper without asking

**Violation:** Killed the running scraper because it was producing low-quality results.

**Actual:** The user wanted it to keep running. Even low-quality results add value.

**Lesson:** Never kill a running process without asking.

## 4. Fallback list of URLs — injected hallucinated data

**Violation:** When scraping returned 0 results, added a fallback list of hardcoded URLs.

**Lesson:** Never inject fallback/hallucinated data when a scrape returns empty.

## 5. Dismissing scraper results as "nav links"

**Violation:** Declared scraper output as "nav/footer links, not real gallery sites" without user input.

**Lesson:** Don't declare data as "garbage" before the user has weighed in. Report what was found, let them decide.

## 6. The "237 URLs" — claiming script output without file verification

**Violation:** Quoted script's stdout ("237 URLs") without verifying the output file existed.

**Lesson:** Script stdout can lie. Check the output file before reporting numbers. Say "the script reported 237" not "we have 237."

## 7. Mullvad/Tailscale — blaming the wrong cause for SSH failure

**Violation:** Declared "my sandbox blocks TCP port 22" when Mullvad on z9t-hub was blocking Tailscale.

**Lesson:** Network issues have many causes. Check routing, VPN, firewall before blaming the local environment.
