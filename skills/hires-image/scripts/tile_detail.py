"""Tiled detail pass: cut a master into overlapping crops, check regenerated tiles, stitch them.

    python tile_detail.py cut --master M.png --grid 4 --window 400 [--feature name=x,y ...] [--out tiles]
    python tile_detail.py check --tiles tiles
    python tile_detail.py stitch --tiles tiles --out stitched.png [--sigma 10] [--feather 300]

cut writes tiles/<name>/crop.png (the window enlarged to --size) and tiles/tiles.json. Each tile's
generation goes in tiles/<name>/gen/generated.png (route_media.py --out-dir tiles/<name>/gen).
check prints each tile's mean difference from its crop and its phase-correlation shift.
stitch pins each tile's tone to its crop, cross-fades grid tiles and lays feature tiles on top.
"""
import argparse, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter


def grid_positions(size, window, n):
    """n window origins from 0 to size - window, evenly spaced."""
    if n == 1:
        return [0]
    return [round(i * (size - window) / (n - 1)) for i in range(n)]


def cut(a):
    m = Image.open(a.master).convert("RGB")
    W, H = m.size
    out = Path(a.out)
    tiles = {}
    for j, y in enumerate(grid_positions(H, a.window, a.grid)):
        for i, x in enumerate(grid_positions(W, a.window, a.grid)):
            tiles[f"t{j}{i}"] = [x, y]
    for f in a.feature or []:
        name, xy = f.split("=")
        cx, cy = (int(v) for v in xy.split(","))
        x = min(max(cx - a.window // 2, 0), W - a.window)
        y = min(max(cy - a.window // 2, 0), H - a.window)
        tiles[f"f_{name}"] = [x, y]
    for name, (x, y) in tiles.items():
        d = out / name
        d.mkdir(parents=True, exist_ok=True)
        m.crop((x, y, x + a.window, y + a.window)).resize((a.size, a.size), Image.LANCZOS).save(d / "crop.png")
    json.dump({"master": str(Path(a.master).resolve()), "master_size": [W, H], "window": a.window, "out": a.size,
               "tiles": tiles}, open(out / "tiles.json", "w"), indent=1)
    print(f"ok {len(tiles)} tiles -> {out}; stitched size about {round(W * a.size / a.window)} x {round(H * a.size / a.window)}")


def gen_path(tdir, name):
    return Path(tdir) / name / "gen" / "generated.png"


def check(a):
    cfg = json.load(open(Path(a.tiles) / "tiles.json"))
    bad = 0
    for name in cfg["tiles"]:
        g = gen_path(a.tiles, name)
        if not g.exists():
            print(f"{name}: missing {g}"); bad += 1; continue
        A = np.asarray(Image.open(Path(a.tiles) / name / "crop.png").convert("L").resize((300, 300)), float)
        B = np.asarray(Image.open(g).convert("L").resize((300, 300)), float)
        diff = np.abs(A - B).mean()
        F = np.fft.fft2(A - A.mean()) * np.conj(np.fft.fft2(B - B.mean()))
        r = np.abs(np.fft.ifft2(F / (np.abs(F) + 1e-9)))
        dy, dx = np.unravel_index(r.argmax(), r.shape)
        dy = dy if dy < 150 else dy - 300; dx = dx if dx < 150 else dx - 300
        shift = max(abs(dx), abs(dy)) * cfg["out"] / 300
        flag = "RETAKE" if shift > 2 or diff > 25 else "ok"
        bad += flag != "ok"
        print(f"{name}: diff {diff:.1f}  shift {shift:.1f} px  {flag}")
    print("ok" if not bad else f"{bad} tile(s) to retake or generate")
    sys.exit(1 if bad else 0)


def stitch(a):
    cfg = json.load(open(Path(a.tiles) / "tiles.json"))
    W, H = cfg["master_size"]; win, OUT = cfg["window"], cfg["out"]
    k = OUT / win
    SW, SH = round(W * k), round(H * k)
    lo = lambda im: np.stack([gaussian_filter(im[..., c], a.sigma) for c in range(3)], -1)

    def load(name):
        t = np.asarray(Image.open(gen_path(a.tiles, name)).convert("RGB").resize((OUT, OUT), Image.LANCZOS), np.float32)
        c = np.asarray(Image.open(Path(a.tiles) / name / "crop.png").convert("RGB"), np.float32)
        return t - lo(t) + lo(c)

    def ramp(n, lo_edge, hi_edge):
        r = np.ones(n, np.float32); f = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, a.feather, dtype=np.float32))
        if lo_edge: r[:a.feather] = f
        if hi_edge: r[-a.feather:] = f[::-1]
        return r

    acc = np.zeros((SH, SW, 3), np.float32); wsum = np.zeros((SH, SW, 1), np.float32)
    for name, (x, y) in cfg["tiles"].items():
        if not name.startswith("t"): continue
        X, Y = round(x * k), round(y * k); h, w = min(OUT, SH - Y), min(OUT, SW - X)
        wt = np.outer(ramp(OUT, Y > 0, Y + OUT < SH), ramp(OUT, X > 0, X + OUT < SW))[..., None]
        acc[Y:Y + h, X:X + w] += load(name)[:h, :w] * wt[:h, :w]; wsum[Y:Y + h, X:X + w] += wt[:h, :w]
    img = acc / np.maximum(wsum, 1e-6); del acc, wsum
    yy, xx = np.mgrid[0:OUT, 0:OUT].astype(np.float32) / (OUT - 1) * 2 - 1
    d = np.maximum(np.abs(xx), np.abs(yy))
    m = np.clip((0.97 - d) / (0.97 - 0.70), 0, 1); m = (0.5 - 0.5 * np.cos(m * np.pi))[..., None]
    for name, (x, y) in cfg["tiles"].items():
        if not name.startswith("f_"): continue
        X, Y = round(x * k), round(y * k); h, w = min(OUT, SH - Y), min(OUT, SW - X)
        img[Y:Y + h, X:X + w] = img[Y:Y + h, X:X + w] * (1 - m[:h, :w]) + load(name)[:h, :w] * m[:h, :w]
    Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(a.out)
    print(f"ok {SW} x {SH} -> {a.out}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    c = s.add_parser("cut"); c.add_argument("--master", required=True); c.add_argument("--grid", type=int, default=4)
    c.add_argument("--window", type=int, default=400); c.add_argument("--size", type=int, default=1254)
    c.add_argument("--feature", action="append", help="name=x,y in master px, a window centred there")
    c.add_argument("--out", default="tiles")
    k = s.add_parser("check"); k.add_argument("--tiles", default="tiles")
    t = s.add_parser("stitch"); t.add_argument("--tiles", default="tiles"); t.add_argument("--out", required=True)
    t.add_argument("--sigma", type=float, default=10.0); t.add_argument("--feather", type=int, default=300)
    a = p.parse_args()
    {"cut": cut, "check": check, "stitch": stitch}[a.cmd](a)


if __name__ == "__main__":
    main()
