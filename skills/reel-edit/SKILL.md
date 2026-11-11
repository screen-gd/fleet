---
name: reel-edit
description: "Edit a WST class reel in DaVinci Resolve in Screen's house style: Hinglish stacked captions, Part title, top bar, Fusion explainer animations, SFX, music and voice cleanup. Run only when the user invokes reel-edit."
disable-model-invocation: true
triggers: [user]
---

# Reel edit

Turn a cut Hindi class clip on a Resolve timeline into a finished reel in Screen's house style. Inputs, all optional: the timeline name (default: the current one), the topic and part number for the intro title ("Rain Shadow Region in Brazil, Part 1"), and which steps to run (default: all). The look is in [references/style.md](references/style.md); read it before step 3. When writing Resolve code beyond the kit, or when a kit call fails, read [references/resolve-api.md](references/resolve-api.md).

Work in a run script under `C:/Users/Administrator/.t3/projects/video-editing/analysis/<reel-slug>/`, importing the kit:

```python
sys.path.insert(0, r'C:/Users/Administrator/Documents/Git/Fleet/skills/reel-edit/scripts')
from resolve_kit import Kit, stack_lines, transcribe, screen_music, KEYWORDS
import fusion_panel   # explainer panels
```

Scratch files (audio, stills, renders) go in the session scratchpad. Comps and other assets the timeline uses go in `assets/<reel-slug>/`.

## Ground rules

- **The timeline is Screen's.** Read it fresh before every step; Screen edits between passes and sometimes during a run. Their retimed captions, moved clips, zoom, disabled clips and grades are the source of truth. Build on them.
- Replace or delete only clips this skill placed. Disable Screen's clips instead of deleting them.
- Every insert goes through `Kit.target(track)`, so nothing ripples. Footage end frame and V1/A1 clip counts match before and after each step.
- Unattended runs (automations) take the defaults in the style reference, keep going past ambiguity, and record each judgement call for the report. Rendering a final deliverable, publishing, and committing stay out of scope unless asked.

## Steps

1. **Orient.** `Kit.connect(name)`, `kit.backup(folder, 'before-reel-edit')`, then list every track with names, item counts and enabled states. Note what Screen has already done (zoom, captions, grids, BGM, top bar). *Done when:* a DRT backup exists and the inventory says which steps are already covered.

2. **Words.** If Screen's captions exist, `kit.caption_texts(tracks)` is the script. Otherwise build the timeline audio (`kit.timeline_audio`), `transcribe` it, and write `(start, end, text)` captions in Hinglish, 1-6 words each, ending where the next begins. Mark keywords. *Done when:* every spoken stretch after the intro has a caption, nothing is in Devanagari, and unclear words are listed as guesses.

3. **Frame.** Match the series: V1 zoom and tilt, the 300 px top bar comp on its own track for the full length, and the lower darkening under the caption tracks. *Done when:* a still shows the bar, the punch-in and the darkened bottom.

4. **Intro title.** The Topic / in Place / Part N stack over the first spoken seconds, with the intro dim and a oneshot per line. *Done when:* the three lines read clearly in a still and end where the first caption starts.

5. **Captions.** Remove this skill's earlier caption lines, then `kit.place_stacked_captions(captions, keywords=..., low_from=<first panel frame>)`. *Done when:* stills of at least four blocks show lines inside 900 px, keywords colored with glow, and no block over a panel.

6. **Animations.** Find the explanation sections: stretches where the teacher walks through a process (a cycle, a cause and effect, a map location). For each, write a scene with `fusion_panel` (pills, numbered steps, arrows) keyed to caption start frames, insert a Fusion Composition with `place.comp(a, b, comp_file, name)`, and put the grid background under it. *Done when:* a still at every stage shows each new element, every label readable and uncovered, ending on the concept's name.

7. **Audio.** `kit.clean_voice()`, music via `screen_music` over the BGM folder then `kit.add_music(path)`, oneshots with `kit.oneshots(line_starts)`, then `kit.measure_mix(folder)`. Adjust the A1 clip volume and remeasure until the mix is in range. *Done when:* the mix measures -14 to -15 LUFS with true peak at or below -1 dBFS.

8. **Report.** `kit.save()`, then tell Screen what changed track by track, which clips of theirs were disabled, which caption words are guesses, which song was chosen and why, the measured loudness, the backup path, and that Resolve was left on the Edit page of this timeline.
