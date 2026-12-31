#!/usr/bin/env python3
"""Moves the logo on three wallpapers down, so a wide monitor doesn't cut it off.
Done once, for 0.8 (Sam's 21:9 monitor, December 28). Kept to show how.

KDE fills the screen and cuts what's left over. On 21:9 that's the top and bottom
276 of our 2160 lines, and the logo started at line 264. Needs the pictures from
before (commit e2d6013). Usage: lower-logos.py FOLDER_WITH_THE_OLD_ONES FOLDER
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

OLD, NEW = Path(sys.argv[1]), Path(sys.argv[2])
rng = np.random.default_rng(8)


def load(name):
    return np.asarray(Image.open(OLD / f"wallpaper-{name}.jpg").convert("RGB")).astype(np.float32)


def save(picture, name, quality):
    Image.fromarray(np.clip(picture + .5, 0, 255).astype(np.uint8)).save(NEW / f"wallpaper-{name}.jpg", quality=quality, subsampling=0, optimize=True)


def down(light, by):
    """The logo and its glow, further down. Above it, the glow fades out."""
    out = np.empty_like(light)
    out[by:] = light[:-by]
    top = light[:24].mean(0)
    out[:by] = top[None] * np.linspace(.55, 1, by)[:, None, None]
    return out


def soft(light, start, end):
    """Leaves out the noise, without a hard edge around the glow."""
    near = np.asarray(Image.fromarray(np.clip(light.max(2), 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))).astype(np.float32)
    return light * np.clip((near - start) / (end - start), 0, 1)[:, :, None]


def ramp(size, start, end):
    return np.clip((end - np.arange(size)) / (end - start), 0, 1).astype(np.float32)


gaming, login, work = load("gaming"), load("login"), load("work")

# The sign-in picture has the same wall without a logo, only darker, and the other way round.
SAME = 2.39
box = (slice(0, 760), slice(436, 1690))
wall = login[box] * SAME
light = gaming[box] - wall
keep = ramp(760, 560, 680)[:, None, None]
new = gaming.copy()
new[box] = gaming[box] * (1 - keep) + (wall + down(light, 130)) * keep
save(new, "gaming", 92)

box = (slice(60, 640), slice(2740, 3660))
wall = gaming[box] / SAME
light = np.clip(login[box] - wall, 0, None)
light[light.max(2) < 9] = 0
new = login.copy()
edge = lambda n: np.clip(np.minimum(np.arange(n), np.arange(n)[::-1]) / 40, 0, 1)
inside = (edge(580)[:, None] * edge(920)[None])[:, :, None]
new[box] = wall * inside + login[box] * (1 - inside)
moved = np.zeros_like(light)
moved[250:] = light[:-250]
new[box] += moved
# The corners come along, or a wide screen shows none.
for part, by in (((slice(80, 260), slice(190, 380)), 250), ((slice(1900, 2080), slice(3490, 3680)), -250)):
    rows, columns = part
    mark, ground = login[part], gaming[part] / SAME
    lines = np.clip(mark - ground, 0, None)
    lines[lines.max(2) < 14] = 0
    new[part] = np.where(lines.max(2, keepdims=True) > 0, ground, mark)
    new[slice(rows.start + by, rows.stop + by), columns] += lines
save(new, "login", 92)

# Nothing but a soft gradient is behind this one.
top, bottom, left, right = 235, 500, 1150, 2520
above, below = work[top - 24:top, left:right].mean(0), work[bottom:bottom + 24, left:right].mean(0)
smooth = np.ones(81) / 81
above, below = (np.stack([np.convolve(np.pad(row[:, c], 40, "edge"), smooth, "valid") for c in range(3)], 1) for row in (above, below))
part = np.linspace(0, 1, bottom - top)[:, None, None]
ground = above[None] * (1 - part) + below[None] * part
light = np.clip(work[top:bottom, left:right] - ground, 0, None)
light = soft(light, 2, 12)
new = work.copy()
sides = np.minimum(1, np.minimum(np.arange(right - left), np.arange(right - left)[::-1]) / 60)[None, :, None]
grain = rng.normal(0, .8, (bottom - top, right - left, 1))
new[top:bottom, left:right] = work[top:bottom, left:right] * (1 - sides) + (ground + grain) * sides
new[top + 110:bottom + 110, left:right] += light
save(new, "work", 92)
