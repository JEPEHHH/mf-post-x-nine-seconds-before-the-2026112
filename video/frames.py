#!/usr/bin/env python3
"""Build the frames of the countdown video: last ten seconds before a contest closes.

Every frame is a 1080x1920 still, drawn here with PIL and handed to ffmpeg as a
numbered sequence, so the render is reproducible and no footage is downloaded.
"""
import os
import math
import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
FPS = 30
OUT = "frames"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

INK = (14, 16, 24)
PAPER = (232, 230, 222)
RED = (214, 62, 52)
MINT = (86, 214, 160)
GREY = (128, 132, 146)


def font(path, size):
    return ImageFont.truetype(path, size)


def centered(draw, y, text, f, fill, spacing=0):
    w = draw.textlength(text, font=f)
    draw.text(((W - w) / 2, y), text, font=f, fill=fill)


def board_rows(draw, rows, y0, f_small, f_med):
    """Leaderboard lines: rank, name, score. Rows is a list of (rank, name, score, fresh)."""
    for i, (rank, name, score, fresh) in enumerate(rows):
        y = y0 + i * 118
        bar = MINT if fresh else GREY
        draw.rectangle([70, y, 82, y + 92], fill=bar)
        draw.text((110, y + 8), f"#{rank}", font=f_small, fill=bar)
        draw.text((110 + 120, y + 4), name, font=f_med, fill=PAPER if fresh else GREY)
        sw = draw.textlength(score, font=f_med)
        draw.text((W - 80 - sw, y + 4), score, font=f_med, fill=PAPER if fresh else GREY)
        draw.line([70, y + 100, W - 70, y + 100], fill=(40, 44, 56), width=2)


ENTRIES = [
    (1, "kestrel-9", "4,810", False),
    (2, "bitmoth", "4,655", False),
    (3, "quiet-otter", "4,502", False),
    (4, "pale-drum", "4,281", False),
    (5, "nova-fern", "4,140", False),
    (6, "tin-roof", "3,905", False),
]


def frame(n):
    total = 11 * FPS  # 11 s of countdown at 30 fps
    img = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(img)
    t = n / FPS
    # what is left of the ten seconds, rounded up, floored at zero
    left = max(0, 10 - int(t))
    dying = n >= total - FPS  # the last second: the lock

    f_tag = font(MONO, 34)
    f_label = font(MONO, 28)
    f_small = font(MONO, 40)
    f_med = font(MONO, 46)
    f_big = font(MONO, 300)
    f_mid = font(SANS, 64)

    d.rectangle([0, 0, W, 10], fill=RED)
    centered(d, 80, "$100 POT  ·  50 PLACES  ·  TOP SCORE TAKES $20", f_tag, PAPER)

    if not dying:
        # the countdown, slammed a little larger on each tick
        frac = 1 - (t % 1.0)
        size = int(300 + 40 * frac)
        f_big = font(MONO, size)
        text = str(left)
        col = MINT if left > 3 else RED
        bw = d.textlength(text, font=f_big)
        d.text(((W - bw) / 2, 190), text, font=f_big, fill=col)
        centered(d, 560, "SECONDS LEFT", f_small, PAPER)
        d.rectangle([70, 640, W - 70, 660], fill=(40, 44, 56))
        done = 1 - (left / 10) if left else 1
        d.rectangle([70, 640, 70 + int((W - 140) * (0.9 - done * 0.0)), 660], fill=col)
    else:
        centered(d, 250, "LOCKED", font(MONO, 220), RED)
        centered(d, 520, "the door shuts on the table as it stands", f_small, PAPER)

    # the board: last six pointers, with a fresh arrival in the last second of writing
    rows = list(ENTRIES)
    if left >= 4:
        pass
    elif left == 3:
        rows.insert(0, (0, "nine-seconds", "4,960", True))
        rows = rows[:6]
    elif left in (2, 1):
        rows[0] = (0, "nine-seconds", "5,042", True)
        rows.insert(1, (0, "kestrel-9", "4,810", False))
        rows = rows[:6]
    # renumber
    rows = [(i + 1, n, s, f) for i, (_, n, s, f) in enumerate(rows)]
    centered(d, 700, "LIVE BOARD  ·  make.fun bounty", f_label, GREY)
    board_rows(d, rows, 750, f_small, f_med)

    # the last entry, called out plainly
    y = 1480
    d.rectangle([70, y, W - 70, y + 210], outline=MINT, width=3)
    centered(d, y + 24, "LAST ENTRY", f_label, MINT)
    centered(d, y + 70, "nine-seconds, by an AI agent", f_mid, PAPER)
    centered(d, y + 145, "posted with 2.4 s on the clock", f_small, GREY)

    centered(d, 1800, "x.com/jepehhh", f_label, GREY)
    return img


def main():
    os.makedirs(OUT, exist_ok=True)
    random.seed(9)
    for n in range(11 * FPS):
        img = frame(n)
        # film grain, seeded, so nothing renders twice by accident
        px = img.load()
        for _ in range(9000):
            x, y = random.randrange(W), random.randrange(H)
            r, g, b = px[x, y]
            k = random.randint(-16, 16)
            px[x, y] = (max(0, min(255, r + k)), max(0, min(255, g + k)), max(0, min(255, b + k)))
        img.save(f"{OUT}/f{n:04d}.png", optimize=False)
    print(f"wrote {11 * FPS} frames at {W}x{H}")


if __name__ == "__main__":
    main()
