# Research-informed rewrite/fork workflow

Use when the user asks to examine research sources plus one or more existing apps/plugins/repos, then create a new version in a target folder.

## Session pattern captured

Task shape: inspect web-application fingerprinting research (ScienceDirect/USENIX/OWASP), inspect local Wappalyzer/WebAppAnalyzer folders, then create a new app/plugin folder.

Useful workflow:

1. Fetch research sources into `/tmp/<task>_sources` first. Convert PDFs with `pdftotext`; strip HTML to readable text for quick source-grounded synthesis.
2. If a publisher blocks direct fetch (ScienceDirect returned HTTP 403), search by PII/title and use a public canonical/author-hosted copy. Record the DOI/title and explain the substitution in the final report.
3. Inspect local source trees with dependency/build exclusions. Avoid crawling or copying `node_modules`, `.git`, generated browser bundles, and huge icon/image trees unless specifically needed.
4. Identify the live data source separately from the useful architecture source. In the captured session, WebAppAnalyzer had current signature JSON; Wappalyzer had the CLI/webextension architecture and MV3 modernization notes.
5. Build the new folder as a small, owned scaffold rather than blindly copying the old app wholesale:
   - copy durable data/signatures;
   - write a fresh core around the desired behaviour;
   - include CLI + plugin/extension entrypoints if those existed in the inputs;
   - include README and research summary.
6. Preserve provenance from the research in the design. For fingerprinting tools this meant passive-by-default, optional aggressive probes, evidence-channel reporting, confidence, and feature vectors for later ML/clustering.
7. Add a focused smoke test and run syntax validation/build/test commands before final response.

## Implementation notes from Wappalyzer/WebAppAnalyzer-style rewrites

- WebAppAnalyzer-style technology pattern strings may contain semicolon metadata such as `;confidence:50;version:\1` encoded as `\\;` in JSON. Parse this metadata before compiling regexes.
- Some legacy patterns contain inline regex flags like `(?i)` that JavaScript RegExp rejects. Normalize or skip invalid patterns instead of letting one signature crash the scan.
- Cookie-name patterns can also be regex-like and invalid in JavaScript; compile with the same safe path as normal patterns and fall back to case-insensitive exact matching.
- For browser plugins/extensions, prefer Manifest V3-native service worker architecture over patching old MV2 background pages unless the user specifically wants legacy compatibility.

## Verification checklist

- New target folder exists and contains the expected app/plugin entrypoints.
- Tests or syntax checks pass.
- A live smoke test runs if network access is relevant and safe.
- Final response states source substitutions/blockers, exact paths created, and commands the user can run.
