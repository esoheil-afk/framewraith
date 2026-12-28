#!/usr/bin/env python3
"""Draws the color pictures for the Your PC page. Our own shapes, no company's logo.
Run by hand after changing one: python3 tools/make-color-art.py"""
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "system_files/usr/share/switchkit/welcome/color"


def fade(name, top, bottom):
    return (f'<linearGradient id="{name}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient>')


STAND = '<path d="M20 37h8v4h-8z" fill="#8fa1ab"/><path d="M14 41h20a2 2 0 0 1 2 2H12a2 2 0 0 1 2-2z" fill="#d5dfe5"/>'
PICTURES = {
    "pc": (fade("a", "#39c6ff", "#2f6bf0"), '<rect x="4" y="7" width="40" height="30" rx="3" fill="#dfe8ee"/>'
           '<rect x="6" y="9" width="36" height="26" rx="1.500" fill="url(#a)"/>' + STAND),
    "monitor": (fade("a", "#1f4a63", "#123044"), '<rect x="4" y="7" width="40" height="30" rx="3" fill="#dfe8ee"/>'
                '<rect x="6" y="9" width="36" height="26" rx="1.500" fill="url(#a)"/>' + STAND +
                '<path d="M9 23h7l3-7 5 13 4-9 2 3h9" fill="none" stroke="#2fe39b" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/>'),
    "drive": (fade("a", "#e8eef2", "#b3c0c8") + fade("b", "#97a6b0", "#6e7e88"),
              '<path d="M11 11h26l6 17H5z" fill="url(#a)"/><rect x="5" y="27" width="38" height="12" rx="3" fill="url(#b)"/>'
              '<path d="M10 33h14" stroke="#4b5963" stroke-width="2.400" stroke-linecap="round"/><circle cx="37" cy="33" r="2.400" fill="#2fe39b"/>'),
    "update": (fade("a", "#39c6ff", "#2f8bf0"),
               '<g fill="none" stroke="url(#a)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">'
               '<path d="M38 18a16 16 0 0 0-28-3.500M10 6v9h9M8 28a16 16 0 0 0 14 11"/></g>'
               '<circle cx="34" cy="34" r="10" fill="#1fae76"/><path d="m29.500 34.300 3.200 3.200 6-6.500" fill="none" stroke="#fff" stroke-width="2.800" stroke-linecap="round" stroke-linejoin="round"/>'),
    "windows": (fade("a", "#5fd4ff", "#2f8bf0"),
                '<rect x="5" y="6" width="38" height="36" rx="5" fill="#dfe8ee"/><rect x="8.500" y="9.500" width="31" height="29" rx="2" fill="url(#a)"/>'
                '<path d="M24 9.500v29M8.500 24h31" stroke="#dfe8ee" stroke-width="3"/><path d="M12 20l6-7M28 20l6-7" stroke="#fff" stroke-opacity=".55" stroke-width="2" stroke-linecap="round"/>'),
    "backup": (fade("a", "#ffd76a", "#f3ae35"),
               '<path d="M4 12a3 3 0 0 1 3-3h10l4 4h18a3 3 0 0 1 3 3v3H4z" fill="#d98f1f"/><rect x="4" y="16" width="38" height="24" rx="3" fill="url(#a)"/>'
               '<circle cx="35" cy="34" r="10" fill="#7a52d6"/><path d="M35 28.500V34l3.800 2.300" fill="none" stroke="#fff" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/>'),
    "stream": (fade("a", "#7a52d6", "#3b2a86"), '<rect x="4" y="7" width="40" height="30" rx="3" fill="#dfe8ee"/>'
               '<rect x="6" y="9" width="36" height="26" rx="1.500" fill="url(#a)"/>' + STAND + '<path d="M20 15.500v13l11-6.500z" fill="#2fe39b"/>'),
    "speed": (fade("a", "#35e0c4", "#1897a8"),
              '<path d="M7 38a20 20 0 1 1 34 0z" fill="url(#a)"/><path d="M11.500 28h3M14.500 18.500l2.200 2.200M24 14v3M33.500 18.500l-2.200 2.200M36.500 28h-3" stroke="#eafffa" stroke-width="2.200" stroke-linecap="round"/>'
              '<path d="m24 31 7-9" stroke="#0b1013" stroke-width="3.200" stroke-linecap="round"/><circle cx="24" cy="31" r="3.600" fill="#0b1013"/>'),
}
APP = OUT.parents[2] / "icons/hicolor/scalable/apps/switchkit-about.svg"   # the start menu's icon
APP.parent.mkdir(parents=True, exist_ok=True)
APP.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48"><defs>' + fade("a", "#39c6ff", "#2f6bf0") +
               '</defs><rect x="4" y="7" width="40" height="30" rx="3" fill="#dfe8ee"/><rect x="6" y="9" width="36" height="26" rx="1.500" fill="url(#a)"/>' + STAND +
               '<circle cx="35" cy="34" r="10" fill="#1fae76"/><path d="M35 33v5.500M35 29.200v.1" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>\n')
OUT.mkdir(parents=True, exist_ok=True)
for name, (defs, body) in PICTURES.items():
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48"><defs>{defs}</defs>{body}</svg>\n')
