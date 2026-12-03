#!/usr/bin/env python3
"""Render entry.png: one-page world-news front page for Thursday 3 December 2026.

Run: python3 render.py  ->  writes entry.png (1024x1024) next to this file.
All news text is embedded below (researched 3 Dec 2026, cross-checked across
Reuters / Jagran Josh / StudMentor). No network, no timestamps, no randomness:
re-running produces the identical file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

NAVY = (13, 27, 62)
NAVY2 = (24, 48, 96)
GOLD = (212, 175, 55)
RED = (178, 34, 34)
INK = (20, 20, 20)
GREY = (90, 90, 90)
LIGHT = (242, 243, 245)
WHITE = (255, 255, 255)
TEAL = (0, 110, 110)
PURPLE = (90, 50, 130)
GREEN = (34, 120, 60)
ORANGE = (200, 90, 20)
BROWN = (120, 72, 20)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y

def rounded(draw, box, r, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

# ---------- small vector icons, drawn with shapes ----------
def icon_train(d, x, y, s, c, bg=None):
    d.rounded_rectangle([x, y, x + s, y + s * 0.62], radius=s * 0.08, fill=c)
    # windows and stripe cut out in the panel colour so the white body reads
    for wx in (0.12, 0.64):
        d.rectangle([x + s * wx, y + s * 0.14, x + s * (wx + 0.24), y + s * 0.34], fill=bg)
    d.rectangle([x + s * 0.12, y + s * 0.42, x + s * 0.88, y + s * 0.5], fill=bg)
    d.line([x + s * 0.1, y + s * 0.86, x + s * 0.9, y + s * 0.86], fill=c, width=3)

def icon_chart(d, x, y, s, c, bg=None):
    pts = [(x + s * 0.08, y + s * 0.72), (x + s * 0.32, y + s * 0.5),
           (x + s * 0.5, y + s * 0.62), (x + s * 0.72, y + s * 0.28),
           (x + s * 0.92, y + s * 0.14)]
    d.line(pts, fill=c, width=max(4, s // 12), joint="curve")
    d.polygon([(x + s * 0.92, y + s * 0.14), (x + s * 0.78, y + s * 0.14),
               (x + s * 0.92, y + s * 0.28)], fill=c)
    d.line([x + s * 0.08, y + s * 0.88, x + s * 0.92, y + s * 0.88], fill=c, width=3)

def icon_quake(d, x, y, s, c, bg=None):
    for i, yy in enumerate((0.24, 0.5, 0.76)):
        amp = (0.16, 0.22, 0.14)[i]
        pts = []
        for k in range(9):
            px = x + s * (0.06 + 0.11 * k)
            py = y + s * (yy + amp * (1 if k % 2 else -1) * (0.6 if k in (3, 4, 5) else 0.25))
            pts.append((px, py))
        d.line(pts, fill=c, width=max(3, s // 14), joint="curve")

def icon_scales(d, x, y, s, c, bg=None):
    d.line([x + s * 0.5, y + s * 0.12, x + s * 0.5, y + s * 0.82], fill=c, width=4)
    d.line([x + s * 0.16, y + s * 0.24, x + s * 0.84, y + s * 0.24], fill=c, width=4)
    for cx in (x + s * 0.2, x + s * 0.8):
        d.line([cx, y + s * 0.24, cx, y + s * 0.5], fill=c, width=3)
        d.polygon([(cx - s * 0.16, y + s * 0.5), (cx + s * 0.16, y + s * 0.5),
                   (cx, y + s * 0.72)], outline=c, width=3)
    d.line([x + s * 0.3, y + s * 0.82, x + s * 0.7, y + s * 0.82], fill=c, width=4)

def icon_film(d, x, y, s, c, bg=None):
    # outline only: a filled body would be one unreadable white blob
    d.rounded_rectangle([x, y, x + s, y + s * 0.8], radius=s * 0.08, outline=c, width=5)
    for k in range(4):
        yy = y + s * (0.12 + k * 0.17)
        d.rectangle([x + s * 0.08, yy, x + s * 0.2, yy + s * 0.09], fill=c)
    d.polygon([(x + s * 0.4, y + s * 0.26), (x + s * 0.4, y + s * 0.56),
               (x + s * 0.68, y + s * 0.41)], fill=c)

def icon_flag(d, x, y, s, c, bg=None):
    d.line([x + s * 0.2, y + s * 0.1, x + s * 0.2, y + s * 0.88], fill=c, width=5)
    d.polygon([(x + s * 0.2, y + s * 0.12), (x + s * 0.9, y + s * 0.12),
               (x + s * 0.9, y + s * 0.52), (x + s * 0.2, y + s * 0.52)], fill=c)
    for yy in (0.22, 0.32, 0.42):
        d.line([x + s * 0.3, y + s * yy, x + s * 0.8, y + s * yy], fill=WHITE, width=3)

def icon_barrel(d, x, y, s, c, bg=None):
    # outline only, same reason as the film icon
    d.rounded_rectangle([x + s * 0.18, y + s * 0.08, x + s * 0.82, y + s * 0.9],
                        radius=s * 0.06, outline=c, width=5)
    for yy in (0.28, 0.68):
        d.line([x + s * 0.18, y + s * yy, x + s * 0.82, y + s * yy], fill=c, width=3)
    d.text((x + s * 0.5, y + s * 0.48), "$", font=SANS_B(int(s * 0.3)), fill=c, anchor="mm")

ICONS = {"train": icon_train, "chart": icon_chart, "quake": icon_quake,
         "scales": icon_scales, "film": icon_film, "flag": icon_flag,
         "barrel": icon_barrel}

CARDS = [
    ("BUFFETT DIES AT 96", "Warren Buffett, the legendary Berkshire Hathaway chairman and the world's most famous investor, dies aged 96. Tributes pour in from around the globe.",
     "chart", GOLD, "BUSINESS"),
    ("ALASKA QUAKE 7.5", "A magnitude 7.5 earthquake strikes near Alaska's Aleutian Islands. A tsunami warning is issued for coastal areas.",
     "quake", RED, "DISASTER"),
    ("UN: WAR CRIMES IN LEBANON", "A UN investigation finds reasonable grounds that Israel may have committed war crimes and crimes against humanity in Lebanon.",
     "scales", NAVY2, "MIDEAST"),
    ("MICHAEL CAINE DIES AT 93", "Acclaimed British actor Michael Caine, a two-time Oscar winner, dies aged 93 after a career spanning seven decades.",
     "film", PURPLE, "CULTURE"),
    ("US HALTS IMMIGRATION", "The US suspends all immigration applications and naturalisation ceremonies for citizens of 19 countries.",
     "flag", TEAL, "AMERICA"),
    ("BRENT CRUDE ABOVE $96", "Brent crude climbs above $96 a barrel amid shipping concerns in the Strait of Hormuz.",
     "barrel", BROWN, "ENERGY"),
]

TICKER = ("ALSO TODAY:  Mexico quake 6.8  •  Germany €6.7bn space defence  •  "
          "Oxford Word of the Year: “slopaganda”  •  India parliament grows to 850 seats  •  "
          "50 migrants die off Mauritania")

def main():
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 124], fill=GOLD)
    d.text((28, 16), "THE WORLD IN ONE PAGE", font=SERIF_B(52), fill=WHITE)
    d.text((28, 76), "THURSDAY  3  DECEMBER  2026", font=SANS_B(30), fill=GOLD)
    d.text((W - 28, 22), "ONE DAY •", font=SANS_B(24), fill=WHITE, anchor="ra")
    d.text((W - 28, 54), "ONE IMAGE", font=SANS_B(24), fill=WHITE, anchor="ra")
    d.text((W - 28, 86), "WORLD NEWS", font=SANS_B(24), fill=GOLD, anchor="ra")

    # ---- hero: Kim in Beijing ----
    y0, y1 = 140, 336
    rounded(d, [24, y0, W - 24, y1], 14, fill=LIGHT, outline=NAVY, width=2)
    d.rounded_rectangle([24, y0, 300, y1], radius=14, fill=RED)
    d.rectangle([286, y0, 300, y1], fill=RED)  # square off the inner edge
    icon_train(d, 90, y0 + 34, 120, WHITE, bg=RED)
    d.text((162, y0 + 160), "BEIJING", font=SANS_B(24), fill=WHITE, anchor="mm")
    d.text((322, y0 + 12), "KIM IN BEIJING", font=SERIF_B(44), fill=NAVY)
    d.text((322, y0 + 62), "FIRST STATE VISIT IN 15 YEARS", font=SANS_B(24), fill=RED)
    hero_body = ("Kim Jong Un arrives by armoured train for his first state visit to "
                 "China in 15 years. Xi Jinping welcomes him, pledging stronger ties.")
    draw_lines(d, wrap(d, hero_body, SANS(22), 640), 322, y0 + 98, SANS(22), INK, 29)

    # ---- 2 x 3 card grid ----
    gx, gy = 24, 352
    cw, ch, gap = 478, 180, 16
    for i, (head, body, icon, colour, tag) in enumerate(CARDS):
        cx = gx + (i % 2) * (cw + gap)
        cy = gy + (i // 2) * (ch + gap)
        rounded(d, [cx, cy, cx + cw, cy + ch], 12, fill=WHITE, outline=(200, 205, 210), width=2)
        d.rounded_rectangle([cx, cy, cx + 92, cy + ch], radius=12, fill=colour)
        d.rectangle([cx + 80, cy, cx + 92, cy + ch], fill=colour)
        ICONS[icon](d, cx + 14, cy + 18, 64, WHITE, bg=colour)
        d.text((cx + 46, cy + ch - 20), tag, font=SANS_B(13), fill=WHITE, anchor="mm")
        hl = wrap(d, head, SANS_B(25), cw - 116)
        yy = draw_lines(d, hl, cx + 108, cy + 14, SANS_B(25), NAVY, 30)
        draw_lines(d, wrap(d, body, SANS(19), cw - 116), cx + 108, yy + 4, SANS(19), INK, 24)

    # ---- ticker footer ----
    ty = gy + 3 * ch + 2 * gap + 14  # 938; band 938-998, caption below it
    d.rectangle([0, ty, W, ty + 60], fill=NAVY)
    tick = wrap(d, TICKER, SANS_B(19), W - 48)
    yy = ty + 9
    for ln in tick:
        d.text((24, yy), ln, font=SANS_B(19), fill=WHITE)
        yy += 23
    d.text((24, H - 22), "Events of 3 December 2026, as reported that day.",
           font=SANS(15), fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} {os.path.getsize(out)} bytes")

if __name__ == "__main__":
    main()
