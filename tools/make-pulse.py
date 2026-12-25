#!/usr/bin/env python3
"""Draws the logo that pulses on the loading screen: 45 pictures, one and a half
seconds, 30 a second. Run by hand after changing the logo: python3 tools/make-pulse.py
Needs rsvg-convert and Pillow."""
import io
import math
import subprocess
from pathlib import Path

from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "build_files/brand/pulse"
SIZE, FRAMES = 200, 45

svg = (ROOT / "system_files/usr/share/switchkit/art/logo-f.svg").read_text()
svg = svg.replace('<rect width="32" height="32" rx="7" fill="#0e1216"/>', "")   # only the F, on black
png = subprocess.run(["rsvg-convert", "-w", "168", "-h", "168"], input=svg.encode(), capture_output=True, check=True).stdout
mark = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
mark.alpha_composite(Image.open(io.BytesIO(png)).convert("RGBA"), (16, 16))
light = mark.getchannel("A").filter(ImageFilter.GaussianBlur(9))

OUT.mkdir(parents=True, exist_ok=True)
for old in OUT.glob("*.png"):
    old.unlink()
for n in range(FRAMES):
    # Starts and ends dim, so the loop has no jump. It never goes out completely.
    up = (1 - math.cos(2 * math.pi * n / FRAMES)) / 2
    glow = Image.new("RGBA", (SIZE, SIZE), (47, 227, 155, 0))
    glow.putalpha(light.point(lambda a, up=up: int(a * 0.5 * up)))
    face = mark.copy()
    face.putalpha(mark.getchannel("A").point(lambda a, up=up: int(a * (0.38 + 0.62 * up))))
    glow.alpha_composite(face)
    glow.save(OUT / f"throbber-{n + 1:04d}.png")
