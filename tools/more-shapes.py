#!/usr/bin/env python3
"""The car wallpapers for wide and tall monitors, so the dark place for the side panel
doesn't grow with the monitor. Run it after changing one of the two pictures.

  tools/more-shapes.py     writes wallpaper-gaming-wide.jpg, -tall.jpg and the same for work
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

HERE = Path(__file__).resolve().parent
ART = HERE.parent / "system_files/usr/share/switchkit/art"


def read(name):
    return np.asarray(Image.open(ART / f"wallpaper-{name}.jpg").convert("RGB")).astype(np.float32)


def write(name, picture, seed=1):
    picture = picture + np.random.default_rng(seed).normal(0, .8, picture.shape[:2] + (1,))   # no stripes in dark parts
    Image.fromarray(np.clip(picture + .5, 0, 255).astype(np.uint8)).save(ART / f"wallpaper-{name}.jpg", quality=90, subsampling=0)


def wide_studio(old, width=5120, start=2860):
    """The studio is only light on a wall and a floor: the empty part gets longer, and stays lit."""
    rows, columns = old.shape[:2]
    soft = gaussian_filter(old[:, start - 200:], (6, 40, 0))[:, 200:]
    at = np.linspace(0, columns - start - 1, width - start)
    # Slower into the dark than before, so the right side isn't a black block.
    at = at * .62
    left = np.floor(at).astype(int)
    part = (at - left)[None, :, None]
    new = soft[:, left] * (1 - part) + soft[:, np.minimum(left + 1, soft.shape[1] - 1)] * part
    out = np.zeros((rows, width, 3), np.float32)
    out[:, :start] = old[:, :start]
    out[:, start:] = new
    blend = np.linspace(0, 1, 160)[None, :, None]
    out[:, start:start + 160] = old[:, start:start + 160] * (1 - blend) + out[:, start:start + 160] * blend
    return out


def tall(old, left=60, right=2940, size=(2160, 3840), top=1180):
    """The whole car, with more sky above it and more floor below."""
    width, height = size
    crop = Image.fromarray(old[:, left:right].astype(np.uint8))
    tall_part = round(crop.height * width / crop.width)
    middle = np.asarray(crop.resize((width, tall_part), Image.LANCZOS)).astype(np.float32)
    out = np.zeros((height, width, 3), np.float32)
    out[top:top + tall_part] = middle
    # Above: the same towers, taller, going dark in the clouds. Below: the floor goes on.
    sky = np.asarray(Image.fromarray(middle[:200][::-1].astype(np.uint8)).resize((width, top), Image.BICUBIC)).astype(np.float32)
    sky = gaussian_filter(sky, (30, 5, 0)) * np.linspace(.25, 1, top)[:, None, None] ** 1.2
    out[:top] = sky
    rest = height - top - tall_part
    floor = np.asarray(Image.fromarray(middle[-150:][::-1].astype(np.uint8)).resize((width, rest), Image.BICUBIC)).astype(np.float32)
    floor = gaussian_filter(floor, (26, 14, 0)) * np.linspace(1, .1, rest)[:, None, None]
    out[top + tall_part:] = floor
    for edge in (top, top + tall_part):
        band = out[edge - 60:edge + 60].copy()
        mix = np.concatenate([np.linspace(0, 1, 60), np.linspace(1, 0, 60)])[:, None, None]
        out[edge - 60:edge + 60] = band * (1 - mix) + gaussian_filter(band, (24, 4, 0)) * mix
    return out


if __name__ == "__main__":
    subprocess.run([sys.executable, HERE / "wide-wallpaper.py", ART / "wallpaper-gaming.jpg", ART / "wallpaper-gaming-wide.jpg"], check=True)
    write("work-wide", wide_studio(read("work")))
    write("gaming-tall", tall(read("gaming")))
    write("work-tall", tall(read("work")))
