#!/usr/bin/env python3
"""Turn the white-background JPEG logo into transparent PNGs.

The source is a JPEG, so edges are not clean: JPEG ringing leaves light-grey
pixels a few units next to the artwork. A plain "white -> transparent" fill
(or a luminance ramp) leaves a visible light fringe on dark backgrounds.

Method (proper de-matting):
  1. Pixels far enough from white (dist >= CORE) are the solid artwork.
  2. For every other pixel, find the colour of the nearest solid pixel.
  3. Solve  P = a*C + (1-a)*255  for alpha, using that solid colour C.
  4. Paint the pixel with C, so no white ever survives into the edge.

Resizing is done premultiplied, otherwise LANCZOS bleeds transparent pixels
into the edges and you get dark halos instead.

Usage: python3 tools/make-logo.py <input.jpg> [output-dir]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

NOISE = 8      # dist-from-white considered pure background (JPEG noise)
CORE = 150     # dist-from-white considered solid artwork
PAD = 0.03     # padding around the trimmed logo, fraction of longest side


def rgba_from_white_bg(rgb):
    img = rgb.astype(np.float32)
    dist = 255.0 - img.min(axis=2)                 # 0 at white, 255 at black
    core = dist >= CORE
    if not core.any():
        raise SystemExit("no solid artwork found - check CORE threshold")

    # nearest solid pixel for every pixel in the image
    _, (iy, ix) = ndimage.distance_transform_edt(~core, return_indices=True)
    cfg = img[iy, ix]                               # solid colour to inherit

    # P = a*C + (1-a)*255  ->  a = (255-P)/(255-C), take the strongest channel
    denom = np.maximum(255.0 - cfg, 1.0)
    alpha = np.clip(((255.0 - img) / denom).max(axis=2), 0.0, 1.0)
    alpha[dist <= NOISE] = 0.0
    alpha[core] = 1.0
    alpha[alpha < 0.03] = 0.0

    # edge pixels take the solid colour they inherit -> zero white fringe
    colour = np.where(core[..., None], img, cfg)

    out = np.empty(img.shape[:2] + (4,), dtype=np.uint8)
    out[..., :3] = np.clip(np.rint(colour), 0, 255).astype(np.uint8)
    out[..., 3] = np.clip(np.rint(alpha * 255.0), 0, 255).astype(np.uint8)
    return out


def trim(rgba, pad=PAD):
    a = rgba[..., 3]
    ys, xs = np.where(a > 16)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    crop = rgba[y0:y1, x0:x1]
    p = round(max(crop.shape[:2]) * pad)
    out = np.zeros((crop.shape[0] + 2 * p, crop.shape[1] + 2 * p, 4), dtype=np.uint8)
    out[p:-p, p:-p] = crop
    return Image.fromarray(out, "RGBA")


def resize(im, width):
    """Premultiplied resize so transparent pixels don't darken the edges."""
    h = round(im.height * width / im.width)
    return im.convert("RGBa").resize((width, h), Image.LANCZOS).convert("RGBA")


def split_lockup(im):
    """Split the stacked lockup into mark (top block) and text (bottom block)."""
    a = np.array(im.getchannel("A"))
    rows = (a > 16).any(axis=1)
    gaps, y = [], 0
    while y < len(rows):
        if not rows[y]:
            start = y
            while y < len(rows) and not rows[y]:
                y += 1
            if y < len(rows) and start > 0:
                gaps.append((start, y))
        else:
            y += 1
    if not gaps:
        return im, None
    start, end = max(gaps, key=lambda g: g[1] - g[0])
    return (
        trim(np.array(im.crop((0, 0, im.width, start)))),
        trim(np.array(im.crop((0, end, im.width, im.height)))),
    )


def mono(im, colour=(255, 255, 255)):
    """Single-colour version for dark backgrounds (keeps the alpha shape)."""
    arr = np.array(im).copy()
    arr[..., 0], arr[..., 1], arr[..., 2] = colour
    return Image.fromarray(arr, "RGBA")


def main(src, outdir="assets/img/logo"):
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)

    rgb = np.array(Image.open(src).convert("RGB"))
    master = trim(rgba_from_white_bg(rgb))
    master.save(out / "logo-master.png", optimize=True)
    print("master", master.size)

    for w in (600, 300, 200):
        if w <= master.width:
            resize(master, w).save(out / f"logo-lockup-{w}.png", optimize=True)
    mono(master).save(out / "logo-lockup-light-mono.png", optimize=True)

    mark, _ = split_lockup(master)
    mark.save(out / "logo-mark-master.png", optimize=True)
    print("mark", mark.size)
    for w in (256, 128, 64):
        if w <= mark.width:
            resize(mark, w).save(out / f"logo-mark-{w}.png", optimize=True)
    mono(mark).save(out / "logo-mark-light-mono.png", optimize=True)

    # square favicons, mark centred at ~84% so it has breathing room
    for s in (32, 48, 180):
        inner = round(s * 0.84)
        icon = resize(mark, inner) if inner < mark.width else mark
        sq = Image.new("RGBA", (s, s), (255, 255, 255, 255) if s == 180 else (0, 0, 0, 0))
        sq.alpha_composite(icon, ((s - icon.width) // 2, (s - icon.height) // 2))
        sq.save(out / f"favicon-{s}.png", optimize=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "assets/img/logo")
