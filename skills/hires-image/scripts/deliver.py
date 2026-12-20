"""Writes print and screen deliverables from finished sheets and checks each file.

    python deliver.py --out-dir out [--print poster.png --inches 18x24] [--social social.png] [--banner banner.png]

--print: the sheet must already be inches x 300 px (18x24 -> 5400 x 7200). Writes print.png with 300 dpi and
print.pdf: lossless (Flate) at the exact page size via ReportLab. Pillow's own PDF writer stores JPEG.
--social: a 4:5 sheet of at least 2160 x 2700. Writes social_1080x1350.png and social_2160x2700.png.
--banner: a 16:9 sheet of at least 1920 x 1080. Writes banner_1920x1080.png.
Each file is reopened and checked (size, dpi, PDF page box and filter); prints "ok <file>" or exits 1.
"""
import argparse, re, sys
from pathlib import Path
from PIL import Image

Image.MAX_IMAGE_PIXELS = None


def fail(msg):
    print("error:", msg); sys.exit(1)


def fit(im, w, h):
    if abs(im.width / im.height - w / h) > 0.002:
        fail(f"{im.width}x{im.height} is not {w}:{h}; lay the sheet out at that ratio first")
    if im.width < w:
        fail(f"{im.width}x{im.height} is smaller than {w}x{h}; render it larger, do not upscale")
    return im if im.size == (w, h) else im.resize((w, h), Image.LANCZOS)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--out-dir", required=True)
    p.add_argument("--print", dest="print_"); p.add_argument("--inches", default="18x24")
    p.add_argument("--social"); p.add_argument("--banner")
    a = p.parse_args()
    out = Path(a.out_dir); out.mkdir(parents=True, exist_ok=True)
    if not (a.print_ or a.social or a.banner):
        fail("give --print, --social or --banner")

    if a.print_:
        wi, hi = (float(v) for v in a.inches.split("x"))
        W, H = round(wi * 300), round(hi * 300)
        im = Image.open(a.print_).convert("RGB")
        if im.size != (W, H):
            fail(f"print sheet is {im.width}x{im.height}, needs exactly {W}x{H} ({a.inches} in at 300 dpi)")
        png = out / "print.png"; im.save(png, dpi=(300, 300))
        from reportlab.pdfgen import canvas
        pdf = out / "print.pdf"
        c = canvas.Canvas(str(pdf), pagesize=(wi * 72, hi * 72))
        c.drawImage(str(png), 0, 0, width=wi * 72, height=hi * 72); c.showPage(); c.save()
        chk = Image.open(png)
        if chk.size != (W, H) or round(chk.info.get("dpi", (0, 0))[0]) != 300: fail(f"{png} size or dpi wrong")
        data = pdf.read_bytes()
        box = re.search(rb"/MediaBox \[\s*0 0 ([\d.]+) ([\d.]+)\s*\]", data)
        if not box or abs(float(box.group(1)) - wi * 72) > 0.5 or abs(float(box.group(2)) - hi * 72) > 0.5: fail(f"{pdf} page size wrong")
        if b"/DCTDecode" in data or b"/FlateDecode" not in data: fail(f"{pdf} is not lossless")
        print("ok", png); print("ok", pdf, f"({a.inches} in, Flate)")

    if a.social:
        im = Image.open(a.social).convert("RGB")
        for w, h in ((1080, 1350), (2160, 2700)):
            f = out / f"social_{w}x{h}.png"; fit(im, w, h).save(f)
            if Image.open(f).size != (w, h): fail(f"{f} size wrong")
            print("ok", f)

    if a.banner:
        f = out / "banner_1920x1080.png"; fit(Image.open(a.banner).convert("RGB"), 1920, 1080).save(f)
        if Image.open(f).size != (1920, 1080): fail(f"{f} size wrong")
        print("ok", f)


if __name__ == "__main__":
    main()
