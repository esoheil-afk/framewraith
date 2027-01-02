#!/usr/bin/env python3
"""Draws our window frame: the title bar, the shadow and the buttons, for KDE's Aurorae engine.

  tools/make-window-frame.py [FOLDER]

Sam wanted the buttons people know from Windows (December 31, 2026). KDE's own frame, Breeze,
can't change its signs. These are our own drawings. How the engine reads them is in the source
of KDE's "aurorae", folder v2: each picture has parts with fixed names, like "hover-center"."""
import sys
from pathlib import Path

PLACE = Path(__file__).resolve().parent.parent / "system_files/usr/share/aurorae/themes/switchkit"
BAR, WORDS, QUIET, RED = "#24272c", "#e9f1f4", "#8b979e", "#d13438"   # the bar has the color of KDE's dark toolbars
TALL, WIDE, ROUND, SHADOW = 32, 46, 8, 24
STEPS = ((0, .42), (.15, .33), (.35, .19), (.6, .075), (.8, .02), (1, 0))   # soft, like light


def stops(start=0.0):
    return "".join(f'<stop offset="{start + (1 - start) * at:.3f}" stop-color="#000" stop-opacity="{dark}"/>' for at, dark in STEPS)


def frame(prefix, edge, x):
    """Nine parts: four corners and four sides with the shadow, and the middle."""
    s, c, m = SHADOW, SHADOW + ROUND, 16   # shadow, corner, middle
    r = ROUND
    out, far = [], c + m
    whole = 2 * c + m
    # Where each corner starts, and the point its shadow goes around.
    for name, cx, cy, px, py in (("topleft", 0, 0, c, c), ("topright", far, 0, far, c), ("bottomleft", 0, far, c, far), ("bottomright", far, far, far, far)):
        left, top = "left" in name, "top" in name
        ex, ey = (s if left else whole - s), (s if top else whole - s)   # the window's own corner
        ident = f"{prefix}-{name}-s"
        def shape(inset):   # filled shapes only: the engine counts a line's width as part of the size, and leaves gaps
            x0, y0, k = ex + (inset if left else -inset), ey + (inset if top else -inset), r - inset
            if not top:
                return f"M{px} {py}L{px} {y0}L{x0} {y0}L{x0} {py}Z"
            return f"M{px} {py}L{px} {y0}A{k} {k} 0 0 {0 if left else 1} {x0} {py}Z"
        out.append(f'<radialGradient id="{ident}" gradientUnits="userSpaceOnUse" cx="{px}" cy="{py}" r="{c}">{stops(r / c)}</radialGradient>'
                   f'<g id="{prefix}-{name}"><rect x="{cx}" y="{cy}" width="{c}" height="{c}" fill="url(#{ident})"/><path d="{shape(0)}" fill="{edge}"/><path d="{shape(1)}" fill="{BAR}"/></g>')
    for name, bx, by, w, h, x1, y1, x2, y2, body, line in (
            ("top", c, 0, m, c, 0, s, 0, 0, (c, s, m, r), (c, s, m, 1)),
            ("bottom", c, far, m, c, 0, far + r, 0, whole, (c, far, m, r), (c, far + r - 1, m, 1)),
            ("left", 0, c, c, m, s, 0, 0, 0, (s, c, r, m), (s, c, 1, m)),
            ("right", far, c, c, m, far + r, 0, whole, 0, (far, c, r, m), (far + r - 1, c, 1, m))):
        ident = f"{prefix}-{name}-s"
        out.append(f'<linearGradient id="{ident}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{stops()}</linearGradient>'
                   f'<g id="{prefix}-{name}"><rect x="{bx}" y="{by}" width="{w}" height="{h}" fill="url(#{ident})"/>'
                   f'<rect x="{body[0]}" y="{body[1]}" width="{body[2]}" height="{body[3]}" fill="{BAR}"/>'
                   f'<rect x="{line[0]}" y="{line[1]}" width="{line[2]}" height="{line[3]}" fill="{edge}"/></g>')
    out.append(f'<rect id="{prefix}-center" x="{c}" y="{c}" width="{m}" height="{m}" fill="{BAR}"/><rect id="{prefix}-hint-stretch-borders" x="{c}" y="{c}" width="1" height="1" fill="{BAR}"/>')
    return f'<g transform="translate({x},0)">' + "".join(out) + "</g>"


def picture(width, height, inside):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">{inside}</svg>\n'


def button(sign, close=False):
    """One picture with every state next to each other: still, under the mouse, pressed, and so on."""
    states = (("active", None, 0, WORDS), ("inactive", None, 0, QUIET), ("deactivated", None, 0, "#4b555b"),
              ("hover", RED if close else "#fff", 1 if close else .1, "#fff" if close else WORDS),
              ("pressed", "#a92a2e" if close else "#fff", 1 if close else .18, "#fff" if close else WORDS))
    out = ""
    for number, (state, behind, part, color) in enumerate(states):
        x = number * (WIDE + 4)
        # Close sits in the window's corner, so its red follows the round corner.
        shape = f"M0 0h{WIDE - ROUND}a{ROUND} {ROUND} 0 0 1 {ROUND} {ROUND}v{TALL - ROUND}H0z" if close else f"M0 0h{WIDE}v{TALL}H0z"
        out += (f'<g id="{state}-center" transform="translate({x},0)"><path d="M0 0h{WIDE}v{TALL}H0z" fill="#000" fill-opacity="0"/>'
                + (f'<path d="{shape}" fill="{behind}" fill-opacity="{part}"/>' if behind else "")
                + f'<g fill="none" stroke="{color}" stroke-width="1.2">{sign}</g></g>')
    return picture(len(states) * (WIDE + 4), TALL, out)


SIGNS = {
    "minimize": '<path d="M18 16.5h10"/>',
    "maximize": '<rect x="18.5" y="11.5" width="9" height="9" rx="1.6"/>',
    "restore": '<rect x="17.5" y="13.5" width="8" height="8" rx="1.6"/><path d="M20 11.3h6a2 2 0 0 1 2 2v5.7" />',
    "close": '<path d="M18.2 11.2l9.6 9.6M27.8 11.2l-9.6 9.6" stroke-linecap="round"/>',
    "keepabove": '<path d="M18 11.5h10M23 21v-6.5M20 17l3-3 3 3"/>',
    "keepbelow": '<path d="M18 20.5h10M23 11v6.5M20 15l3 3 3-3"/>',
    "alldesktops": '<circle cx="23" cy="16" r="4.4"/><circle cx="23" cy="16" r="1"/>',
    "shade": '<path d="M18 12.5h10M20 16.5h6"/>',
    "help": '<path d="M20.4 13.6a2.6 2.6 0 1 1 3.8 2.3c-.8.4-1.2.9-1.2 1.8M23 20v1.1"/>',
}


def main(place):
    place.mkdir(parents=True, exist_ok=True)
    step = 2 * (SHADOW + ROUND) + 16 + 10
    flat = "".join(f'<rect id="{name}-center" x="{2 * step + n * 40}" y="0" width="32" height="32" fill="{BAR}"/>' for n, name in enumerate(("decoration-maximized", "decoration-maximized-inactive")))
    (place / "decoration.svg").write_text(picture(2 * step + 80, step, frame("decoration", "#4a5259", 0) + frame("decoration-inactive", "#3a4046", step) + flat), encoding="utf-8")
    for name, sign in SIGNS.items():
        (place / f"{name}.svg").write_text(button(sign, name == "close"), encoding="utf-8")
    rgb = lambda color: ",".join(str(int(color[i:i + 2], 16)) for i in (1, 3, 5)) + ",255"  # noqa: E731
    (place / "switchkitrc").write_text(f"""[General]
ActiveTextColor={rgb(WORDS)}
InactiveTextColor={rgb(QUIET)}
TitleAlignment=Center
TitleVerticalAlignment=Center
Animation=0

[Layout]
BorderLeft=0
BorderRight=0
BorderBottom=0
TitleEdgeTop=0
TitleEdgeBottom=0
TitleEdgeLeft=8
TitleEdgeRight=0
TitleEdgeLeftMaximized=8
TitleBorderLeft=8
TitleBorderRight=8
TitleHeight={TALL}
ButtonWidth={WIDE}
ButtonWidthMenu=18
ButtonHeight={TALL}
ButtonSpacing=0
PaddingLeft={SHADOW}
PaddingRight={SHADOW}
PaddingTop={SHADOW}
PaddingBottom={SHADOW}
""", encoding="utf-8")
    (place / "metadata.desktop").write_text("""[Desktop Entry]
Name=@DISTRO@
Comment=Window buttons like people know them from Windows. Our own design
X-KDE-PluginInfo-Name=switchkit
X-KDE-PluginInfo-License=GPL-3.0-or-later
""", encoding="utf-8")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else PLACE)
