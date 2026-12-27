#!/usr/bin/env python3
"""Generate the horror splash screen + launcher icons for THE LAST BELL APK.

Outputs:
  assets-src/splash.jpg                         (1920x1080, shown for 3 s)
  res/mipmap-{mdpi,hdpi,xhdpi,xxhdpi,xxxhdpi}/ic_launcher.png

Requires Pillow (`pip install pillow`) and a serif TTF (DejaVu is searched
in the usual system font directories).
"""
import os
import random
import glob
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

ROOT = os.path.dirname(os.path.abspath(__file__))
random.seed(46)

GOLD = (198, 160, 60)
GOLD_DARK = (148, 112, 34)
BLOOD = (168, 22, 28)
BLOOD_DARK = (96, 10, 14)
BONE = (232, 227, 213)
PALE = (168, 160, 142)


def find_font(size, bold=True):
    patterns = []
    name = "DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"
    patterns += [f"/usr/share/fonts/truetype/dejavu/{name}",
                 f"/usr/share/fonts/**/DejaVuSerif*Bold*.ttf" if bold else f"/usr/share/fonts/**/DejaVuSerif.ttf"]
    for pat in patterns:
        hits = glob.glob(pat, recursive=True)
        if hits:
            return ImageFont.truetype(hits[0], size)
    return ImageFont.load_default(size=size)


def draw_bell(d, cx, top, h, gold=GOLD, dark=GOLD_DARK, shadow=None):
    """Flat poster-style bell silhouette. `h` = total height incl. clapper."""
    w = h * 0.52
    x0, x1 = cx - w / 2, cx + w / 2
    knob_r = h * 0.045
    knob_y = top + knob_r
    dome_bot = top + h * 0.52
    skirt_y0 = top + h * 0.46
    skirt_y1 = top + h * 0.66
    rim_h = h * 0.07
    clapper_r = h * 0.07
    clapper_cy = skirt_y1 + h * 0.075

    def shapes(off=(0, 0)):
        ox, oy = off
        return [
            ("ellipse", [cx - knob_r + ox, knob_y - knob_r + oy, cx + knob_r + ox, knob_y + knob_r + oy]),
            ("ellipse", [x0 + ox, top + h * 0.10 + oy, x1 + ox, dome_bot + oy]),
            ("polygon", [(x0 - w * 0.06 + ox, skirt_y0 + oy), (x1 + w * 0.06 + ox, skirt_y0 + oy),
                         (x1 + w * 0.13 + ox, skirt_y1 + oy), (x0 - w * 0.13 + ox, skirt_y1 + oy)]),
            ("ellipse", [x0 - w * 0.13 + ox, skirt_y1 - rim_h / 2 + oy, x1 + w * 0.13 + ox, skirt_y1 + rim_h / 2 + oy]),
        ]

    if shadow is not None:
        for kind, pts in shapes((h * 0.035, h * 0.045)):
            if kind == "ellipse":
                d.ellipse(pts, fill=shadow)
            else:
                d.polygon(pts, fill=shadow)
        d.ellipse([cx - clapper_r + h * 0.035, clapper_cy - clapper_r + h * 0.045,
                   cx + clapper_r + h * 0.035, clapper_cy + clapper_r + h * 0.045], fill=shadow)
    for kind, pts in shapes():
        if kind == "ellipse":
            d.ellipse(pts, fill=gold)
        else:
            d.polygon(pts, fill=gold)
    # Rim shading in darker gold.
    d.ellipse([x0 - w * 0.13, skirt_y1 - rim_h / 2, x1 + w * 0.13, skirt_y1 + rim_h / 2], fill=dark)
    d.ellipse([x0 - w * 0.13, skirt_y1 - rim_h / 2, x1 + w * 0.13, skirt_y1 + rim_h * 0.1], fill=gold)
    # Highlight stripe on the dome.
    d.ellipse([x0 + w * 0.18, top + h * 0.16, x0 + w * 0.34, dome_bot - h * 0.06], fill=(222, 190, 96))
    # Clapper: blood-red ball.
    d.ellipse([cx - clapper_r, clapper_cy - clapper_r, cx + clapper_r, clapper_cy + clapper_r],
              fill=(150, 18, 24), outline=dark, width=max(2, int(h * 0.012)))


def spaced_width(d, text, font, spacing):
    if not text:
        return 0
    return sum(d.textlength(ch, font=font) for ch in text) + spacing * (len(text) - 1)


def draw_spaced(d, cx, y, text, font, color, spacing=0, shadow=None, shadow_off=(5, 5)):
    total = spaced_width(d, text, font, spacing)
    x = cx - total / 2
    for ch in text:
        w = d.textlength(ch, font=font)
        if shadow is not None:
            d.text((x + shadow_off[0], y + shadow_off[1]), ch, font=font, fill=shadow)
        d.text((x, y), ch, font=font, fill=color)
        x += w + spacing
    return total


def make_splash():
    W, H = 1920, 1080
    img = Image.new("RGB", (W, H), (5, 6, 8))
    d = ImageDraw.Draw(img)
    # Vertical gradient.
    top_c, bot_c = (7, 9, 13), (3, 3, 5)
    for yy in range(H):
        t = yy / H
        d.line([(0, yy), (W, yy)], fill=tuple(int(top_c[i] + (bot_c[i] - top_c[i]) * t) for i in range(3)))

    # Blood glow behind bell/title.
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([W // 2 - 560, 60, W // 2 + 560, 820], fill=(110, 12, 16, 120))
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
    d = ImageDraw.Draw(img)

    # Fog bands.
    fog = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fog)
    for (x0, y0, x1, y1, a) in [(200, 800, 1700, 1010, 26), (500, 860, 1500, 1060, 20),
                               (0, 40, 700, 220, 16), (1250, 20, 1920, 200, 14)]:
        fd.ellipse([x0, y0, x1, y1], fill=(210, 215, 220, a))
    fog = fog.filter(ImageFilter.GaussianBlur(60))
    img = Image.alpha_composite(img.convert("RGBA"), fog).convert("RGB")
    d = ImageDraw.Draw(img)

    # Scratches + grain.
    for _ in range(46):
        x = random.randint(0, W)
        y = random.randint(0, H - 200)
        ln = random.randint(60, 420)
        d.line([(x, y), (x + random.randint(-8, 8), y + ln)], fill=(200, 205, 210), width=1)
    noise = Image.frombytes("L", (480, 270), os.urandom(480 * 270)).resize((W, H), Image.NEAREST)
    noise_rgba = noise.convert("RGBA")
    noise_rgba.putalpha(16)
    img = Image.alpha_composite(img.convert("RGBA"), noise_rgba).convert("RGB")
    d = ImageDraw.Draw(img)

    draw_bell(d, W // 2, 128, 300, shadow=BLOOD_DARK)

    font_title = find_font(168)
    draw_spaced(d, W // 2, 478, "THE LAST BELL", font_title, BONE, spacing=14,
                shadow=BLOOD_DARK, shadow_off=(6, 6))

    # Divider with center diamond.
    dy = 712
    d.rectangle([W // 2 - 380, dy, W // 2 - 40, dy + 4], fill=BLOOD)
    d.rectangle([W // 2 + 40, dy, W // 2 + 380, dy + 4], fill=BLOOD)
    cxm, cym, r = W // 2, dy + 2, 13
    d.polygon([(cxm, cym - r), (cxm + r, cym), (cxm, cym + r), (cxm - r, cym)], fill=BLOOD)

    font_tag = find_font(38, bold=False)
    draw_spaced(d, W // 2, 748, "SOME CLASSROOMS SHOULD REMAIN EMPTY", font_tag, PALE, spacing=10)

    font_top = find_font(30, bold=False)
    draw_spaced(d, W // 2, 48, "A 3D HORROR SURVIVAL EXPERIENCE", font_top, (140, 132, 114), spacing=12)

    # Credits.
    font_credit = find_font(48)
    cred = "MADE BY AVINASH KUMAR"
    tw = spaced_width(d, cred, font_credit, 16)
    cy = 948
    line_w = 150
    d.line([(W // 2 - tw / 2 - line_w - 30, cy + 26), (W // 2 - tw / 2 - 30, cy + 26)], fill=BLOOD, width=3)
    d.line([(W // 2 + tw / 2 + 30, cy + 26), (W // 2 + tw / 2 + line_w + 30, cy + 26)], fill=BLOOD, width=3)
    draw_spaced(d, W // 2, cy, cred, font_credit, BONE, spacing=16, shadow=BLOOD_DARK, shadow_off=(3, 3))

    # Vignette.
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([-W * 0.18, -H * 0.30, W * 1.18, H * 1.30], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(140))
    black = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    black.putalpha(ImageChops.invert(mask).point(lambda v: int(v * 0.82)))
    img = Image.alpha_composite(img.convert("RGBA"), black).convert("RGB")

    out_dir = os.path.join(ROOT, "assets-src")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "splash.jpg")
    img.save(out, "JPEG", quality=88)
    print("wrote", out, img.size)


def make_icon_master():
    S = 512
    img = Image.new("RGB", (S, S), (7, 9, 13))
    d = ImageDraw.Draw(img)
    for yy in range(S):
        t = yy / S
        d.line([(0, yy), (S, yy)], fill=(int(10 - 4 * t), int(12 - 5 * t), int(17 - 7 * t)))
    # Blood ring.
    d.ellipse([52, 52, S - 52, S - 52], outline=BLOOD, width=13)
    d.ellipse([74, 74, S - 74, S - 74], outline=(70, 60, 48), width=3)
    draw_bell(d, S // 2, 118, 252, shadow=BLOOD_DARK)
    return img


def make_icons():
    master = make_icon_master()
    densities = [("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144), ("xxxhdpi", 192)]
    for name, size in densities:
        out_dir = os.path.join(ROOT, "res", f"mipmap-{name}")
        os.makedirs(out_dir, exist_ok=True)
        out = os.path.join(out_dir, "ic_launcher.png")
        master.resize((size, size), Image.LANCZOS).save(out, "PNG")
        print("wrote", out)


if __name__ == "__main__":
    make_splash()
    make_icons()
