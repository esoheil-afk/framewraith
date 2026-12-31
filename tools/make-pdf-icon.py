#!/usr/bin/env python3
"""Draws the icon of a PDF file: a red sheet that says PDF, in the shape of KDE's other office files.

The letters are shapes and not text, so they look the same whatever fonts are there. Three drawings:
one for large icons, one for 22 and 24 pixels and one for 16. Sam's idea, December 31, 2026.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "system_files/usr/share/switchkit/art/pdf"
RED = "#d6323c"


def letters(x, y, w, h, t, gap, r):
    """P, D and F as one path. w and h are the size of a letter, t how thick it is, r how round."""
    def bowl(left, tall):
        outer = f"M{left} {y}h{w - r}a{r} {r} 0 0 1 {r} {r}v{tall - 2 * r}a{r} {r} 0 0 1 {-r} {r}h{-(w - r)}z"
        i = max(r - t, 0)
        iw, ih = w - 2 * t, tall - 2 * t
        inner = f"M{left + t} {y + t}v{ih}h{iw - i}a{i} {i} 0 0 0 {i} {-i}v{-(ih - 2 * i)}a{i} {i} 0 0 0 {-i} {-i}z"
        return outer + inner
    p, stem = bowl(x, h * .62), f"M{x} {y + 1}h{t}V{y + h}h{-t}z"
    d = bowl(x + w + gap, h)
    f = x + 2 * (w + gap)
    f = f"M{f} {y}h{w}v{t}h{-(w - t)}v{h * .31 - t / 2}h{w - t - 1}v{t}h{-(w - t - 1)}V{y + h}h{-t}z"
    return f'<path fill="#fff" fill-rule="evenodd" d="{p}{d}{f}"/><path fill="#fff" d="{stem}"/>'


def pixels(x, y, rows):
    """Tiny letters, one square for each pixel, so they stay sharp."""
    d = "".join(f"M{x + i} {y + j}h1v1h-1z" for j, row in enumerate(rows) for i, c in enumerate(row) if c == "#")
    return f'<path fill="#fff" d="{d}"/>'


def page(size, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">\n{body}\n</svg>\n'


large = page(64, f'''<defs><linearGradient id="a" x1="0" y1="3" x2="0" y2="61" gradientUnits="userSpaceOnUse"><stop stop-color="#fff" stop-opacity=".2"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>
<path fill="{RED}" d="M10 3h30l14 14v44H10z"/><path fill="url(#a)" d="M10 3h30l14 14v44H10z"/>
<path fill="#fff" opacity=".5" d="M54 17L40 3v14z"/><path opacity=".25" d="M10 60h44v1H10z"/><path opacity=".12" d="M40 17l14 14V17z"/>
{letters(14.5, 28, 10, 17, 3.2, 2.5, 4.6)}
<path fill="#fff" opacity=".75" d="M14.5 50h35v1.5h-35zM14.5 54h22v1.5h-22z"/>''')

P5, D5, F5 = ("####", "#..#", "####", "#...", "#..."), ("###.", "#..#", "#..#", "#..#", "###."), ("####", "#...", "###.", "#...", "#...")
P3, D3, F3 = ("###", "#.#", "###", "#..", "#.."), ("##.", "#.#", "#.#", "#.#", "##."), ("###", "#..", "##.", "#..", "#..")
row = lambda *all_: [".".join(r) for r in zip(*all_)]  # noqa: E731
middle = page(22, f'''<path fill="{RED}" d="M4 1h10l4 4v3H4zM4 17h14v4H4z"/><path fill="{RED}" d="M2 8h18v9H2z"/><path fill="#fff" opacity=".5" d="M18 5l-4-4v4z"/>
{pixels(4, 10, row(P5, D5, F5))}''')
small = page(16, f'''<path fill="{RED}" d="M3 1h7l3 3v2H3zM3 13h10v2H3z"/><path fill="{RED}" d="M1 6h14v7H1z"/><path fill="#fff" opacity=".5" d="M13 4l-3-3v3z"/>
{pixels(2, 7, row(P3, D3, F3))}''')

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, picture in (("large", large), ("22", middle), ("16", small)):
        (OUT / f"{name}.svg").write_text(picture)
