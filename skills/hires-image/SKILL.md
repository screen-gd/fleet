---
name: hires-image
description: "Make a highly detailed, print-resolution image (4000-8000 px: posters, maps, key art, large prints) that holds up at 100% zoom. Run only when the user invokes hires-image."
disable-model-invocation: true
triggers: [user]
---

# High-resolution image

Image models stop at about 1,250-1,550 px. A print needs 4,000-8,000 px of real detail, so the resolution has to come from somewhere else. Pick the route by the subject, build it small, get the user's eye on it, then render at full size.

Generation goes through [generate2dmedia](../generate2dmedia/SKILL.md)'s `route_media.py`: run its `forge_doctor.py` once and name the route in your reply. On Windows set `PYTHONUTF8=1`. Scripts here need Python with NumPy, Pillow and SciPy; `deliver.py` also needs ReportLab.

## Routes

| Subject | Route | Why |
|---|---|---|
| Structure: maps, plans, diagrams, posters, typography, charts, anything with labels or real geometry | **Drawn**: code renders it at full size from real data (matplotlib, Pillow, SVG). The model makes only textures (paper, grain, stains), blank and text-free. | Exact shapes and correctly spelled type at any size. A model's text and geometry fall apart in print. |
| Painting or photo: landscapes, scenes, illustration | **Tiled detail pass**: one master, then overlapping crops regenerated as faithful super-resolution and stitched (`scripts/tile_detail.py`). | Each tile gets the model's full detail budget; the master keeps the composition. |
| Either, when neither route fits | Plain Lanczos upscale plus fine grain | Last resort: soft at 100%. Say so. |

Read [references/drawn.md](references/drawn.md) for the drawn route and [references/tiled.md](references/tiled.md) for the tiled route.

## Steps

1. **Ground the style.** Gather the user's own source: their real screenshots, renders, logo, fonts and data, not old concept art. Sample the palette from it. Other people's work (another studio's games, films) is a mood board you study and describe in words; it is never a reference image for the model and never copied. *Done when:* a short style note lists palette hex values, type and look rules, each traced to a real file.

2. **Choose the route and the size.** Pick from the table. Work out pixels from the largest delivery: inches x 300 dpi (18 x 24 in is 5400 x 7200), and render the art itself at least that large where it appears. Tell the user the route, the call count and the spend before any batch. *Done when:* route, target pixels and call estimate are stated.

3. **Draft small, show it.** Build the whole image at 2,000-2,400 px (one master generation, or the drawn render at low `--px`) and show it to the user before spending further calls. A style miss caught here costs one image, not twenty. *Done when:* the user has seen the draft, or the draft clearly matches the style note when they asked you to proceed alone.

4. **Render full size.** Run the route at the target size. Free large arrays as soon as they are used (`del`, float32): 6,000 px RGB in float64 is 860 MB. *Done when:* the full-size file exists at the target pixels.

5. **Inspect at 100%.** Crop every region of the full-size image (a 3 x 3 grid of crops at native pixels) and look at each one. Fix overlapping or clipped text, seams, drift, smears, floating or mis-placed elements, wrong colours. Re-render rather than paint over. *Done when:* every crop has been viewed and nothing is left to fix.

6. **Deliver.** Lay out each format as its own sheet (a portrait print, a 4:5 social sheet, a 16:9 banner: re-composed, never squeezed), then `python scripts/deliver.py --out-dir <dir> --print <sheet> --inches 18x24 [--social <sheet>] [--banner <sheet>]`. It writes PNGs with their dpi and a lossless PDF at the exact page size (Pillow's own PDF is lossy JPEG), and checks each file. Keep layers (base, print, annotations) as separate PNGs beside the final. *Done when:* `deliver.py` prints `ok` for every file and the user has the folder.

## Report

Name the route and model, the number of generations and spend, the final pixel sizes, and anything soft or unverified.
