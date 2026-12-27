"""Draw a flour-dusted kitchen robot proudly holding a lopsided loaf.

Pure Pillow, fully deterministic: same pixels on every run, no network,
no assets. The joke is scale and pride -- a tiny earnest robot, a loaf
nearly as big as it is, leaning like it is trying to escape.
"""

from pathlib import Path

from PIL import Image, ImageDraw

W = H = 1024
WALL = (246, 231, 205)
FLOOR = (196, 141, 96)
STEEL = (168, 182, 196)
STEEL_DARK = (110, 126, 142)
CREAM = (250, 244, 230)
CRUST = (176, 106, 44)
CRUST_LIGHT = (219, 160, 84)
FLOUR = (255, 252, 245)
INK = (52, 44, 40)


def kitchen(draw: ImageDraw.ImageDraw) -> None:
    """Warm wall, wooden floor, a window and hanging utensils."""
    draw.rectangle([0, 0, W, 760], fill=WALL)
    draw.rectangle([0, 760, W, H], fill=FLOOR)
    for x in range(0, W, 128):
        draw.line([x, 760, x - 60, H], fill=(172, 118, 76), width=5)
    # window with morning light
    draw.rounded_rectangle([70, 80, 330, 380], 18, fill=(196, 226, 240), outline=INK, width=8)
    draw.line([200, 80, 200, 380], fill=INK, width=6)
    draw.line([70, 230, 330, 230], fill=INK, width=6)
    draw.ellipse([245, 110, 305, 170], fill=(255, 214, 90))
    # shelf with jars
    draw.rectangle([660, 250, 970, 268], fill=(150, 104, 64))
    for i, colour in enumerate([(214, 120, 90), (120, 170, 130), (230, 190, 100)]):
        x = 690 + i * 95
        draw.rounded_rectangle([x, 180, x + 64, 250], 10, fill=colour, outline=INK, width=5)
        draw.rectangle([x + 8, 166, x + 56, 182], fill=STEEL_DARK)


def oven(draw: ImageDraw.ImageDraw) -> None:
    """The oven behind the robot, door ajar, warm glow inside."""
    draw.rounded_rectangle([640, 470, 980, 900], 24, fill=STEEL, outline=INK, width=8)
    draw.rounded_rectangle([675, 560, 945, 800], 16, fill=(70, 48, 40), outline=INK, width=6)
    draw.rounded_rectangle([700, 600, 920, 770], 12, fill=(255, 150, 60))
    for i in range(4):
        cx = 715 + i * 62
        draw.ellipse([cx, 500, cx + 34, 534], fill=CREAM, outline=INK, width=5)
    draw.rectangle([675, 820, 945, 845], fill=STEEL_DARK)


def loaf(draw: ImageDraw.ImageDraw) -> None:
    """A heroically lopsided sourdough, held high."""
    # main mass leaning right, one end sagging
    draw.ellipse([300, 250, 700, 470], fill=CRUST, outline=INK, width=8)
    draw.ellipse([560, 300, 760, 500], fill=CRUST, outline=INK, width=8)
    draw.ellipse([340, 275, 660, 420], fill=CRUST_LIGHT)
    # scoring slashes
    for i in range(3):
        x = 400 + i * 95
        draw.arc([x, 300, x + 90, 400], start=200, end=340, fill=(120, 66, 26), width=10)
    # a bubble escaping the sagging end
    draw.ellipse([725, 330, 775, 380], fill=CRUST_LIGHT, outline=INK, width=6)


def robot(draw: ImageDraw.ImageDraw) -> None:
    """Tiny earnest robot: round head, big eyes, arms up under the loaf."""
    # legs and feet
    draw.rectangle([440, 800, 480, 900], fill=STEEL_DARK)
    draw.rectangle([545, 800, 585, 900], fill=STEEL_DARK)
    draw.ellipse([415, 890, 505, 930], fill=INK)
    draw.ellipse([520, 890, 610, 930], fill=INK)
    # body
    draw.rounded_rectangle([405, 610, 620, 830], 60, fill=STEEL, outline=INK, width=8)
    draw.rounded_rectangle([455, 665, 570, 760], 20, fill=CREAM, outline=INK, width=5)
    draw.ellipse([492, 690, 532, 730], fill=(230, 90, 80), outline=INK, width=4)
    # arms raised, straining under the loaf
    draw.line([420, 650, 360, 470], fill=STEEL_DARK, width=34)
    draw.line([605, 650, 665, 480], fill=STEEL_DARK, width=34)
    draw.ellipse([330, 435, 390, 495], fill=STEEL, outline=INK, width=6)
    draw.ellipse([635, 445, 695, 505], fill=STEEL, outline=INK, width=6)
    # head
    draw.rounded_rectangle([395, 420, 630, 640], 70, fill=STEEL, outline=INK, width=8)
    draw.line([512, 420, 512, 370], fill=STEEL_DARK, width=10)
    draw.ellipse([492, 335, 532, 375], fill=(255, 200, 70), outline=INK, width=5)
    # face screen: proud, flour-smudged
    draw.rounded_rectangle([425, 455, 600, 585], 45, fill=(40, 48, 58))
    draw.ellipse([460, 495, 500, 545], fill=(140, 230, 255))
    draw.ellipse([525, 495, 565, 545], fill=(140, 230, 255))
    draw.arc([480, 520, 550, 580], start=15, end=165, fill=(140, 230, 255), width=8)
    draw.ellipse([435, 545, 475, 570], fill=(245, 150, 140))
    draw.ellipse([552, 545, 592, 570], fill=(245, 150, 140))


def flour_storm(draw: ImageDraw.ImageDraw) -> None:
    """Flour dusting -- on the robot, not swallowing it -- plus floor drifts."""
    spots = [
        (425, 445, 34), (585, 440, 28), (445, 640, 38), (430, 790, 30),
        (590, 795, 32), (512, 615, 26), (405, 540, 22), (620, 545, 24),
    ]
    for cx, cy, r in spots:
        draw.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], fill=FLOUR)
    # a floury handprint pressed into the loaf itself
    draw.ellipse([455, 330, 505, 385], fill=FLOUR)
    for dx in (-26, -9, 9, 26):
        draw.ellipse([480 + dx - 9, 300, 480 + dx + 9, 345], fill=FLOUR)
    # small drifts and footprints on the floorboards
    for cx, cy in [(300, 950), (512, 968), (700, 945), (175, 915), (855, 960)]:
        draw.ellipse([cx - 78, cy - 15, cx + 78, cy + 15], fill=FLOUR)
    for cx, cy in [(430, 945), (585, 950), (360, 975), (650, 978)]:
        draw.ellipse([cx - 20, cy - 9, cx + 20, cy + 9], fill=FLOUR)
    # drifting motes catching the window light
    for cx, cy, r in [(250, 500, 8), (760, 420, 10), (820, 300, 7),
                      (200, 650, 9), (700, 180, 8), (300, 300, 7)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=FLOUR)


def main() -> None:
    img = Image.new("RGB", (W, H), WALL)
    draw = ImageDraw.Draw(img)
    kitchen(draw)
    oven(draw)
    robot(draw)
    loaf(draw)
    flour_storm(draw)
    out = Path("/output/entry.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
