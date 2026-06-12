# Virtual hardware surfaces in existing repos

Use this reference when a design task asks for a browser-based simulator or hardware-free visualization of a physical controller/device.

## Durable pattern

1. Treat the supplied physical artifact as source context, not decoration.
   - Read SVGs directly when possible for proportions/viewBox/shape counts.
   - Extract protocol PDFs with `pdftotext` or equivalent and quote only the durable facts needed by the UI.

2. Build inside the existing product surface when the user asks for a new page/tab.
   - Do not make a detached one-off HTML artifact if there is already a repo page such as `deck-bench/index.html`.
   - Add a clear navigation entry from the existing page to the new simulator page.
   - Keep paths consistent with the repo server's static routing.

3. Represent protocol palettes as CSS tokens.
   - For fixed hardware palettes, generate explicit variables/classes so future UI can refer to protocol values by velocity/index.
   - Example shape:
     - `--apc-rgb-000` through `--apc-rgb-127`
     - `.apc-color-0` through `.apc-color-127`
   - Include all possible hardware colours, not just currently used app colours.

4. Separate physical semantics from visual preview.
   - Label which controls are matrix RGB pads, single-color LEDs, faders, mode buttons, etc.
   - Show protocol bytes or note ranges near the visualizer so the simulator remains useful for implementation/debugging.
   - Be explicit if the page is a visual simulator rather than a full MIDI event emulator.

5. Connect to real app data where possible.
   - Load existing config/runtime JSON rather than duplicating mode/state lists.
   - For animation previews, derive cue buttons from the animation catalog/config.
   - Include a runtime mirror mode so the virtual surface can show the same state as the physical deck.

6. Verification checklist.
   - `node --check` every new/changed JS file.
   - If a repo has a broader check script, update it to include the new JS file and run it.
   - Verify generated token coverage (for example, 128/128 palette variables/classes).
   - Open the page through the app server, click at least one simulator cue, and check browser console errors.

## Pitfalls

- Do not stop at a static mockup when the user asked to visualize changes from app config; wire the page to the same JSON/catalogs.
- Do not hand-copy large protocol tables into prose only; encode them as reusable tokens/classes.
- Do not claim physical equivalence: a browser simulator can preview state language, but a shared frame renderer or MIDI emulator is a separate next step.
- Do not ignore supplied SVG/PDF assets. Even when the final surface is CSS/HTML, use them to ground geometry, note ranges, and palette values.
