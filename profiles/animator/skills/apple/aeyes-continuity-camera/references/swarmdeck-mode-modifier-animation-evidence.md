# SwarmDeck mode/modifier animation evidence notes

Use this when validating APC mini mk2 / SwarmDeck animation work that adds a new animation vocabulary rather than only tweaking one visual effect.

## Durable lesson

For controller modes and modifier buttons, evidence should prove both the **catalog semantics** and the **physical LED motion**. Do not stop at a pretty contact sheet. The future agent needs to know which state the controller is supposed to be in when a mode button is tapped, pressed, or held.

## Recommended implementation shape

1. Add or update the animation catalog first.
   - Each mode-enter animation should have stable identity metadata for the relevant physical mode buttons, for example `modeIdentity.modehButton` and `modeIdentity.modevButton`.
   - Encode interaction semantics explicitly, e.g. `tap`, `press`, `hold`, and later `hold+press`/chord use. This prevents the animation layer from becoming only visual decoration.
   - Modifier-hold animations should be first-class catalog entries, not ad-hoc CLI shortcuts. Example names used in the SwarmDeck pass:
     - `animation.modifier.hold.modeh_9`
     - `animation.modifier.hold.modev_9`

2. Add a validator expectation before calling the pass complete.
   - Verify every configured mode has a mode-enter animation.
   - Verify every mode entry carries mode button identity and tap/press/hold semantics.
   - Verify modifier-hold entries exist for the relevant physical buttons.
   - Verify the CLI/wrapper and Swift animation script expose the same vocabulary.

3. Implement the hardware command path.
   - Keep command names human-readable and composable, e.g. `animation modifier hold modeh 9` and `animation modifier hold modev 9`.
   - The animation should visibly distinguish horizontal vs vertical modifiers. In the accepted pass, `modeh-9` used a horizontal guide/lens and `modev-9` used a vertical guide/lens.

4. Capture strict physical evidence.
   - Use `scripts/aeyes_video_motion_keyframes.py --evidence-mode strict` for acceptance-grade evidence.
   - Save the output under a named runtime directory, one subdirectory per animation command.
   - Treat evidence as accepted only when `manifest.json`/`motion-video-packet.json` says `accepted: true` and the selected-frame count clears the minimum.
   - Review the contact sheet for meaningful spatial distinction, not just non-empty LEDs.

5. Document the result.
   - Record commands, catalog names, semantics, validation output, and evidence paths in the project animation document.
   - Be explicit about boundaries: animation language/catalog support is not the same as live MIDI tap-vs-press-vs-hold event binding. If the input event layer is not wired yet, say so.

## Reporting pattern

A useful final report includes:

```text
Changed files:
- configs/swarmdeck-animations.config.json
- scripts/validate_swarmdeck_animations.py
- swarm-deck/controllers/apc-mini-mk2/scripts/<animation-script>.swift
- animation/<project-doc>.md

New commands:
- animation modifier hold modeh 9
- animation modifier hold modev 9

Physical evidence:
- runtime/<run>/modeh-9/manifest.json accepted=true selected_count=<n>
- runtime/<run>/modev-9/manifest.json accepted=true selected_count=<n>

Verification:
- python3 scripts/validate_swarmdeck_animations.py
- npm run check

Boundary:
- catalog/animation semantics implemented
- live MIDI hold/chord event binding still separate unless explicitly wired
```

## Pitfalls

- Do not accept a missing catalog entry just because the Swift command can display something. Future systems consume the catalog.
- Do not claim tap/press/hold behavior is live unless the MIDI event layer was actually changed and exercised.
- Do not treat `selected_count: 0` or a contact sheet of blurred/blank frames as evidence; rerun strict mode, adjust crop/timing, or slow the animation.
- Do not collapse horizontal and vertical modifier visuals into the same look. The user asked to know the state by the mode button being held; directionality matters.
