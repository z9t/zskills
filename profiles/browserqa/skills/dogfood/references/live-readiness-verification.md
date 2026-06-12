# Live readiness verification pitfalls

Use this reference when QAing a browser app, hardware-backed UI, or local service where a previous report says PASS but the user asks for readiness or says it is not ready.

## False-positive pattern observed

A local app can appear healthy while the actual browser path is broken:

- A process is listening on the expected port.
- `/api/status` returns OK.
- Old reports/screenshots say PASS.
- But the page loads from an older/stale server process or a different base URL than the verification script.
- Page-critical endpoints return 404/500, so DOM readiness and user flows fail.

The health endpoint is only one cell in the grid. It is not the board.

## Required reset when challenged

If the user says the result is not ready:

1. Treat the prior PASS as suspect.
2. Re-run from live state, not from report files.
3. Identify the exact process and port serving the browser URL.
4. Verify the helper scripts use the same base URL as the browser target.
5. Reload the page in the browser and inspect DOM-visible errors.
6. Check console errors after navigation and after core interactions.
7. Hit page-critical API endpoints, not only `/api/status`.
8. Run the smoke suite against the exact target base URL.
9. If hardware/physical evidence is required, capture fresh evidence and verify acceptance metadata.
10. Write a corrected report that explicitly names the false-positive mechanism.

## Script design rule

Smoke and dry-run scripts should not hardcode the local test port unless the task explicitly fixes that port. Prefer:

- `APP_BASE_URL` / product-specific env var for the base URL.
- A safe default matching the documented dev server.
- Report output that includes the resolved base URL.

This prevents validating `localhost:8798` while the user asked about `localhost:8787`.

## Minimum readiness evidence

For local browser readiness:

- Server/process identity checked.
- Browser URL loaded from the intended base URL.
- Page-critical APIs return expected shapes.
- DOM reaches the expected ready state.
- Console has no unexpected errors.
- Smoke suite passes against the same base URL.
- Any physical-camera/hardware proof is fresh, accepted, and points to concrete artifacts.

## Reporting posture

If a prior report was wrong, say so directly. Do not soften it as “mostly ready.” Explain the exact mechanism that made the previous evidence invalid, then provide the corrected evidence.
