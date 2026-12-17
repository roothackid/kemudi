#!/usr/bin/env python3
"""Draw the PLACEHOLDER Kemudi launcher icons, splash logo and store icon. Standard library only.

    python3 -I tools/branding/make_placeholder_icons.py

This is a stand-in made from three simple shapes (a screen outline, a hub dot, a base line), written
from scratch for this project. It is not a final logo. Replace the output with the real logo from the
logo brief (replica/brand.md) and delete this script, or keep it as a fallback.

Writes into app/src/main/res and app/src/main:
    mipmap-*/ic_launcher.png, ic_launcher_round.png     (used below Android 8)
    drawable-*/splash_logo.png                           (transparent, shown on the splash screen)
    drawable-*/ic_stat_aa.png                            (white status bar glyph, below Android 7)
    mipmap-xxxhdpi/ic_launcher_playstore.png, ../ic_launcher-playstore.png   (512 px store icon)
The adaptive icon (Android 8 and newer) is the vector drawable/ic_launcher_foreground.xml and the Android 7+
status glyph is drawable-anydpi-v24/ic_stat_aa.xml. Both are written by hand with the same geometry (see
GEOMETRY below, in a 108 unit canvas), so change all three together.
"""
import math
import pathlib
import struct
import sys
import zlib

BG = (0x20, 0x28, 0x35)      # tokens: surface-raised, night
FG = (0xB7, 0xA6, 0xFF)      # tokens: accent, night

# GEOMETRY, 108 unit adaptive-icon canvas. Everything sits inside the 66 unit safe zone (21..87).
SCREEN = dict(cx=54.0, cy=50.0, hx=22.0, hy=15.0, r=5.0, w=5.0)
HUB = dict(cx=54.0, cy=50.0, r=4.0)
BASE = dict(x0=44.0, x1=64.0, y=76.0, w=5.0)
MARK_BOX = (29.5, 32.5, 78.5, 78.5)  # x0, y0, x1, y1 of everything above, with the stroke

SS = 3  # samples per pixel side


def sd_round_rect(px, py, cx, cy, hx, hy, r):
    qx = abs(px - cx) - hx + r
    qy = abs(py - cy) - hy + r
    return math.hypot(max(qx, 0.0), max(qy, 0.0)) + min(max(qx, qy), 0.0) - r


def mark_hit(x, y):
    """True when canvas point (x, y), in 108 unit space, is inside the mark."""
    if abs(sd_round_rect(x, y, SCREEN["cx"], SCREEN["cy"], SCREEN["hx"], SCREEN["hy"], SCREEN["r"])) <= SCREEN["w"] / 2:
        return True
    if math.hypot(x - HUB["cx"], y - HUB["cy"]) <= HUB["r"]:
        return True
    # base: a segment with round caps
    t = min(max(x, BASE["x0"]), BASE["x1"])
    if math.hypot(x - t, y - BASE["y"]) <= BASE["w"] / 2:
        return True
    return False


def bg_hit(x, y, size, shape):
    """Coverage test for the background shape in pixel space."""
    if shape == "full":
        return True
    if shape == "circle":
        c = size / 2.0
        return math.hypot(x - c, y - c) <= c
    # rounded square
    c = size / 2.0
    r = 0.22 * size
    return sd_round_rect(x, y, c, c, c, c, r) <= 0


def render(size, shape, zoom, fit=None, fg=FG):
    """Return RGBA bytes. shape: 'full', 'circle', 'square' or 'none'.

    zoom scales the 108 unit canvas up (legacy icons show a bigger mark than adaptive ones).
    fit: when set (0..1), instead scale and centre the mark so its box fills that share of the image.
    """
    if fit is not None:
        bw = MARK_BOX[2] - MARK_BOX[0]
        bh = MARK_BOX[3] - MARK_BOX[1]
        scale = fit * size / max(bw, bh)
        mcx = (MARK_BOX[0] + MARK_BOX[2]) / 2.0
        mcy = (MARK_BOX[1] + MARK_BOX[3]) / 2.0
        ox = size / 2.0 - mcx * scale
        oy = size / 2.0 - mcy * scale
    else:
        scale = size / 108.0 * zoom
        ox = size / 2.0 - 54.0 * scale
        oy = size / 2.0 - 54.0 * scale
    # pixel-space bounding box of the mark, so far-away pixels skip the shape tests
    bx0 = MARK_BOX[0] * scale + ox - 1
    by0 = MARK_BOX[1] * scale + oy - 1
    bx1 = MARK_BOX[2] * scale + ox + 1
    by1 = MARK_BOX[3] * scale + oy + 1
    out = bytearray()
    n = SS * SS
    for py in range(size):
        for px in range(size):
            inside_box = bx0 <= px + 1 and px <= bx1 and by0 <= py + 1 and py <= by1
            fg_n = bg_n = 0
            for sy in range(SS):
                y = py + (sy + 0.5) / SS
                for sx in range(SS):
                    x = px + (sx + 0.5) / SS
                    if shape != "none" and bg_hit(x, y, size, shape):
                        bg_n += 1
                    if inside_box and mark_hit((x - ox) / scale, (y - oy) / scale):
                        fg_n += 1
            if shape == "none":
                a = fg_n / n
                out += bytes((fg[0], fg[1], fg[2], int(round(255 * a))))
                continue
            a_bg = bg_n / n
            f = (fg_n / n)
            # the mark only ever sits on top of the background
            f = min(f, 1.0)
            r = BG[0] * (1 - f) + fg[0] * f
            g = BG[1] * (1 - f) + fg[1] * f
            b = BG[2] * (1 - f) + fg[2] * f
            out += bytes((int(round(r)), int(round(g)), int(round(b)), int(round(255 * a_bg))))
    return bytes(out)


def write_png(path, size, rgba):
    raw = bytearray()
    stride = size * 4
    for y in range(size):
        raw.append(0)
        raw += rgba[y * stride:(y + 1) * stride]

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    pathlib.Path(path).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(path).write_bytes(png)
    print("wrote", path, "%dx%d" % (size, size))


def main():
    root = pathlib.Path(__file__).resolve().parents[2]
    res = root / "app" / "src" / "main" / "res"
    main_dir = root / "app" / "src" / "main"
    legacy = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
    splash = {"mdpi": 160, "hdpi": 240, "xhdpi": 320, "xxhdpi": 480, "xxxhdpi": 640}
    for d, s in legacy.items():
        write_png(res / ("mipmap-" + d) / "ic_launcher.png", s, render(s, "square", 1.3))
        write_png(res / ("mipmap-" + d) / "ic_launcher_round.png", s, render(s, "circle", 1.3))
    for d, s in splash.items():
        write_png(res / ("drawable-" + d) / "splash_logo.png", s, render(s, "none", 1.0, fit=0.8))
    # status bar and shortcut glyph: white on transparent, the system tints it
    stat = {"mdpi": 24, "hdpi": 36, "xhdpi": 48, "xxhdpi": 72}
    for d, sz in stat.items():
        write_png(res / ("drawable-" + d) / "ic_stat_aa.png", sz, render(sz, "none", 1.0, fit=0.86, fg=(255, 255, 255)))
    store = render(512, "full", 1.25)
    write_png(res / "mipmap-xxxhdpi" / "ic_launcher_playstore.png", 512, store)
    write_png(main_dir / "ic_launcher-playstore.png", 512, store)


if __name__ == "__main__":
    sys.exit(main())
