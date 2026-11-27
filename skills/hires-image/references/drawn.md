# Drawn route

Code draws the image at full size; the model supplies only textures. This made the Nightmare Saga print poster: a 6,000 px folded paper map drawn from the game's level data.

## Build it in layers

Render each layer as its own PNG, then composite. Layers stay editable and become deliverables.

| Layer | What | How |
|---|---|---|
| Base texture | paper, canvas, concrete, film | one model generation, prompted blank: "no text, no letters, no lines, no objects, fills the frame edge to edge". Resize to full size with Lanczos, then add grain at full resolution so it does not look upscaled. |
| Print | the drawn content: shapes, fills, lines, type | matplotlib (`Agg`, `figsize = px / 300`, `dpi = 300`) or Pillow, on **white**. |
| Marks | handwriting, stamps, annotations | Pillow on an RGBA layer, drawn at 2x and downsampled. |

## Drawing at any size

- Work in real units (metres, data values), never pixels. One function maps units to pixels, so `--px 2400` drafts and `--px 6000` finals come from the same code.
- Scale every line width and font size by `S = px / 6000` (or your base size). A draft and a final then look identical, only sharper.
- Take geometry from data: survey coordinates, paths, real sizes. Inventing positions is what makes a map or diagram look fake.
- Text: real fonts, real words. Halo labels in the background colour (`patheffects.withStroke`) so they stay readable over lines. Rotate labels to the feature they name.

## Making print feel physical

- **Multiply** the print layer onto the base: `out = base * print / 255`. White disappears, ink takes the paper's folds and stains.
- **Ink soak**: blur the print layer about 0.45 px x S and lighten its ink to 93% before multiplying. Pure digital edges read as fake.
- **Marker or pen**: a stroke is a dense polyline with smoothed random tremor (Gaussian-filtered noise, a few px), width swelling through the stroke, round joints. Multiply it on in a dark ink colour at ~92%. Handwriting fonts: Caveat Bold reads as felt-tip.
- Cool or warm the texture toward the subject's palette (blend toward its luminance); a stock yellow paper drags the whole image off-palette.

## Checks specific to this route

- Overlaps: labels on lines, notes on labels, furniture (scale bar, legend) on content. Move them in data, re-render.
- A thin colour can be mistaken for annotation ink (red-brown contours next to red pen): keep the annotation colour unique.
- Annotations are content. Ask what they reveal (story spoilers, private details) before shipping.
