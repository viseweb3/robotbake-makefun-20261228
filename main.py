#!/usr/bin/env python3
"""Draw a tiny flour-dusted kitchen robot proudly holding a lopsided loaf.

Drawn from scratch with Pillow at twice the final size, then downsampled
to a crisp 1024x1024 PNG. No text, no external assets.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

S = 2


def xy(points):
    return [(x * S, y * S) for x, y in points]


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def build():
    W = H = 1024
    img = Image.new("RGB", (W * S, H * S), (250, 226, 192))
    d = ImageDraw.Draw(img, "RGBA")
    rng = random.Random(7)

    # --- warm kitchen wall + tiles --------------------------------------
    for y in range(H):
        t = y / H
        d.line([(0, y * S), (W * S, y * S)],
               fill=(int(252 - 26 * t), int(230 - 34 * t), int(196 - 40 * t)),
               width=S)
    for gx in range(0, W + 1, 128):
        d.line(xy([(gx, 0), (gx, 690)]), fill=(232, 198, 158, 120),
               width=3 * S)
    for gy in range(0, 691, 128):
        d.line(xy([(0, gy), (W, gy)]), fill=(232, 198, 158, 120),
               width=3 * S)
    # bunting across the top
    cols = [(214, 84, 74), (242, 170, 72), (84, 158, 150), (240, 120, 140)]
    pts = [(x, 34 + 62 * math.sin(math.pi * x / W)) for x in range(0, W + 1, 32)]
    d.line(xy(pts), fill=(150, 104, 70), width=4 * S)
    for i, x in enumerate(range(56, W, 118)):
        y = 34 + 62 * math.sin(math.pi * x / W)
        d.polygon(xy([(x - 34, y), (x + 34, y), (x, y + 66)]),
                  fill=cols[i % 4])

    # window with morning light, left
    d.rounded_rectangle(box(66, 168, 300, 452), radius=22 * S,
                        fill=(186, 224, 238), outline=(150, 104, 70),
                        width=12 * S)
    d.line(xy([(183, 168), (183, 452)]), fill=(150, 104, 70), width=9 * S)
    d.line(xy([(66, 310), (300, 310)]), fill=(150, 104, 70), width=9 * S)
    d.ellipse(box(96, 196, 168, 268), fill=(255, 216, 110))
    d.ellipse(box(196, 352, 286, 396), fill=(255, 255, 255, 220))
    d.ellipse(box(84, 378, 170, 416), fill=(255, 255, 255, 200))
    # shelf with jars, right
    d.rounded_rectangle(box(726, 330, 972, 356), radius=8 * S,
                        fill=(170, 116, 72))
    for jx, jc, jh in [(748, (240, 170, 90), 92), (826, (214, 110, 100), 118),
                       (908, (120, 180, 160), 80)]:
        d.rounded_rectangle(box(jx, 330 - jh, jx + 58, 330), radius=14 * S,
                            fill=jc, outline=(140, 96, 62), width=4 * S)
        d.rounded_rectangle(box(jx + 6, 330 - jh - 18, jx + 52, 330 - jh + 4),
                            radius=8 * S, fill=(120, 82, 54))
        d.ellipse(box(jx + 12, 330 - jh + 18, jx + 30, 330 - 24),
                  fill=(255, 255, 255, 90))

    # --- counter / table --------------------------------------------------
    d.rectangle(box(0, 688, W, H), fill=(196, 138, 88))
    for y in range(688, H):
        t = (y - 688) / (H - 688)
        d.line([(0, y * S), (W * S, y * S)],
               fill=(int(204 - 34 * t), int(146 - 30 * t), int(94 - 22 * t)),
               width=S)
    d.rectangle(box(0, 688, W, 716), fill=(222, 168, 112))
    for gx in range(90, W, 180):
        d.line(xy([(gx, 720), (gx - 26, H)]), fill=(168, 112, 66, 130),
               width=4 * S)
    # checked cloth under the robot
    d.polygon(xy([(238, 1024), (330, 760), (720, 760), (824, 1024)]),
              fill=(250, 244, 230))
    for i in range(6):
        x0 = 300 + i * 82
        d.line(xy([(x0, 764), (x0 - 34 + i * 12, 1024)]),
               fill=(226, 120, 110, 150), width=13 * S)
    for i in range(4):
        y0 = 806 + i * 58
        d.line(xy([(312 - i * 16, y0), (742 + i * 18, y0)]),
               fill=(226, 120, 110, 130), width=12 * S)

    # flour spills, eggs, rolling pin, mixing bowl: the baking chaos
    for x, y, r in [(214, 850, 92), (812, 892, 110), (640, 962, 130),
                    (330, 968, 96)]:
        d.ellipse(box(x - r, y - r * .3, x + r, y + r * .3),
                  fill=(255, 252, 246, 235))
    for _ in range(240):
        x, y = rng.gauss(512, 330), rng.gauss(880, 90)
        if 716 < y < 1010:
            r = rng.uniform(2, 6)
            d.ellipse(box(x - r, y - r, x + r, y + r),
                      fill=(255, 255, 250, rng.randint(120, 235)))
    # cracked eggs
    for ex, ey in [(176, 928), (856, 806)]:
        d.ellipse(box(ex - 40, ey - 16, ex + 40, ey + 20),
                  fill=(255, 246, 230))
        d.ellipse(box(ex - 19, ey - 15, ex + 19, ey + 15),
                  fill=(250, 176, 52))
        d.polygon(xy([(ex + 52, ey - 26), (ex + 92, ey - 34),
                      (ex + 86, ey + 8), (ex + 56, ey + 4)]),
                  fill=(255, 250, 240), outline=(214, 190, 160))
    # rolling pin, bottom left, dusted white
    d.save() if hasattr(d, "save") else None
    pin = Image.new("RGBA", (420 * S, 130 * S), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pin)
    pd.rounded_rectangle(box(70, 34, 350, 96), radius=30 * S,
                         fill=(226, 178, 120))
    pd.rounded_rectangle(box(6, 50, 76, 80), radius=14 * S, fill=(178, 120, 72))
    pd.rounded_rectangle(box(344, 50, 414, 80), radius=14 * S,
                         fill=(178, 120, 72))
    for _ in range(46):
        x, y = rng.uniform(80, 340), rng.uniform(40, 90)
        pd.ellipse(box(x - 9, y - 5, x + 9, y + 5), fill=(255, 252, 246, 200))
    pin = pin.rotate(14, resample=Image.BICUBIC, expand=True)
    img.paste(pin, (int(28 * S), int(856 * S)), pin)
    d = ImageDraw.Draw(img, "RGBA")
    # mixing bowl with dough blob, right
    d.pieslice(box(742, 756, 964, 940), 0, 180, fill=(84, 158, 170))
    d.ellipse(box(742, 742, 964, 800), fill=(64, 132, 146))
    d.ellipse(box(772, 716, 934, 796), fill=(246, 224, 186))
    d.ellipse(box(812, 700, 884, 756), fill=(250, 232, 198))
    d.line(xy([(880, 742), (962, 660)]), fill=(170, 116, 72), width=17 * S)
    d.ellipse(box(946, 642, 986, 682), fill=(196, 140, 88))

    # --- the robot ---------------------------------------------------------
    rx, ry = 512, 548
    d.ellipse(box(rx - 220, 952, rx + 230, 1010), fill=(150, 100, 58, 120))
    # little legs + shoes peeking under the body
    for lx in (rx - 92, rx + 44):
        d.rounded_rectangle(box(lx, ry + 330, lx + 48, ry + 416), radius=16 * S,
                            fill=(96, 116, 140))
        d.rounded_rectangle(box(lx - 16, ry + 398, lx + 86, ry + 440),
                            radius=20 * S, fill=(214, 84, 74))
        d.rectangle(box(lx - 16, ry + 424, lx + 86, ry + 440),
                    fill=(250, 244, 230))
    # arms raised high, holding the loaf tray overhead like a trophy
    for side in (-1, 1):
        shoulder = (rx + side * 168, ry + 96)
        elbow = (rx + side * 268, ry - 62)
        hand = (rx + side * 208, ry - 296)
        d.line(xy([shoulder, elbow, hand]), fill=(120, 144, 168),
               width=52 * S, joint="curve")
        d.line(xy([shoulder, elbow, hand]), fill=(158, 182, 204),
               width=30 * S, joint="curve")
        d.ellipse(box(elbow[0] - 30, elbow[1] - 30, elbow[0] + 30,
                      elbow[1] + 30), fill=(96, 116, 140))
        # three-finger claw under the tray
        for fa in (-38, 0, 38):
            a = math.radians(-90 + fa)
            d.line(xy([hand, (hand[0] + 44 * math.cos(a),
                              hand[1] + 44 * math.sin(a))]),
                   fill=(96, 116, 140), width=17 * S)
    # body: rounded tin torso with an apron
    d.rounded_rectangle(box(rx - 190, ry - 30, rx + 190, ry + 368),
                        radius=96 * S, fill=(168, 196, 216),
                        outline=(96, 116, 140), width=7 * S)
    d.rounded_rectangle(box(rx - 190, ry - 30, rx - 40, ry + 368),
                        radius=96 * S, fill=(255, 255, 255, 70))
    d.polygon(xy([(rx - 128, ry + 66), (rx + 128, ry + 66),
                  (rx + 152, ry + 356), (rx - 152, ry + 356)]),
              fill=(250, 244, 230))
    d.line(xy([(rx - 128, ry + 66), (rx - 84, ry - 22)]), fill=(226, 120, 110),
           width=15 * S)
    d.line(xy([(rx + 128, ry + 66), (rx + 84, ry - 22)]), fill=(226, 120, 110),
           width=15 * S)
    d.rounded_rectangle(box(rx - 74, ry + 238, rx + 74, ry + 330),
                        radius=18 * S, outline=(226, 120, 110), width=7 * S)
    # a tiny heart stitched on the apron pocket (no text anywhere)
    hx, hy = rx, ry + 272
    d.polygon(xy([(hx, hy + 40), (hx - 38, hy - 4), (hx - 20, hy - 30),
                  (hx, hy - 12), (hx + 20, hy - 30), (hx + 38, hy - 4)]),
              fill=(226, 96, 104))
    # chest dial + buttons above the apron
    d.ellipse(box(rx - 34, ry + 2, rx + 34, ry + 60), fill=(255, 248, 230),
              outline=(96, 116, 140), width=5 * S)
    d.line(xy([(rx, ry + 31), (rx + 20, ry + 14)]), fill=(214, 84, 74),
           width=6 * S)
    for bx, bc in [(rx - 96, (250, 176, 52)), (rx + 96, (84, 180, 130))]:
        d.ellipse(box(bx - 17, ry + 14, bx + 17, ry + 48), fill=bc,
                  outline=(96, 116, 140), width=4 * S)

    # head: round tin, big proud eyes, antenna with a cherry
    d.rounded_rectangle(box(rx - 176, ry - 330, rx + 176, ry - 36),
                        radius=118 * S, fill=(196, 220, 236),
                        outline=(96, 116, 140), width=7 * S)
    d.rounded_rectangle(box(rx - 176, ry - 330, rx - 30, ry - 36),
                        radius=118 * S, fill=(255, 255, 255, 80))
    # ear dials
    for side in (-1, 1):
        ex = rx + side * 182
        d.ellipse(box(ex - 34, ry - 216, ex + 34, ry - 148),
                  fill=(250, 176, 52), outline=(96, 116, 140), width=5 * S)
        d.ellipse(box(ex - 13, ry - 195, ex + 13, ry - 169), fill=(214, 84, 74))
    # face screen
    d.rounded_rectangle(box(rx - 138, ry - 292, rx + 138, ry - 78),
                        radius=76 * S, fill=(38, 52, 78))
    for ex in (rx - 62, rx + 62):
        d.ellipse(box(ex - 27, ry - 238, ex + 27, ry - 176),
                  fill=(140, 240, 220))
        d.ellipse(box(ex - 9, ry - 230, ex + 9, ry - 206), fill=(255, 255, 255))
        # happy closed-lid arc above each eye
        d.arc(box(ex - 34, ry - 262, ex + 34, ry - 206), 195, 345,
              fill=(140, 240, 220), width=8 * S)
    # big open grin
    d.pieslice(box(rx - 58, ry - 196, rx + 58, ry - 104), 8, 172,
               fill=(255, 248, 230))
    d.arc(box(rx - 58, ry - 196, rx + 58, ry - 104), 8, 172,
          fill=(140, 240, 220), width=7 * S)
    for ex in (rx - 104, rx + 104):  # blush lights
        d.ellipse(box(ex - 24, ry - 168, ex + 24, ry - 138),
                  fill=(248, 140, 140, 190))
    # chef hat, slightly squashed and floury
    d.rounded_rectangle(box(rx - 118, ry - 392, rx + 118, ry - 318),
                        radius=26 * S, fill=(255, 252, 246),
                        outline=(214, 200, 182), width=5 * S)
    for cxo, cyo, cr in [(-84, -404, 62), (0, -436, 78), (84, -404, 62)]:
        d.ellipse(box(rx + cxo - cr, ry + cyo - cr * .78, rx + cxo + cr,
                      ry + cyo + cr * .78), fill=(255, 252, 246),
                  outline=(214, 200, 182), width=5 * S)
    d.ellipse(box(rx - 60, ry - 478, rx + 66, ry - 404),
              fill=(255, 255, 255, 160))

    # --- the hilariously lopsided sourdough, held overhead ----------------
    # tray
    ty = ry - 308
    d.ellipse(box(rx - 268, ty - 26, rx + 268, ty + 34), fill=(120, 140, 162))
    d.ellipse(box(rx - 268, ty - 34, rx + 268, ty + 22), fill=(176, 196, 214))
    # loaf: one huge dome, one sad little shoulder, leaning hard left
    loaf = [(rx - 238, ty - 14), (rx - 252, ty - 88), (rx - 196, ty - 156),
            (rx - 86, ty - 188), (rx + 30, ty - 170), (rx + 96, ty - 120),
            (rx + 196, ty - 96), (rx + 238, ty - 50), (rx + 222, ty - 14)]
    d.polygon(xy(loaf), fill=(206, 138, 66))
    d.polygon(xy([(rx - 238, ty - 14), (rx - 252, ty - 88),
                  (rx - 196, ty - 156), (rx - 120, ty - 178),
                  (rx - 128, ty - 14)]), fill=(226, 164, 88))
    d.polygon(xy([(rx + 96, ty - 120), (rx + 196, ty - 96),
                  (rx + 238, ty - 50), (rx + 222, ty - 14),
                  (rx + 130, ty - 14)]), fill=(184, 112, 50))
    # scored slashes, sliding downhill with the lean
    for sx, sy, ln in [(-168, -146, 92), (-66, -160, 104), (44, -136, 88),
                       (142, -96, 70)]:
        d.line(xy([(rx + sx, ty + sy), (rx + sx + ln, ty + sy + 34)]),
               fill=(250, 226, 178), width=17 * S)
        d.line(xy([(rx + sx, ty + sy), (rx + sx + ln, ty + sy + 34)]),
               fill=(166, 96, 40), width=5 * S)
    # steam curls of triumph
    for sx in (rx - 150, rx - 20, rx + 120):
        pts = [(sx + 16 * math.sin(k / 11), ty - 196 - k)
               for k in range(0, 36, 7)]
        d.line(xy(pts), fill=(255, 255, 255, 205), width=10 * S)
    # sparkle stars around the loaf
    for x, y, r in [(rx - 300, ty - 210, 22), (rx + 306, ty - 168, 18),
                    (rx + 262, ty - 300, 14), (rx - 268, ty - 330, 15)]:
        d.polygon(xy([(x, y - r), (x + r * .24, y - r * .24), (x + r, y),
                      (x + r * .24, y + r * .24), (x, y + r),
                      (x - r * .24, y + r * .24), (x - r, y),
                      (x - r * .24, y - r * .24)]), fill=(250, 190, 70))

    # --- flour dusting over the whole robot -------------------------------
    for _ in range(420):
        x = rng.gauss(rx, 205)
        y = rng.gauss(ry + 40, 330)
        if ry - 470 < y < ry + 390 and rx - 330 < x < rx + 330:
            r = rng.uniform(2.5, 9)
            d.ellipse(box(x - r, y - r * .7, x + r, y + r * .7),
                      fill=(255, 255, 252, rng.randint(70, 200)))
    # one proud flour handprint on the apron
    hx, hy = rx - 92, ry + 168
    d.ellipse(box(hx - 26, hy - 20, hx + 26, hy + 30), fill=(255, 255, 252, 225))
    for i, dx in enumerate((-30, -11, 9, 28)):
        d.rounded_rectangle(box(hx + dx - 8, hy - 58 + abs(i - 1.5) * 7,
                                hx + dx + 8, hy - 14), radius=8 * S,
                            fill=(255, 255, 252, 225))
    # flour puff cloud drifting off the hat
    for x, y, r in [(rx + 196, ry - 430, 42), (rx + 248, ry - 402, 32),
                    (rx + 160, ry - 396, 30)]:
        d.ellipse(box(x - r, y - r * .72, x + r, y + r * .72),
                  fill=(255, 255, 252, 215))

    # a small mouse in a chef hat applauding from the counter edge
    mx, my = 118, 742
    d.ellipse(box(mx - 52, my - 34, mx + 58, my + 44), fill=(168, 160, 178))
    d.ellipse(box(mx + 34, my - 52, mx + 92, my + 6), fill=(178, 170, 188))
    d.ellipse(box(mx + 44, my - 84, mx + 84, my - 44), fill=(168, 160, 178))
    d.ellipse(box(mx + 54, my - 74, mx + 76, my - 52), fill=(248, 196, 200))
    d.ellipse(box(mx + 66, my - 34, mx + 78, my - 22), fill=(36, 34, 48))
    d.ellipse(box(mx + 86, my - 16, mx + 100, my - 4), fill=(238, 140, 150))
    d.arc(box(mx - 96, my + 18, mx - 30, my + 66), 90, 260,
          fill=(238, 170, 180), width=9 * S)
    d.rounded_rectangle(box(mx + 38, my - 96, mx + 92, my - 72),
                        radius=10 * S, fill=(255, 252, 246))
    d.ellipse(box(mx + 42, my - 124, mx + 90, my - 88), fill=(255, 252, 246))
    for px_ in (mx + 70, mx + 96):  # tiny clapping paws
        d.ellipse(box(px_ - 13, my + 8, px_ + 13, my + 32), fill=(248, 196, 200))

    # gentle vignette
    vig = Image.new("L", img.size, 0)
    vd = ImageDraw.Draw(vig)
    vd.ellipse(box(-300, -300, W + 300, H + 300), fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(200 * S))
    img = Image.composite(img, Image.new("RGB", img.size, (120, 78, 44)), vig)
    return img.resize((W, H), Image.LANCZOS)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    build().save(os.path.join(out_dir, "entry.png"), optimize=True)


if __name__ == "__main__":
    main()
