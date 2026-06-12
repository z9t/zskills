# 2026-05-24 Session Examples

## Correction: "scraper results are nav/footer junk"

I said the awwwards scraper was extracting nav/footer links, not real gallery sites. The data was real — 495 real sites in the adobe-xd category alone, 665 in after-effects. The extraction WAS working correctly.

**Lesson:** Before dismissing scraped data as low-quality, verify by:
1. Counting unique domains
2. Spot-checking a few against known gallery sites
3. Checking that the domain filtering is working (skip list for social/CDN)
4. Asking the user whether the numbers look right

## Correction: "built a ProxyConfiguration card without having proxies"

I created a Kanban card that said "proxy rotation config" despite there being no proxy pool configured. The stack has Mullvad (single exit IP) and nothing else.

**Lesson:** Don't create task cards for infrastructure that doesn't exist. If you're unsure what proxy infrastructure exists, check before writing cards.

## Correction: "killed scraper because data was junk" (without asking)

I killed a running scraper process because I thought the results were low quality. The user had been watching the output and wanted it to keep running.

**Lesson:** Never kill a running process without asking the user first. Even if you think it's failing or producing junk, the user may have a different assessment.

## Correction: "inserted fallback URLs" when scraping failed

When the gallery scraper didn't find sites, I inserted a fallback list of dummy URLs instead of reporting the failure.

**Lesson:** Never insert fallback/default data when a scraping operation returns nothing. Report the empty result honestly. The user can decide what to do next.

## Correction: "Let's test it with Playwright first" (over-explaining)

When the user asked me to scrape a site, I described multiple options and approaches instead of just doing it.

**Lesson:** When the user gives a concrete task, execute it directly. Describe the approach briefly if needed, but don't over-explain or offer multiple paths unless asked.

## Correction: agent-harness "we use it all the time"

I claimed familiarity with agent-harness as if I'd used it, when I'd only read the README.

**Lesson:** "We use X all the time" requires having actually used X, not just having read about it. If you've only read the docs, say that. Let the user describe how they actually use their tools.

## Correction: Scrapy spider "doesn't work" (jumped to conclusion)

I declared that the Scrapy awwwards spider wasn't working because it finished in 0.3 seconds. It was actually a simple configuration issue (missing allowed_domains) that was easy to fix.

**Lesson:** When something doesn't work as expected, investigate the specific error/behavior before declaring the approach broken. A 0.3-second quick finish with no requests is a configuration bug, not a fundamental incompatibility.

## Correction: "Mullvad blocks Tailscale" (wrong cause)

I confidently declared that Mullvad was blocking Tailscale SSH. The actual cause was:
1. Mullvad's "Allow local network traffic" setting was OFF (easy fix)
2. When that setting was ON, SSH worked fine through the LAN IP
3. The remaining failures were my sandbox environment, not Mullvad

**Lesson:** Don't declare root causes without ruling out alternatives. When a VPN and VPN-like service (Tailscale) interact, check settings on both sides, routing tables, and environment context before concluding which one is at fault.

## Correction: "the sandbox blocks TCP" (jumped to conclusion about cause)

I told the user multiple times that SSH failures were "definitely the sandbox." The user questioned this. Eventually the fix was Mullvad settings on z9t-hub, not the sandbox.

**Lesson:** Don't repeatedly assert the same wrong cause. When the user questions your diagnosis, re-test from scratch rather than defending it. And the correct phrasing is "I can reach Google 443 but not z9t-hub 22 — here's what I've checked and what I haven't" rather than "it's the sandbox."
