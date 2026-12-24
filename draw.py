"""Render entry.png locally (Pillow). Not used by the grading sandbox."""

import math
import random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2  # supersample, final 600x800
W, H = 600 * S, 800 * S
img = Image.new("RGB", (W, H), (24, 22, 68))
d = ImageDraw.Draw(img, "RGBA")
random.seed(27)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def P(x, y):
    return (x * S, y * S)


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def font(size, path=BOLD):
    return ImageFont.truetype(path, int(size * S))


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


# ---------- sky ----------
for y in range(680):
    t = y / 680
    col = lerp((18, 16, 66), (86, 52, 120), t) if t < 0.6 else lerp((86, 52, 120), (238, 128, 92), (t - 0.6) / 0.4)
    d.line([(0, y * S), (W, y * S)], fill=col, width=S)

for _ in range(130):
    x, y = random.uniform(8, 592), random.uniform(8, 430)
    r = random.uniform(0.8, 2.2)
    a = random.randint(90, 230)
    d.ellipse(box(x - r, y - r, x + r, y + r), fill=(255, 246, 205, a))


def star(cx, cy, r, fill):
    pts = []
    for i in range(8):
        ang = math.pi / 4 * i - math.pi / 2
        rad = r if i % 2 == 0 else r * 0.32
        pts.append(P(cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=fill)


for cx, cy, r in [(52, 70, 9), (150, 42, 7), (520, 52, 8), (565, 150, 6), (36, 205, 6), (210, 88, 5)]:
    star(cx, cy, r, (255, 224, 130, 235))

# crescent moon, top left
d.ellipse(box(38, 96, 118, 176), fill=(255, 226, 140))
d.ellipse(box(66, 84, 138, 164), fill=(34, 28, 82))
# little ringed planet, left
d.ellipse(box(96, 196, 140, 240), fill=(96, 205, 196))
d.arc(box(78, 208, 158, 232), 15, 345, fill=(255, 196, 110), width=5 * S)
d.ellipse(box(108, 208, 126, 220), fill=(70, 170, 180))

# soft clouds
for cx, cy, sc in [(120, 300, 1.0), (492, 268, 0.85), (70, 420, 0.7), (540, 430, 0.7)]:
    for dx, dy, r in [(-38, 6, 24), (0, -6, 32), (38, 6, 24), (0, 10, 30)]:
        d.ellipse(box(cx + (dx - r) * sc, cy + (dy - r * 0.55) * sc,
                      cx + (dx + r) * sc, cy + (dy + r * 0.55) * sc),
                  fill=(120, 92, 168, 105))

# ---------- pavement ----------
d.rectangle(box(0, 668, 600, 800), fill=(52, 48, 92))
d.rectangle(box(0, 668, 600, 684), fill=(255, 196, 110))
for i, y in enumerate([700, 730, 764]):
    d.line([P(0, y), P(600, y)], fill=(36, 34, 72), width=3 * S)
for x in range(-2, 9):
    d.line([P(300 + x * 46, 684), P(300 + x * 92, 800)], fill=(36, 34, 72), width=3 * S)
# warm light pool + puddle reflection
d.ellipse(box(120, 682, 480, 742), fill=(255, 190, 96, 70))
d.ellipse(box(196, 748, 404, 782), fill=(110, 190, 220, 90))
d.ellipse(box(236, 756, 364, 772), fill=(255, 170, 110, 110))

# ---------- steam (behind chopsticks, above bowl) ----------
steam_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ds = ImageDraw.Draw(steam_layer)


def steam(cx, top, hgt, phase):
    # soft overlapping puffs, fading and widening as they rise; blurred below
    for i in range(30):
        t = i / 29
        x = cx + 17 * math.sin(phase + (1 - t) * 4.6) * (0.4 + (1 - t))
        y = top + hgt * t
        r = 8 + 12 * (1 - t)
        a = int(30 + 90 * t)
        ds.ellipse(box(x - r, y - r * 0.78, x + r, y + r * 0.78),
                   fill=(255, 246, 228, a))


steam(128, 150, 128, 0.4)
steam(196, 118, 150, 2.4)
steam(486, 168, 110, 4.0)
img = Image.alpha_composite(
    img.convert("RGBA"), steam_layer.filter(ImageFilter.GaussianBlur(7 * S))
).convert("RGB")
d = ImageDraw.Draw(img, "RGBA")

# ---------- lifted noodles + chopsticks ----------
# noodle strands hanging from chopstick tips to the broth
for k in range(9):
    x0 = 338 + k * 9
    pts = []
    for i in range(31):
        t = i / 30
        x = x0 + 13 * math.sin(t * 5.2 + k * 0.9) - 26 * t
        y = 176 + 138 * t
        pts.append(P(x, y))
    d.line(pts, fill=(244, 178, 66), width=6 * S, joint="curve")
    d.line(pts, fill=(255, 214, 110), width=3 * S, joint="curve")
# noodle bundle at the tips
for k in range(5):
    d.arc(box(330 + k * 8, 150 + k * 4, 398 + k * 6, 196 + k * 4), 0, 360,
          fill=(255, 205, 92), width=5 * S)

# chopsticks (tapered)
for (tx, ty, bx, by) in [(470, 58, 356, 190), (528, 96, 396, 196)]:
    ang = math.atan2(by - ty, bx - tx)
    px, py = math.cos(ang + math.pi / 2), math.sin(ang + math.pi / 2)
    d.polygon([P(tx + px * 7, ty + py * 7), P(tx - px * 7, ty - py * 7),
               P(bx - px * 2.5, by - py * 2.5), P(bx + px * 2.5, by + py * 2.5)],
              fill=(122, 66, 34))
    d.line([P(tx, ty), P(bx, by)], fill=(168, 98, 52), width=3 * S)
    # gold band near the top
    gx, gy = tx + (bx - tx) * 0.16, ty + (by - ty) * 0.16
    d.line([P(gx + px * 7, gy + py * 7), P(gx - px * 7, gy - py * 7)],
           fill=(255, 196, 80), width=7 * S)

# ---------- the bowl building ----------
# body: wide curved sides (cubic beziers) down to a flat base for the foot
def bez(p0, p1, p2, p3, n=36):
    pts = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        x = u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0]
        y = u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1]
        pts.append(P(x, y))
    return pts


left_side = bez((70, 322), (76, 505), (148, 632), (218, 654))
right_side = bez((382, 654), (452, 632), (524, 505), (530, 322))
bowl_pts = left_side + right_side
d.polygon(bowl_pts, fill=(232, 76, 62))
# shading gradient, clipped to the bowl silhouette via a mask
shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(shade)
for i in range(60):
    t = i / 59
    y = 400 + 245 * t
    sd.line([(0, y * S), (W, y * S)], fill=lerp((238, 92, 70), (168, 40, 52), t) + (255,), width=6 * S)
# soft highlight down the left flank
sd.ellipse(box(96, 380, 210, 620), fill=(255, 150, 110, 70))
mask = Image.new("L", (W, H), 0)
ImageDraw.Draw(mask).polygon(bowl_pts, fill=255)
img.paste(Image.alpha_composite(img.convert("RGBA"), shade).convert("RGB"), (0, 0), mask)
d = ImageDraw.Draw(img, "RGBA")
d.line(bowl_pts + [bowl_pts[0]], fill=(120, 30, 44), width=5 * S, joint="curve")

# foot of the bowl
d.polygon([P(196, 636), P(404, 636), P(428, 676), P(172, 676)], fill=(38, 110, 122))
d.rectangle(box(172, 664, 428, 680), fill=(255, 196, 80))
d.line([P(196, 636), P(404, 636)], fill=(20, 70, 84), width=4 * S)

# decorative wave scallops + circuit stars on the bowl
for row, (yy, rr, col) in enumerate([(452, 26, (255, 214, 140, 190)), (612, 22, (120, 225, 210, 170))]):
    for cx in range(122, 500, 52):
        if row == 1 and not (170 < cx < 430):
            continue
        d.arc(box(cx - rr, yy - rr * 0.62, cx + rr, yy + rr * 0.62), 180, 360, fill=col, width=4 * S)
for cx, cy in [(118, 500), (482, 500), (150, 596), (450, 596)]:
    star(cx, cy, 10, (255, 226, 140, 220))

# rim + broth
d.ellipse(box(56, 262, 544, 382), fill=(38, 110, 122))
d.ellipse(box(56, 262, 544, 382), outline=(20, 70, 84), width=5 * S)
d.ellipse(box(76, 276, 524, 368), fill=(255, 240, 205))
d.ellipse(box(90, 284, 510, 360), fill=(250, 178, 72))
d.ellipse(box(112, 292, 488, 352), fill=(252, 196, 92))

# noodle swirls on the broth
for cx, cy, r in [(170, 318, 44), (262, 330, 52), (392, 322, 46), (466, 316, 30)]:
    for k in range(3):
        d.arc(box(cx - r + k * 9, cy - r * 0.42 + k * 4, cx + r - k * 9, cy + r * 0.42 - k * 4),
              10, 350, fill=(255, 222, 130), width=5 * S)

# toppings: egg halves, narutomaki, greens, chilli
def egg(cx, cy):
    d.ellipse(box(cx - 34, cy - 20, cx + 34, cy + 20), fill=(255, 250, 238))
    d.ellipse(box(cx - 34, cy - 20, cx + 34, cy + 20), outline=(226, 190, 150), width=3 * S)
    d.ellipse(box(cx - 15, cy - 13, cx + 15, cy + 13), fill=(255, 158, 44))
    d.ellipse(box(cx - 8, cy - 9, cx + 3, cy + 1), fill=(255, 196, 92))


egg(150, 306)
egg(452, 332)


def naruto(cx, cy, r):
    d.ellipse(box(cx - r, cy - r * 0.72, cx + r, cy + r * 0.72), fill=(255, 250, 244))
    d.ellipse(box(cx - r, cy - r * 0.72, cx + r, cy + r * 0.72), outline=(232, 150, 170), width=3 * S)
    pts = []
    for i in range(41):
        t = i / 40
        ang = t * 4.4 * math.pi
        rad = r * 0.72 * t
        pts.append(P(cx + rad * math.cos(ang), cy + rad * 0.72 * math.sin(ang)))
    d.line(pts, fill=(244, 114, 152), width=5 * S, joint="curve")


naruto(330, 338, 26)
for cx, cy in [(214, 300), (238, 312), (404, 302), (428, 314), (300, 306)]:
    d.ellipse(box(cx - 11, cy - 8, cx + 11, cy + 8), fill=(64, 178, 96))
    d.ellipse(box(cx - 5, cy - 4, cx + 5, cy + 4), fill=(196, 240, 180))
for cx, cy in [(186, 334), (372, 344), (478, 306)]:
    d.ellipse(box(cx - 9, cy - 6, cx + 9, cy + 6), fill=(220, 48, 48))
    d.ellipse(box(cx - 4, cy - 3, cx + 4, cy + 3), fill=(255, 214, 170))

# ---------- sign ----------
d.rounded_rectangle(box(104, 378, 496, 452), radius=18 * S, fill=(24, 34, 84))
d.rounded_rectangle(box(104, 378, 496, 452), radius=18 * S, outline=(255, 196, 80), width=5 * S)
d.rounded_rectangle(box(116, 388, 484, 442), radius=12 * S, outline=(120, 225, 210), width=2 * S)
name = "NOODLE NEBULA"
f = font(43, SERIF)
tw = d.textlength(name, font=f) / S
while tw > 348:
    f = font(43 * 348 / tw, SERIF)
    tw = d.textlength(name, font=f) / S
d.text(P(300, 416), name, font=f, fill=(255, 240, 205), anchor="mm")
star(121, 415, 7, (255, 196, 80))
star(479, 415, 7, (255, 196, 80))
# sign bulbs
for cx in range(128, 480, 32):
    d.ellipse(box(cx - 4, 374, cx + 4, 382), fill=(255, 214, 110))
    d.ellipse(box(cx - 4, 448, cx + 4, 456), fill=(255, 214, 110))

# ---------- lanterns hanging from the rim ----------
def lantern(cx, cy, col):
    d.line([P(cx, cy - 58), P(cx, cy - 26)], fill=(40, 30, 60), width=3 * S)
    d.ellipse(box(cx - 27, cy - 28, cx + 27, cy + 28), fill=col)
    for k in (-16, -8, 0, 8, 16):
        d.arc(box(cx + k - 12, cy - 28, cx + k + 12, cy + 28), 90, 270,
              fill=(0, 0, 0, 70), width=2 * S)
    d.rectangle(box(cx - 11, cy - 34, cx + 11, cy - 26), fill=(255, 196, 80))
    d.rectangle(box(cx - 11, cy + 26, cx + 11, cy + 34), fill=(255, 196, 80))
    d.line([P(cx, cy + 34), P(cx, cy + 52)], fill=(255, 196, 80), width=4 * S)
    d.ellipse(box(cx - 13, cy - 16, cx + 2, cy + 8), fill=(255, 255, 255, 90))


lantern(76, 452, (244, 92, 72))
lantern(524, 452, (255, 176, 66))

# ---------- windows ----------
def round_window(cx, cy, r):
    d.ellipse(box(cx - r - 7, cy - r - 7, cx + r + 7, cy + r + 7), fill=(255, 196, 80))
    d.ellipse(box(cx - r, cy - r, cx + r, cy + r), fill=(255, 214, 130))
    d.ellipse(box(cx - r, cy - r, cx + r, cy + r), outline=(146, 84, 30), width=4 * S)


# left: shelves of little bowls
round_window(158, 532, 44)
d.line([P(122, 540), P(194, 540)], fill=(146, 84, 30), width=5 * S)
for cx, cy, col in [(140, 528, (38, 140, 150)), (176, 528, (232, 76, 62)), (158, 562, (96, 90, 190))]:
    d.pieslice(box(cx - 17, cy - 14, cx + 17, cy + 14), 0, 180, fill=col)
    d.ellipse(box(cx - 17, cy - 6, cx + 17, cy + 4), fill=(255, 222, 130))
d.line([P(158, 488), P(158, 576)], fill=(146, 84, 30), width=4 * S)

# right: robot chef (the AI) waving
round_window(442, 532, 44)
d.rounded_rectangle(box(418, 512, 466, 560), radius=14 * S, fill=(240, 246, 252))
d.rounded_rectangle(box(418, 512, 466, 560), radius=14 * S, outline=(90, 110, 150), width=3 * S)
d.line([P(442, 512), P(442, 496)], fill=(90, 110, 150), width=4 * S)
d.ellipse(box(436, 486, 448, 498), fill=(244, 92, 72))
# chef hat
d.ellipse(box(420, 496, 464, 520), fill=(255, 255, 255))
d.rectangle(box(426, 510, 458, 520), fill=(255, 255, 255))
d.ellipse(box(428, 528, 438, 540), fill=(24, 34, 84))
d.ellipse(box(446, 528, 456, 540), fill=(24, 34, 84))
d.arc(box(432, 536, 452, 552), 15, 165, fill=(24, 34, 84), width=3 * S)
d.ellipse(box(420, 540, 430, 548), fill=(255, 170, 170))
d.ellipse(box(454, 540, 464, 548), fill=(255, 170, 170))
# waving arm
d.line([P(464, 544), P(482, 522)], fill=(240, 246, 252), width=9 * S)
d.ellipse(box(476, 512, 490, 526), fill=(240, 246, 252))

# ---------- door with number 27 ----------
# arched frame
d.rounded_rectangle(box(248, 492, 352, 678), radius=48 * S, fill=(255, 196, 80))
d.rounded_rectangle(box(258, 502, 342, 678), radius=42 * S, fill=(22, 96, 112))
d.rounded_rectangle(box(258, 502, 342, 678), radius=42 * S, outline=(14, 60, 74), width=4 * S)
# door panels + round porthole
d.ellipse(box(282, 522, 318, 558), fill=(255, 214, 130))
d.ellipse(box(282, 522, 318, 558), outline=(255, 196, 80), width=4 * S)
d.line([P(300, 522), P(300, 558)], fill=(146, 84, 30), width=3 * S)
d.line([P(282, 540), P(318, 540)], fill=(146, 84, 30), width=3 * S)
d.rounded_rectangle(box(272, 576, 328, 640), radius=10 * S, outline=(120, 225, 210), width=3 * S)
star(300, 608, 13, (255, 214, 110))
d.ellipse(box(326, 592, 338, 604), fill=(255, 196, 80))
# number plaque above the door, overlapping the sign's lower edge
d.ellipse(box(268, 452, 332, 516), fill=(255, 240, 205))
d.ellipse(box(268, 452, 332, 516), outline=(232, 76, 62), width=5 * S)
d.text(P(300, 486), "27", font=font(40), fill=(24, 34, 84), anchor="mm")
# step
d.polygon([P(238, 678), P(362, 678), P(380, 696), P(220, 696)], fill=(255, 214, 150))
d.line([P(220, 696), P(380, 696)], fill=(200, 150, 90), width=4 * S)

# ---------- foreground props ----------
# A-frame menu board, left
d.polygon([P(66, 700), P(128, 700), P(138, 776), P(56, 776)], fill=(38, 44, 96))
d.polygon([P(66, 700), P(128, 700), P(138, 776), P(56, 776)], outline=(255, 196, 80), width=4 * S)
d.pieslice(box(74, 712, 120, 742), 0, 180, fill=(232, 76, 62))
d.ellipse(box(74, 720, 120, 734), fill=(255, 222, 130))
for yy, ww in [(748, 34), (760, 26)]:
    d.line([P(97 - ww / 2, yy), P(97 + ww / 2, yy)], fill=(255, 240, 205), width=4 * S)

# crate of eggs, right
d.polygon([P(462, 716), P(544, 716), P(536, 772), P(470, 772)], fill=(150, 96, 54))
for yy in (734, 752):
    d.line([P(466, yy), P(540, yy)], fill=(110, 66, 34), width=4 * S)
for cx in (486, 510, 528):
    d.ellipse(box(cx - 13, 694, cx + 13, 722), fill=(255, 246, 228))
    d.ellipse(box(cx - 13, 694, cx + 13, 722), outline=(226, 190, 150), width=2 * S)

# spring-onion pots flanking the door
for cx in (206, 394):
    d.polygon([P(cx - 20, 650), P(cx + 20, 650), P(cx + 15, 684), P(cx - 15, 684)], fill=(38, 140, 150))
    d.rectangle(box(cx - 22, 644, cx + 22, 654), fill=(255, 196, 80))
    for dx, lean in [(-10, -14), (0, 0), (10, 14)]:
        d.line([P(cx + dx, 646), P(cx + dx + lean, 606)], fill=(64, 178, 96), width=6 * S)
        d.ellipse(box(cx + dx + lean - 5, 598, cx + dx + lean + 5, 612), fill=(120, 220, 140))

# tiny robot cat on the pavement
d.ellipse(box(150, 716, 196, 756), fill=(240, 246, 252))
d.polygon([P(156, 722), P(162, 702), P(172, 718)], fill=(240, 246, 252))
d.polygon([P(190, 722), P(184, 702), P(174, 718)], fill=(240, 246, 252))
d.ellipse(box(162, 728, 170, 738), fill=(24, 34, 84))
d.ellipse(box(178, 728, 186, 738), fill=(24, 34, 84))
d.arc(box(168, 734, 180, 746), 15, 165, fill=(24, 34, 84), width=2 * S)
d.arc(box(192, 730, 224, 762), 300, 80, fill=(240, 246, 252), width=7 * S)
# its mini noodle bowl
d.pieslice(box(158, 748, 190, 772), 0, 180, fill=(232, 76, 62))
d.ellipse(box(158, 754, 190, 764), fill=(255, 222, 130))

img = img.resize((600, 800), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
