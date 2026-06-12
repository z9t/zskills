# VDMX APC template references on macOS

Use this when VDMX has known-good APC/APC Mini templates that can inform a MIDI controller mapping or LED-feedback protocol.

## Verified local locations from Max's Mac

VDMX app:

```text
/Applications/VDMX6 Plus.app
bundle id: com.vidvox.VDMX6
```

VDMX support root:

```text
/Users/max/Library/Application Support/VDMX
```

Relevant APC templates:

```text
/Users/max/Library/Application Support/VDMX/VDMX6 templates/APC Mini Basic
/Users/max/Library/Application Support/VDMX/VDMX6 templates/APC Mini Quad
/Users/max/Library/Application Support/VDMX/VDMX6 templates/APC20 Example
```

## Safe handling

Do not edit VDMX's originals. Copy them into the project as vendor references, then inspect copies.

Example project copy shape used in swarm-deck:

```text
controllers/vendor/vdmx-templates/APC Mini Basic.vdmx-template
controllers/vendor/vdmx-templates/APC Mini Quad.vdmx-template
controllers/vendor/vdmx-templates/APC20 Example.vdmx-template
controllers/vendor/vdmx-templates/vdmx-template-copy-manifest-YYYYMMDD.json
```

Record source path, copy path, size, mtime, and sha256 in the manifest.

## What they contain

The templates are XML/plist-style text but include large encoded object graphs. Treat them as useful reference material rather than a clean mapping table unless you deliberately decode the nested archives.

Useful strings observed:

```text
APC Buttons/SOLO
APC Buttons/REC ARM
APC MINI-APC MINI
/MIDI/ch.
playPauseButton
Step Sequencer 1/Track 1
```

For original APC MINI mappings, decode plist/object keys around:

```text
pluginSnapData
layerSnapData
stateSender
dataSender
staticVel
clipState
src
echNm2
/MIDI/ch. 1/note
/MIDI/ch. 1/ctrl
```

## Workflow guidance

VDMX templates are strong evidence for historical/default APC mappings, especially when they already drive LEDs correctly. However, if the user has the hardware connected and is ready to press controls, direct CoreMIDI capture is usually faster for exact current-device mapping.

Preferred order:

```text
1. Locate/copy VDMX templates as evidence.
2. Use them to avoid obviously wrong protocol assumptions.
3. Run direct MIDI capture for the connected controller.
4. Run a bounded LED probe while the user watches.
5. Only decode VDMX object graphs deeply if direct capture/LED probes leave gaps.
```

This avoids long template spelunking when button/fader capture would answer the question in seconds.
