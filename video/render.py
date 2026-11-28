#!/usr/bin/env python3
"""Render the countdown clip: 11 s of frames plus the end card with the referral code typed in.

Usage: render.py <card.mp4> <duration-seconds> <referral-code>
The card keeps its own pixels: it is scaled only if it is not already 1080x1920,
and the code goes into its empty field on a transparent strip.
"""
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

FPS = 30
CLIP = "clip.mp4"
CODE_FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def code_overlay(code, path):
    """Draw the code onto a transparent 1080x1920 sheet, in the card's field."""
    sheet = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(sheet)
    f = ImageFont.truetype(CODE_FONT, 54)
    w = d.textlength(code, font=f)
    d.text(((1080 - w) / 2, 1330), code, font=f, fill=(255, 255, 255, 255))
    sheet.save(path)


def main():
    card, dur, code = sys.argv[1], float(sys.argv[2]), sys.argv[3]
    code_overlay(code, "code.png")
    graph = (
        f"[0:v]fps={FPS},scale=1080:1920,setsar=1[v0];"
        f"[1:v]scale=1080:1920,setsar=1,fps={FPS}[c];"
        f"[2:v]fps={FPS}[o];"
        f"[c][o]overlay=0:0:shortest=1[cv];"
        f"[v0][cv]concat=n=2:v=1:a=0"
    )
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-framerate", str(FPS), "-i", "frames/f%04d.png",
        "-i", card, "-loop", "1", "-t", str(dur), "-i", "code.png",
        "-filter_complex", graph, "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-pix_fmt", "yuv420p", "-r", str(FPS), CLIP,
    ], check=True)
    print(f"{CLIP} rendered")


if __name__ == "__main__":
    main()
