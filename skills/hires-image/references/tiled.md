# Tiled detail pass

A generated master (about 1,250 px) is cut into overlapping crops. Each crop, enlarged, is regenerated as a faithful super-resolution of itself, then the tiles are stitched back. Tested on Codex image_gen: a detail tile came back with zero measured drift.

## Sizes

With an `n x n` grid, crop window `w` (master px) and model output `o`, the stitched width is `master * o / w`. Overlap about 30%. For a 1,254 px master and 1,254 px output:

| Grid | Window | Stitched | Calls |
|---|---|---|---|
| 4 x 4 | 400 | ~3,900 px | 16 + feature tiles |
| 5 x 5 | 327 | ~4,800 px | 25 + feature tiles |

**Feature tiles**: add one window centred on each important object (building, face, logo) that a grid seam would cut. They are laid on top of the grid inside a feathered square.

## Commands

```bash
python scripts/tile_detail.py cut --master master.png --grid 4 --window 400 --feature name=x,y --out tiles
# write tiles/prompt.txt (below), then for each tiles/<name>/:
python <generate2dmedia>/scripts/route_media.py image --prompt-file tiles/prompt.txt --reference tiles/<name>/crop.png --size 1254x1254 --out-dir tiles/<name>/gen
python scripts/tile_detail.py check --tiles tiles          # drift per tile; retake any it flags
python scripts/tile_detail.py stitch --tiles tiles --out stitched.png
```

`cut` writes `tiles/tiles.json`. Run one tile and `check` it before the batch. The batch can run two at a time; the Codex CLI handles that.

## Tile prompt

```text
Square image, exactly the same size and framing as Reference 1.
Reference 1 is an enlarged, soft crop of [what the image is]. Repaint it as a sharp, high-resolution
detail pass of the SAME picture: a faithful super-resolution, not a new image.
- Keep every element at exactly the same position, size, shape, orientation and colour. Do not add,
  remove, move, rotate or re-style anything. Do not crop or zoom.
- Only add the fine detail a 3x sharper photograph would show: [subject-specific detail list].
- Same style, palette and light direction.
No text, no labels, no border, no vignette, no added blur or depth of field.
```

## How stitch keeps it seamless

- **Tone pinning**: each tile's low frequencies (Gaussian sigma 10 px) are replaced by the enlarged crop's, so every tile carries the master's exact tone and only adds detail. This also fixes tiles that came back brighter.
- **Cross-fade**: cosine ramps (300 px) over the overlaps, none at the image border.
- **Feature tiles** last, solid over the middle 70% and fading out at their edge.

`check` reports each tile's mean difference from its crop and its phase-correlation shift. A shift above 2 px or a difference far above the others means the model re-imagined the crop: retake it.
