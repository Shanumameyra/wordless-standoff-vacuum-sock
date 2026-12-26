#!/usr/bin/env python3
"""Wordless Standoff: Robot Vacuum vs. One Stubborn Sock.

Deterministic offline Pillow drawing: a round robot vacuum in a cowboy
hat faces down one upright, arms-crossed sock on a living-room rug at
high noon. No text anywhere in the picture.
"""
import math
import os

from PIL import Image, ImageDraw

W = H = 1024
SS = 2  # supersample factor for smooth edges


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def draw_scene(d, s):
    # --- wall (warm plaster, vertical gradient) ---
    top, bot = (246, 222, 178), (232, 190, 138)
    for y in range(0, int(620 * s), 4):
        d.rectangle([0, y, W * s, y + 4], fill=lerp(top, bot, y / (620 * s)))

    # --- window with blazing noon sun, upper right ---
    wx0, wy0, wx1, wy1 = 640 * s, 70 * s, 950 * s, 400 * s
    d.rounded_rectangle([wx0 - 14 * s, wy0 - 14 * s, wx1 + 14 * s, wy1 + 14 * s],
                        radius=18 * s, fill=(120, 78, 46))
    d.rectangle([wx0, wy0, wx1, wy1], fill=(255, 236, 170))
    sun_cx, sun_cy, sun_r = 795 * s, 200 * s, 78 * s
    for r, col in [(150, (255, 244, 196)), (112, (255, 238, 168))]:
        d.ellipse([sun_cx - r * s, sun_cy - r * s, sun_cx + r * s, sun_cy + r * s], fill=col)
    d.ellipse([sun_cx - sun_r, sun_cy - sun_r, sun_cx + sun_r, sun_cy + sun_r],
              fill=(255, 214, 92), outline=(240, 170, 60), width=int(5 * s))
    # window cross bars
    d.rectangle([(wx0 + wx1) / 2 - 7 * s, wy0, (wx0 + wx1) / 2 + 7 * s, wy1], fill=(120, 78, 46))
    d.rectangle([wx0, (wy0 + wy1) / 2 - 7 * s, wx1, (wy0 + wy1) / 2 + 7 * s], fill=(120, 78, 46))

    # --- sun shaft slanting across the room ---
    shaft = Image.new("RGBA", (W * s, H * s), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shaft)
    sd.polygon([(660 * s, 400 * s), (950 * s, 400 * s), (760 * s, 900 * s), (300 * s, 900 * s)],
               fill=(255, 240, 180, 70))
    return shaft


def main():
    s = SS
    img = Image.new("RGB", (W * s, H * s), (246, 222, 178))
    d = ImageDraw.Draw(img, "RGBA")
    shaft = draw_scene(d, s)
    img.paste(Image.alpha_composite(img.convert("RGBA"), shaft).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # --- framed portrait of a legendary sock on the wall (no text) ---
    d.rounded_rectangle([96 * s, 96 * s, 356 * s, 396 * s], radius=10 * s, fill=(120, 78, 46))
    d.rectangle([116 * s, 116 * s, 336 * s, 376 * s], fill=(250, 240, 214))
    mini = [(196, 150), (256, 150), (256, 292), (276, 318), (266, 346),
            (224, 356), (160, 356), (140, 344), (140, 322), (176, 306), (196, 288)]
    d.polygon([(x * s, y * s) for x, y in mini], fill=(150, 110, 70))
    d.rectangle([196 * s, 150 * s, 256 * s, 176 * s], fill=(250, 240, 214))
    d.rectangle([196 * s, 160 * s, 256 * s, 168 * s], fill=(190, 90, 70))
    # skirting board where wall meets floor
    d.rectangle([0, 596 * s, W * s, 622 * s], fill=(150, 100, 60))

    # --- wooden floor ---
    floor_y = 620 * s
    for i in range(9):
        y0 = floor_y + i * 46 * s
        col = lerp((176, 118, 70), (140, 88, 50), i / 8)
        d.rectangle([0, y0, W * s, y0 + 46 * s], fill=col)
        d.line([0, y0, W * s, y0], fill=(110, 68, 38), width=int(3 * s))
        for j in range(4):  # plank seams, staggered
            x = ((j * 300 + i * 137) % 1024) * s
            d.line([x, y0, x, y0 + 46 * s], fill=(110, 68, 38), width=int(3 * s))

    # --- big oval rug (the duelling ground) ---
    rug = [70 * s, 640 * s, 954 * s, 985 * s]
    d.ellipse(rug, fill=(168, 52, 44))
    d.ellipse([100 * s, 662 * s, 924 * s, 963 * s], fill=(196, 74, 58))
    d.ellipse([150 * s, 692 * s, 874 * s, 933 * s], fill=(222, 120, 84))
    d.ellipse([215 * s, 722 * s, 809 * s, 903 * s], fill=(238, 178, 120))
    # rug fringe ticks
    for k in range(48):
        a = k / 48 * 2 * math.pi
        cx, cy = 512 * s, 812 * s
        x1, y1 = cx + 442 * s * math.cos(a), cy + 172 * s * math.sin(a)
        x2, y2 = cx + 462 * s * math.cos(a), cy + 186 * s * math.sin(a)
        d.line([x1, y1, x2, y2], fill=(240, 214, 170), width=int(4 * s))

    # --- long noon shadows stretching toward each other ---
    d.polygon([(180 * s, 880 * s), (430 * s, 880 * s), (560 * s, 940 * s), (250 * s, 945 * s)],
              fill=(90, 40, 30, 90))
    d.polygon([(660 * s, 880 * s), (800 * s, 880 * s), (900 * s, 935 * s), (700 * s, 940 * s)],
              fill=(90, 40, 30, 90))

    # ================= ROBOT VACUUM (left, the sheriff) =================
    vx, vy = 300 * s, 800 * s          # centre of the disc
    vr_x, vr_y = 165 * s, 78 * s       # disc radii (perspective ellipse)
    # side brush sweeping like a gunslinger's hovering hand (right side)
    for k in range(9):
        a = math.radians(-38 + k * 11)
        x1 = vx + 140 * s * math.cos(a)
        y1 = vy + 40 * s + 55 * s * math.sin(a)
        x2 = vx + 235 * s * math.cos(a)
        y2 = vy + 40 * s + 95 * s * math.sin(a)
        d.line([x1, y1, x2, y2], fill=(250, 200, 60), width=int(7 * s))
    # dust puffs kicked up by the brush
    for (px, py, pr, pa) in [(545, 880, 30, 110), (585, 905, 22, 90), (515, 910, 18, 80)]:
        d.ellipse([(px - pr) * s, (py - pr * 0.6) * s, (px + pr) * s, (py + pr * 0.6) * s],
                  fill=(226, 200, 160, pa))
    # body: dark disc with lighter top plate
    d.ellipse([vx - vr_x, vy - vr_y + 26 * s, vx + vr_x, vy + vr_y + 26 * s], fill=(52, 56, 66))
    d.ellipse([vx - vr_x, vy - vr_y, vx + vr_x, vy + vr_y], fill=(96, 104, 120))
    d.ellipse([vx - vr_x + 16 * s, vy - vr_y + 10 * s, vx + vr_x - 16 * s, vy + vr_y - 14 * s],
              fill=(140, 150, 168))
    # front bumper strip + glowing red "eye" sensor facing the sock
    d.arc([vx - vr_x + 6 * s, vy - vr_y + 16 * s, vx + vr_x - 6 * s, vy + vr_y + 20 * s],
          start=300, end=75, fill=(40, 44, 54), width=int(16 * s))
    d.ellipse([vx + 118 * s, vy + 6 * s, vx + 152 * s, vy + 40 * s], fill=(255, 70, 60))
    d.ellipse([vx + 128 * s, vy + 14 * s, vx + 142 * s, vy + 28 * s], fill=(255, 190, 180))
    # lidar turret
    d.ellipse([vx - 52 * s, vy - 96 * s, vx + 52 * s, vy - 52 * s], fill=(70, 76, 90))
    d.ellipse([vx - 40 * s, vy - 104 * s, vx + 40 * s, vy - 70 * s], fill=(110, 118, 136))
    d.rectangle([vx - 40 * s, vy - 90 * s, vx + 40 * s, vy - 80 * s], fill=(255, 70, 60))
    # angry determined eyes on the top plate, glaring right
    for ex in (-58, 6):
        d.ellipse([(vx + ex * s), vy - 52 * s, vx + (ex + 44) * s, vy - 8 * s], fill=(255, 255, 255))
        d.ellipse([vx + (ex + 24) * s, vy - 42 * s, vx + (ex + 42) * s, vy - 16 * s], fill=(30, 30, 38))
    d.line([vx - 62 * s, vy - 66 * s, vx - 8 * s, vy - 48 * s], fill=(30, 30, 38), width=int(11 * s))
    d.line([vx + 54 * s, vy - 66 * s, vx + 2 * s, vy - 48 * s], fill=(30, 30, 38), width=int(11 * s))
    # gritted vent "mouth"
    for k in range(5):
        x = vx + (58 + k * 15) * s
        d.line([x, vy + 52 * s, x, vy + 68 * s], fill=(40, 44, 54), width=int(6 * s))
    # cowboy hat perched on the turret, tilted
    hx, hy = vx - 6 * s, vy - 118 * s
    d.ellipse([hx - 118 * s, hy - 20 * s, hx + 118 * s, hy + 26 * s], fill=(150, 98, 52))
    d.ellipse([hx - 118 * s, hy - 26 * s, hx + 118 * s, hy + 18 * s], fill=(176, 120, 66))
    d.pieslice([hx - 64 * s, hy - 96 * s, hx + 64 * s, hy + 30 * s], start=180, end=360,
               fill=(176, 120, 66))
    d.rectangle([hx - 64 * s, hy - 34 * s, hx + 64 * s, hy - 12 * s], fill=(96, 58, 32))
    d.ellipse([hx - 12 * s, hy - 32 * s, hx + 12 * s, hy - 14 * s], fill=(250, 200, 60))
    # sheriff star badge on the shell
    bx, by = vx - 108 * s, vy + 18 * s
    star = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        r = (26 if k % 2 == 0 else 11) * s
        star.append((bx + r * math.cos(a), by + r * math.sin(a)))
    d.polygon(star, fill=(255, 205, 64), outline=(190, 140, 30))

    # ================= THE SOCK (right, standing its ground) =================
    # upright sock: leg tube, heel bump, toe pointing left at the vacuum
    sock = [(700, 560), (786, 560), (786, 770), (812, 812), (800, 862),
            (740, 878), (648, 878), (612, 862), (612, 826), (668, 800),
            (700, 770)]
    d.polygon([(x * s, y * s) for x, y in sock], fill=(66, 130, 200),
              outline=(38, 84, 140))
    # cuff stripes
    d.rectangle([700 * s, 560 * s, 786 * s, 596 * s], fill=(240, 240, 245))
    d.rectangle([700 * s, 574 * s, 786 * s, 586 * s], fill=(220, 60, 60))
    # heel + toe patches
    d.pieslice([752 * s, 768 * s, 828 * s, 858 * s], start=270, end=90, fill=(240, 240, 245))
    d.pieslice([596 * s, 806 * s, 676 * s, 890 * s], start=90, end=270, fill=(240, 240, 245))
    # defiant face: half-lidded eyes looking left, flat unimpressed mouth
    for ex in (716, 750):
        d.ellipse([ex * s, 640 * s, (ex + 26) * s, 668 * s], fill=(255, 255, 255))
        d.ellipse([(ex + 2) * s, 648 * s, (ex + 16) * s, 664 * s], fill=(30, 30, 38))
        d.rectangle([ex * s, 638 * s, (ex + 26) * s, 650 * s], fill=(66, 130, 200))
    d.line([714 * s, 636 * s, 742 * s, 644 * s], fill=(30, 30, 38), width=int(8 * s))
    d.line([778 * s, 636 * s, 750 * s, 644 * s], fill=(30, 30, 38), width=int(8 * s))
    d.line([726 * s, 700 * s, 766 * s, 700 * s], fill=(30, 30, 38), width=int(8 * s))
    # arms crossed in defiance
    d.line([700 * s, 726 * s, 792 * s, 762 * s], fill=(38, 84, 140), width=int(20 * s))
    d.line([792 * s, 726 * s, 700 * s, 762 * s], fill=(50, 104, 168), width=int(20 * s))
    for (px, py) in [(700, 726), (792, 726), (700, 762), (792, 762)]:
        d.ellipse([(px - 14) * s, (py - 14) * s, (px + 14) * s, (py + 14) * s],
                  fill=(240, 240, 245), outline=(38, 84, 140))
    # red bandana tied at the cuff, knot trailing
    d.polygon([(700 * s, 606 * s), (786 * s, 606 * s), (743 * s, 648 * s)], fill=(220, 60, 60))
    d.polygon([(786 * s, 606 * s), (836 * s, 640 * s), (800 * s, 668 * s), (772 * s, 626 * s)],
              fill=(196, 46, 46))
    # sweat drop of bravado + stubborn stink curls
    d.polygon([(806 * s, 612 * s), (820 * s, 640 * s), (792 * s, 640 * s)], fill=(120, 200, 245))
    d.ellipse([792 * s, 630 * s, 820 * s, 654 * s], fill=(120, 200, 245))
    for (cx, cy) in [(724, 520), (764, 500)]:
        d.arc([(cx - 18) * s, (cy - 26) * s, (cx + 18) * s, (cy + 26) * s],
              start=300, end=140, fill=(120, 160, 90, 200), width=int(6 * s))

    # --- tumbleweed of lint rolling between them ---
    tx, ty = 512 * s, 872 * s
    for k in range(14):
        a = k / 14 * 2 * math.pi
        r1, r2 = 12 * s, (34 + (k % 3) * 8) * s
        d.line([tx + r1 * math.cos(a), ty + r1 * math.sin(a) * 0.8,
                tx + r2 * math.cos(a + 0.5), ty + r2 * math.sin(a + 0.5) * 0.8],
               fill=(196, 168, 120), width=int(5 * s))
    d.ellipse([tx - 16 * s, ty - 13 * s, tx + 16 * s, ty + 13 * s], outline=(170, 140, 96),
              width=int(5 * s))
    # motion dashes behind the tumbleweed
    for k in range(3):
        y = (848 + k * 22) * s
        d.line([428 * s, y, 466 * s, y], fill=(150, 110, 80, 160), width=int(6 * s))

    # --- tension marks: radiating lines over the gap ---
    for k in range(5):
        a = math.radians(200 + k * 35)
        cx, cy = 512 * s, 700 * s
        d.line([cx + 60 * s * math.cos(a), cy + 60 * s * math.sin(a),
                cx + 92 * s * math.cos(a), cy + 92 * s * math.sin(a)],
               fill=(200, 60, 50), width=int(8 * s))

    img = img.resize((W, H), Image.LANCZOS)
    out = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
        img.save(out)
    except OSError:
        img.save("entry.png")


if __name__ == "__main__":
    main()
