#!/usr/bin/env python3
"""Draws the welcome window's line icons, in gray, white and green. Run by hand
after changing one: python3 tools/make-welcome-art.py"""
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "system_files/usr/share/switchkit/welcome/icons"
C = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}"/>'
R = lambda x, y, w, h, r=2: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/>'
P = lambda d: f'<path d="{d}"/>'
ICONS = {
    "use": C(12, 8, 4) + P("M4 20.5c.8-4 4-6 8-6s7.200 2 8 6"),
    "look": R(3, 4, 18, 13) + P("M8.500 21h7M12 17v4"),
    "globe": C(12, 12, 9) + P("M3 12h18M12 3c3 3 4 6 4 9s-1 6-4 9c-3-3-4-6-4-9s1-6 4-9z"),
    "apps": P("m12 3 9 5-9 5-9-5zM3.500 12.500 12 17l8.500-4.500M3.500 16.500 12 21l8.500-4.500"),
    "games": P("M7 7h10a4 4 0 0 1 4 3.500l1 5a2.600 2.600 0 0 1-4.600 2L15.500 15h-7l-1.900 2.500a2.600 2.600 0 0 1-4.600-2l1-5A4 4 0 0 1 7 7zM8.500 9.500v3M7 11h3M15.200 10h.1M17 12h.1"),
    "shield": P("M12 3 4.500 6v5.500c0 4.700 3.100 8 7.500 9.500 4.400-1.500 7.500-4.800 7.500-9.500V6z"),
    "check": P("M12 3 4.500 6v5.500c0 4.700 3.100 8 7.500 9.500 4.400-1.500 7.500-4.800 7.500-9.500V6zM8.500 12l2.500 2.500 4.500-5"),
    "pc": R(4, 5, 16, 11) + P("M2 19.500h20"),
    "vm": P("m12 3 8 4.500v9L12 21l-8-4.500v-9zM4 7.500l8 4.500 8-4.500M12 12v9"),
    "grid": R(4, 4, 6, 6, 1) + R(14, 4, 6, 6, 1) + R(4, 14, 6, 6, 1) + R(14, 14, 6, 6, 1),
    "play": R(3, 5, 18, 14) + P("m10 9 5 3-5 3z"),
    "gear": C(12, 12, 3) + P("M12 2.500v3M12 18.500v3M2.500 12h3M18.500 12h3M5.300 5.300l2.100 2.100M16.600 16.600l2.100 2.100M5.300 18.700l2.100-2.100M16.600 7.400l2.100-2.100") + C(12, 12, 6.5),
    "sliders": P("M3 7h9M18 7h3M3 17h3M12 17h9") + C(15, 7, 3) + C(9, 17, 3),
    "wrench": P("M14.500 6.500a4.500 4.500 0 0 1 5.800-1.300L17.500 8l1 2.500 2.300.3A4.500 4.500 0 0 1 14 13.500L7 20.500a2.100 2.100 0 0 1-3-3l7-7a4.500 4.500 0 0 1 3.500-4z"),
    "lock": R(5, 10.5, 14, 10) + P("M8 10.500V7.500a4 4 0 0 1 8 0v3M12 14.500v2.500"),
    "eye": P("M2.500 12S6 5.500 12 5.500 21.500 12 21.500 12 18 18.500 12 18.500 2.500 12 2.500 12zM4 20 20 4") + C(12, 12, 3),
    "key": C(8, 15, 4.5) + P("m11.300 11.700 8.200-8.200M16 7l3 3"),
    "scan": P("M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4M7 12h10"),
    "flask": P("M9 3h6M10 3v6l-5.500 9.500A1.700 1.700 0 0 0 6 21h12a1.700 1.700 0 0 0 1.500-2.500L14 9V3M7.500 15h9"),
    "bulb": P("M9 18h6M10 21h4M8.500 15A6.500 6.500 0 1 1 15.500 15c-.6.600-.8 1.500-.8 3H9.300c0-1.500-.2-2.400-.8-3z"),
    "gauge": P("M4 18a9 9 0 1 1 16 0M12 15l4-5") + C(12, 15, 1),
    "update": P("M20 11a8 8 0 0 0-14-4L3.500 9.500M3.500 4.500v5h5M4 13a8 8 0 0 0 14 4l2.500-2.500M20.500 19.500v-5h-5"),
    "backup": R(3, 13, 18, 7) + P("M12 3v7M8.500 7 12 10.500 15.500 7M7 16.500h.1M10 16.500h4"),
    "windows": P("M4 5.500 11 4.500v7H4zM13 4.200 20 3.200v8.300h-7zM4 13.500h7v7l-7-1zM13 13.500h7v8.300l-7-1z"),
    "app": R(4, 4, 16, 16, 4) + P("M12 8v8M8 12h8"),
}
OUT.mkdir(parents=True, exist_ok=True)
for name, body in ICONS.items():
    for tone, color in (("", "#c2ccd4"), ("-on", "#2fe39b"), ("-amber", "#f0cf95")):
        (OUT / f"{name}{tone}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="{color}" '
            f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{body}</svg>\n')
