#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page (original shapes + text)."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
NAVY = (13, 27, 52)
PAPER = (247, 243, 233)
INK = (24, 24, 28)
RED = (178, 34, 44)
GOLD = (214, 154, 32)
TEAL = (0, 105, 110)
BLUE = (35, 82, 160)
PURPLE = (92, 58, 140)
GREEN = (38, 110, 66)
ORANGE = (204, 92, 24)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# Masthead
d.rectangle([0, 0, W, 158], fill=NAVY)
d.rectangle([0, 158, W, 166], fill=GOLD)
d.text((512, 18), "THE WORLD IN ONE DAY", font=font(SERIF_B, 58),
       fill=(255, 255, 255), anchor="ma")
d.text((512, 88), "SUNDAY  •  6 DECEMBER 2026", font=font(SANS_B, 40),
       fill=(255, 214, 120), anchor="ma")

panels = [
    (RED, "GULF  —  HORMUZ & RIYADH", "Five tankers ablaze",
     "Iran says five oil tankers exploded and burned in the Strait of "
     "Hormuz. Saudi-led forces vow a “decisive response” after a Houthi "
     "missile toward Riyadh was intercepted."),
    (BLUE, "ISRAEL  —  SUNDAY DEADLINE", "Eisenkot's last day",
     "Gadi Eisenkot absorbs Bennett's six breakaway lawmakers; his Yashar "
     "party reaches 27 seats, level with Likud. He must tell the president "
     "today whether he can form a government."),
    (PURPLE, "UKRAINE  —  MI6 IN DOHA", "600,000 Russians dead",
     "MI6 chief Blaise Metreweli says over 600,000 Russian troops have "
     "died in Ukraine, among 1.6 million casualties — about 50,000 dead "
     "or wounded every month."),
    (ORANGE, "PAKISTAN  —  REKO DIQ MINE", "8 hostages killed",
     "Militants seized a copper-gold mine camp in Balochistan. Eight "
     "hostages died, including an Australian and two South Africans; "
     "1,000+ workers were evacuated."),
    (TEAL, "CHINA  —  FUJIAN TUNNEL", "Truck fire kills 26",
     "A semi-trailer burned in the Jikeng expressway tunnel near Ningde, "
     "trapping vehicles behind it. It was the world's deadliest road-"
     "tunnel fire in years; the driver was detained."),
    (GREEN, "WASHINGTON  —  REAGAN LIBRARY", "Trump defends war",
     "After midterm losses, Trump defended the Iran war and tariffs: "
     "“I was right.” UN envoy Mike Waltz becomes White House press "
     "secretary on 1 January."),
]


def icon_tanker(x, y, c):
    d.polygon([(x, y + 62), (x + 108, y + 62), (x + 92, y + 84), (x + 16, y + 84)], fill=c)
    d.rectangle([x + 18, y + 48, x + 76, y + 62], fill=INK)
    d.rectangle([x + 80, y + 34, x + 94, y + 62], fill=INK)
    for fx in (30, 52, 74):
        d.polygon([(x + fx, y + 6), (x + fx + 12, y + 34), (x + fx - 10, y + 34)], fill=ORANGE)
        d.polygon([(x + fx, y + 18), (x + fx + 7, y + 34), (x + fx - 6, y + 34)], fill=GOLD)
    d.line([x, y + 96, x + 108, y + 96], fill=BLUE, width=5)


def icon_columns(x, y, c):
    d.polygon([(x, y + 26), (x + 54, y), (x + 108, y + 26)], fill=c)
    for i in range(5):
        cx = x + 10 + i * 22
        d.rectangle([cx, y + 34, cx + 10, y + 82], fill=c)
    d.rectangle([x, y + 88, x + 108, y + 98], fill=INK)


def icon_helmet(x, y, c):
    d.pieslice([x + 8, y + 8, x + 100, y + 92], 180, 360, fill=c)
    d.rectangle([x, y + 50, x + 108, y + 62], fill=c)
    d.rectangle([x + 44, y + 62, x + 64, y + 92], fill=INK)
    d.line([x + 20, y + 92, x + 88, y + 92], fill=RED, width=5)


def icon_mine(x, y, c):
    d.polygon([(x, y + 98), (x + 40, y + 30), (x + 66, y + 58), (x + 86, y + 22),
               (x + 108, y + 98)], fill=c)
    d.polygon([(x + 38, y + 98), (x + 54, y + 62), (x + 70, y + 98)], fill=INK)
    d.ellipse([x + 78, y + 6, x + 98, y + 26], fill=GOLD)


def icon_tunnel(x, y, c):
    d.rounded_rectangle([x + 4, y + 8, x + 104, y + 98], radius=46, fill=INK)
    d.rounded_rectangle([x + 20, y + 26, x + 88, y + 98], radius=32, fill=(70, 70, 78))
    d.polygon([(x + 54, y + 34), (x + 72, y + 72), (x + 36, y + 72)], fill=ORANGE)
    d.polygon([(x + 54, y + 50), (x + 64, y + 72), (x + 44, y + 72)], fill=GOLD)
    d.rectangle([x + 30, y + 76, x + 78, y + 90], fill=c)


def icon_podium(x, y, c):
    d.rectangle([x + 34, y + 52, x + 74, y + 98], fill=c)
    d.rectangle([x + 24, y + 42, x + 84, y + 54], fill=INK)
    d.ellipse([x + 40, y + 4, x + 68, y + 32], fill=(232, 184, 150))
    d.rectangle([x + 36, y + 30, x + 72, y + 44], fill=NAVY)
    d.rectangle([x + 50, y + 30, x + 58, y + 44], fill=RED)
    for i in range(3):
        sx = x + 6 + i * 12
        d.line([sx, y + 98, sx, y + 66], fill=BLUE, width=4)


icons = [icon_tanker, icon_columns, icon_helmet, icon_mine, icon_tunnel, icon_podium]

top = 174
panel_h = 236
gap = 10
for idx, (color, label, headline, body) in enumerate(panels):
    col = idx % 2
    row = idx // 2
    x0 = 16 + col * 500
    y0 = top + row * (panel_h + gap)
    x1, y1 = x0 + 492, y0 + panel_h
    d.rounded_rectangle([x0, y0, x1, y1], radius=14, fill=(255, 255, 255),
                        outline=(205, 198, 180), width=2)
    d.rounded_rectangle([x0, y0, x1, y0 + 38], radius=14, fill=color)
    d.rectangle([x0, y0 + 24, x1, y0 + 38], fill=color)
    d.text((x0 + 16, y0 + 7), label, font=font(SANS_B, 21),
           fill=(255, 255, 255))
    icons[idx](x0 + 16, y0 + 66, color)
    d.text((x0 + 138, y0 + 48), headline, font=font(SERIF_B, 27), fill=INK)
    lines = textwrap.wrap(body, width=33)
    ty = y0 + 88
    for line in lines[:6]:
        d.text((x0 + 138, ty), line, font=font(SANS, 20), fill=(52, 52, 58))
        ty += 23

# Footer ticker
fy = top + 3 * (panel_h + gap) + 2
d.rectangle([0, fy, W, H], fill=NAVY)
d.text((512, fy + 8), "ALSO TODAY", font=font(SANS_B, 20),
       fill=(255, 214, 120), anchor="ma")
ticker = ("Fort Hood shooter Nidal Hasan executed by firing squad  •  "
          "Gaza tent camps flood again  •  US admiral calls China's "
          "satellite-fired missile test “brazen”  •  London corgis in "
          "Christmas jumpers honour Queen Elizabeth II")
ty = fy + 36
for line in textwrap.wrap(ticker, width=86):
    d.text((512, ty), line, font=font(SANS, 19), fill=(255, 255, 255), anchor="ma")
    ty += 23

img.save("entry.png", optimize=True)
print("entry.png written")
