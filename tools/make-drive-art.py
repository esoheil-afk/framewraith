#!/usr/bin/env python3
"""Draws the drives, the USB stick and the folders for "This PC", after docs/design/drives.
Run by hand after changing one: python3 tools/make-drive-art.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "system_files/usr/share"
DEFS = """<defs>
<linearGradient id="top" x1="0" y1="0" x2="1" y2=".55"><stop offset="0" stop-color="#8f989e"/><stop offset=".3" stop-color="#eef2f4"/><stop offset=".55" stop-color="#b4bcc1"/><stop offset="1" stop-color="#7c868c"/></linearGradient>
<linearGradient id="front" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#41494e"/><stop offset="1" stop-color="#1c2226"/></linearGradient>
<linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#eef2f4"/><stop offset=".5" stop-color="#9aa4aa"/><stop offset="1" stop-color="#cdd4d8"/></linearGradient>
<linearGradient id="metal" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#a3acb1"/><stop offset=".35" stop-color="#f1f4f6"/><stop offset=".65" stop-color="#b9c1c6"/><stop offset="1" stop-color="#848e94"/></linearGradient>
<linearGradient id="green" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1fc686"/><stop offset=".4" stop-color="#35e5a1"/><stop offset="1" stop-color="#128a5f"/></linearGradient>
<linearGradient id="back" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c8560"/><stop offset="1" stop-color="#136b4c"/></linearGradient>
</defs>"""
DRIVE = """<path d="M22 20h52a5 5 0 0 1 4.800 3.600L87 53H9l8.200-29.400A5 5 0 0 1 22 20z" fill="url(#top)"/>
<rect x="8" y="50" width="80" height="26" rx="7" fill="url(#front)" stroke="url(#rim)" stroke-width="2.600"/>
<rect x="17" y="60" width="17" height="5" rx="2.500" fill="#2fe39b"/>"""
SLITS = """<path d="M62 59v8M67.500 59v8M73 59v8M78.500 59v8" stroke="#a9b7c0" stroke-width="2.200" stroke-linecap="round"/>"""
MARK = """<rect x="35" y="22" width="26" height="26" rx="5" fill="#0e1216"/><g transform="translate(35 22) scale(.8125)"><path fill="#f1f5f7" d="M12 5h5v7h6v5h-6v11h-5V17H6v-5h6z"/><path fill="#2fe39b" d="M18 5h6l4-2-3 6h-7z"/></g>"""
# A window in a house, with a cross in it. Not Microsoft's logo.
WINDOW = """<rect x="34" y="23" width="28" height="24" rx="4" fill="#33414a"/><rect x="37.500" y="26.500" width="21" height="17" rx="1.500" fill="#69c6f5"/>
<path d="M48 26.500v17M37.500 35h21" stroke="#33414a" stroke-width="3"/>"""
LOCK = """<path d="M59 53v-9a12 12 0 0 1 24 0v9" fill="none" stroke="#10181d" stroke-width="13"/><path d="M59 53v-9a12 12 0 0 1 24 0v9" fill="none" stroke="#dbe4e9" stroke-width="6.500"/>
<rect x="50" y="50" width="42" height="36" rx="7" fill="url(#metal)" stroke="#10181d" stroke-width="3"/><circle cx="71" cy="64.500" r="4.600" fill="#1d2930"/><path d="M71 66v10" stroke="#1d2930" stroke-width="4.200" stroke-linecap="round"/>"""
USB = """<g transform="rotate(38 48 48)"><rect x="36" y="5" width="24" height="22" rx="3" fill="url(#metal)"/><rect x="41.500" y="11" width="4.500" height="6" rx="1" fill="#33414a"/><rect x="50" y="11" width="4.500" height="6" rx="1" fill="#33414a"/>
<rect x="29" y="25" width="38" height="64" rx="10" fill="url(#front)" stroke="url(#rim)" stroke-width="3.600"/><rect x="32" y="31" width="32" height="5.500" fill="#2fe39b"/>
<g stroke="#e6edf1" stroke-width="3.600" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M48 73V46M48 66l-7-5v-4M48 61l7-5v-4"/></g><path d="M48 42l4 6h-8z" fill="#e6edf1"/><circle cx="48" cy="74.500" r="3.200" fill="#e6edf1"/><circle cx="41" cy="55.500" r="2.500" fill="#e6edf1"/><rect x="52.600" y="49" width="4.800" height="4.800" fill="#e6edf1"/></g>"""
PC = """<rect x="7" y="13" width="82" height="56" rx="8" fill="url(#rim)"/><rect x="12.500" y="18.500" width="71" height="45" rx="4" fill="#07382a"/><path d="M12 56 34 36l10 8 26-26h14L46 64H12z" fill="#2fe39b" fill-opacity=".85"/><path d="M46 64 84 26v16L62 64z" fill="#d5f8e9" fill-opacity=".55"/>
<path d="M41 69h14l3 11H38z" fill="url(#top)"/><rect x="26" y="78.500" width="44" height="7.500" rx="3.750" fill="url(#rim)"/>"""
FOLDER = """<path d="M8 28a7 7 0 0 1 7-7h20a7 7 0 0 1 5 2l7 7h34a7 7 0 0 1 7 7v20H8z" fill="url(#back)"/><path d="M15 38a4 4 0 0 1 4-4h22l5-4h31a4 4 0 0 1 4 4v10H15z" fill="#9defcf"/>
<rect x="8" y="39" width="80" height="42" rx="7" fill="url(#green)"/>"""
SIGN = '<g transform="translate(34.500 46) scale(1.120)" stroke="#04160f" stroke-opacity=".88" stroke-width="3.100" fill="none" stroke-linecap="round" stroke-linejoin="round">%s</g>'
SIGNS = {
    "desktop": '<rect x="1" y="3" width="22" height="15" rx="2"/><path d="M8 23h8M12 18v5"/>',
    "documents": '<path d="M4 1h10l6 6v16H4zM8.500 13h7M8.500 18h7"/>',
    "downloads": '<path d="M12 2v14M6 10l6 6 6-6M2 18v4h20v-4"/>',
    "music": '<path d="M9 19V5l12-3v14"/><g fill="#04160f" stroke="none"><ellipse cx="6" cy="19.500" rx="4.600" ry="3.700"/><ellipse cx="18" cy="16.500" rx="4.600" ry="3.700"/></g>',
    "pictures": '<rect x="2" y="2" width="20" height="20" rx="2"/><circle cx="8.500" cy="8.500" r="2"/><path d="m22 16-5-5L6 22"/>',
    "videos": '<rect x="1" y="2" width="22" height="20" rx="3"/><path d="M7 2v20M17 2v20M7 12h10M1 9h6M1 15h6M17 9h6M17 15h6" stroke-width="2.500"/>',
}

# An update: our mark, with an arrow going around it.
UPDATE = """<rect x="3" y="3" width="90" height="90" rx="22" fill="#0e1216" stroke="#39464e" stroke-width="2"/>
<g fill="none" stroke="#2fe39b" stroke-width="4.600" stroke-linecap="round" stroke-linejoin="round"><path d="M77.500 41A30.500 30.500 0 0 0 23.300 30.200M18.500 55A30.500 30.500 0 0 0 72.700 65.800"/><path d="M22.500 21.500v9.300h9.300M73.500 74.500v-9.300h-9.300"/></g>
<g transform="translate(25.700 25) scale(1.400)"><path fill="#f1f5f7" d="M12 5h5v7h6v5h-6v11h-5V17H6v-5h6z"/><path fill="#2fe39b" d="M18 5h6l4-2-3 6h-7z"/></g>"""

# --- The desktop's own icons, in place of KDE's. build.sh puts them there. A folder takes the
# color someone picked in Settings, like KDE's do: "ColorScheme-Accent" is KDE's word for it.
KDE = '<style type="text/css" id="current-color-scheme">.ColorScheme-Accent{color:#2fe39b}</style>'
SHADE = """<linearGradient id="lit" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-opacity=".12"/><stop offset=".38" stop-color="#fff" stop-opacity=".14"/><stop offset=".6" stop-opacity=".1"/><stop offset="1" stop-opacity=".36"/></linearGradient>"""
ANY_FOLDER = f"""<defs>{SHADE}</defs><path d="M8 28a7 7 0 0 1 7-7h20a7 7 0 0 1 5 2l7 7h34a7 7 0 0 1 7 7v20H8z" class="ColorScheme-Accent" fill="currentColor"/><path d="M8 28a7 7 0 0 1 7-7h20a7 7 0 0 1 5 2l7 7h34a7 7 0 0 1 7 7v20H8z" fill-opacity=".48"/>
<path d="M15 38a4 4 0 0 1 4-4h22l5-4h31a4 4 0 0 1 4 4v10H15z" class="ColorScheme-Accent" fill="currentColor"/><path d="M15 38a4 4 0 0 1 4-4h22l5-4h31a4 4 0 0 1 4 4v10H15z" fill="#fff" fill-opacity=".55"/>
<rect x="8" y="39" width="80" height="42" rx="7" class="ColorScheme-Accent" fill="currentColor"/><rect x="8" y="39" width="80" height="42" rx="7" fill="url(#lit)"/><rect x="9" y="40" width="78" height="40" rx="6" fill="none" stroke="#fff" stroke-opacity=".3" stroke-width="2"/>"""
ANY_SIGN = '<g transform="translate(34.500 46) scale(1.120)" stroke="#04160f" stroke-opacity=".88" stroke-width="3.100" fill="none" stroke-linecap="round" stroke-linejoin="round">%s</g>'
TILE = '<rect x="8" y="10" width="80" height="76" rx="14" fill="url(#front)" stroke="url(#rim)" stroke-width="3.400"/>'
SETTINGS = TILE + """<g stroke-linecap="round" stroke-width="6"><path d="M23 33h50M23 48h50M23 63h50" stroke="#1d2930"/><path d="M23 33h32M23 48h12M23 63h24" stroke="#2fe39b"/></g>
<g fill="url(#metal)" stroke="#1d2930" stroke-width="2"><circle cx="57" cy="33" r="7.500"/><circle cx="36" cy="48" r="7.500"/><circle cx="50" cy="63" r="7.500"/></g>"""
TERMINAL = """<rect x="7" y="13" width="82" height="70" rx="10" fill="#10181d" stroke="url(#rim)" stroke-width="3.400"/><path d="M8.500 23a8.500 8.500 0 0 1 8.500-8.500h62a8.500 8.500 0 0 1 8.500 8.500v5h-79z" fill="url(#front)"/>
<g fill="#a9b7c0"><circle cx="18" cy="21.500" r="2.300"/><circle cx="26" cy="21.500" r="2.300"/><circle cx="34" cy="21.500" r="2.300"/></g>
<g fill="none" stroke-width="6.500" stroke-linecap="round" stroke-linejoin="round"><path d="m24 41 13 12-13 12" stroke="#2fe39b"/><path d="M46 66h22" stroke="#e6edf1"/></g>"""
CAMERA = """<g fill="none" stroke="#2fe39b" stroke-width="5.500" stroke-linecap="round" stroke-linejoin="round"><path d="M8 24V14a6 6 0 0 1 6-6h10M72 8h10a6 6 0 0 1 6 6v10M88 72v10a6 6 0 0 1-6 6H72M24 88H14a6 6 0 0 1-6-6V72"/></g>
<path d="M27 32h7l4-7h20l4 7h7a8 8 0 0 1 8 8v24a8 8 0 0 1-8 8H27a8 8 0 0 1-8-8V40a8 8 0 0 1 8-8z" fill="url(#metal)"/><circle cx="48" cy="51" r="14.500" fill="#33414a"/><circle cx="48" cy="51" r="9" fill="#10181d"/><path d="M42.500 49a6 6 0 0 1 5-4" stroke="#2fe39b" stroke-width="2.600" fill="none" stroke-linecap="round"/><circle cx="69" cy="40" r="2.600" fill="#2fe39b"/>"""
FILES = """<rect x="20" y="10" width="56" height="50" rx="5" fill="#e6edf1"/><path d="M29 21h26M29 30h38" stroke="#8d9ca6" stroke-width="4.200" stroke-linecap="round"/>
<path d="M6 41a7 7 0 0 1 7-7h17a7 7 0 0 1 5 2l6 6h42a7 7 0 0 1 7 7v28a8 8 0 0 1-8 8H14a8 8 0 0 1-8-8z" fill="url(#green)"/><path d="M6 48h84v29a8 8 0 0 1-8 8H14a8 8 0 0 1-8-8z" fill="#fff" fill-opacity=".14"/><rect x="34" y="64" width="28" height="6.500" rx="3.250" fill="#04160f" fill-opacity=".88"/>"""
SCREEN = """<rect x="{x}" y="{y}" width="42" height="29" rx="5" fill="url(#rim)"/><rect x="{a}" y="{b}" width="33" height="20" rx="2" fill="#07382a"/><path d="M{c} {d}h16" stroke="#cdd4d8" stroke-width="6" stroke-linecap="round"/>"""


def screen(x, y):
    return SCREEN.format(x=x, y=y, a=x + 4.5, b=y + 4.5, c=x + 13, d=y + 33)


NETWORK = ('<path d="M48 41v11M24 58v-6h48v6" fill="none" stroke="#2fe39b" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>'
           + screen(27, 3) + screen(3, 55) + screen(51, 55))
BIN = """<path d="M20 30h56l-5 52a8 8 0 0 1-8 7H33a8 8 0 0 1-8-7z" fill="url(#top)"/><path d="M35.500 42l2.500 35M48 42v35M60.500 42l-2.500 35" stroke="#2a3237" stroke-width="5.500" stroke-linecap="round"/>
<rect x="14" y="21" width="68" height="11" rx="5.500" fill="url(#front)" stroke="url(#rim)" stroke-width="2.600"/>"""
LID = '<path d="M38 21v-4a5 5 0 0 1 5-5h10a5 5 0 0 1 5 5v4" fill="none" stroke="#a9b7c0" stroke-width="4.500"/>'
PAPER = """<path d="m26 25 3-17 16 3-3 14z" fill="#e6edf1"/><path d="m41 24 6-19 17 6-4 14z" fill="#2fe39b"/><path d="m58 25 4-11 11 4-2 7z" fill="#c3ced5"/>"""

def draw(place, *parts):
    place.parent.mkdir(parents=True, exist_ok=True)
    place.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">{DEFS}{"".join(parts)}</svg>\n', encoding="utf-8")


ICONS = ROOT / "icons/hicolor/scalable/apps"
draw(ICONS / "switchkit-drive-own.svg", DRIVE, SLITS, MARK)
draw(ICONS / "switchkit-drive-data.svg", DRIVE, SLITS)
draw(ICONS / "switchkit-drive-windows.svg", DRIVE, SLITS, WINDOW)
draw(ICONS / "switchkit-drive-locked.svg", DRIVE, LOCK)
draw(ICONS / "switchkit-drive-usb.svg", USB)
# The sign of USB, small, on the front of a drive in a case.
PLUG = """<g fill="none" stroke="#2fe39b" stroke-width="3.200" stroke-linecap="round" stroke-linejoin="round"><path d="M48 47V25M48 41l-8-5v-5M48 37l8-4v-4"/></g><path d="m48 19 4.500 6.500h-9z" fill="#2fe39b"/><circle cx="40" cy="29.500" r="2.900" fill="#2fe39b"/><rect x="53.300" y="24.500" width="5.400" height="5.400" fill="#2fe39b"/><circle cx="48" cy="47" r="3.200" fill="#2fe39b"/>"""
BADGE = '<rect x="33" y="15.500" width="30" height="36" rx="5" fill="#0e1216"/>'
draw(ICONS / "switchkit-drive-external.svg", DRIVE, SLITS, '<g transform="translate(48 35) scale(.74) translate(-48 -33.500)">', BADGE, PLUG, "</g>")
draw(ICONS / "switchkit-pc.svg", PC)
draw(ICONS / "switchkit-update.svg", UPDATE)
for name, sign in SIGNS.items():
    draw(ROOT / f"switchkit/welcome/folders/{name}.svg", FOLDER, SIGN % sign)

DESK = ROOT / "switchkit/art/icons"
HOUSE = '<path d="M3 11 12 3l9 8M5.500 9.500V21h13V9.500M10 21v-6h4v6"/>'
PEOPLE = '<circle cx="9" cy="8" r="3.500"/><path d="M2.500 20c0-4 2.800-6.500 6.500-6.500s6.500 2.500 6.500 6.500M16 5a3.500 3.500 0 0 1 0 6.500M18 14c2.200.9 3.500 3 3.500 6"/>'
STENCIL = '<path d="M4 3v17h17zM8.500 13v2.800h2.800z"/>'
draw(DESK / "folder.svg", KDE, ANY_FOLDER)
for names, sign in (("user-home", HOUSE), ("user-desktop", SIGNS["desktop"]), ("folder-documents", SIGNS["documents"]), ("folder-download folder-downloads", SIGNS["downloads"]),
                    ("folder-music", SIGNS["music"]), ("folder-pictures folder-image", SIGNS["pictures"]), ("folder-videos folder-video", SIGNS["videos"]),
                    ("folder-public folder-publicshare", PEOPLE), ("folder-templates", STENCIL)):
    for name in names.split():
        draw(DESK / f"{name}.svg", KDE, ANY_FOLDER, ANY_SIGN % sign)
for names, parts in (("computer", [PC]), ("network-workgroup", [NETWORK]), ("preferences-system systemsettings", [SETTINGS]), ("user-trash", [LID, BIN]), ("user-trash-full", [PAPER, BIN]),
                     ("system-file-manager", [FILES]), ("utilities-terminal", [TERMINAL]), ("spectacle", [CAMERA]), ("drive-harddisk", [DRIVE, SLITS]), ("drive-harddisk-root", [DRIVE, SLITS, MARK]),
                     ("drive-removable-media-usb drive-removable-media-usb-pendrive", [USB])):
    for name in names.split():
        draw(DESK / f"{name}.svg", *parts)

# The same objects on a dark, rounded glass tile, for the Mac layout. An icon theme of its own,
# so it comes and goes with the layout. Only for large icons: in the lists inside Files, 16 to
# 32 pixels, the tile would make them too small, and there the ones above stay.
GLASS = """<defs><linearGradient id="glass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3c454b"/><stop offset=".45" stop-color="#22292d"/><stop offset="1" stop-color="#14191c"/></linearGradient>
<radialGradient id="shine" cx=".5" cy="0" r=".6"><stop offset="0" stop-color="#fff" stop-opacity=".42"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>
<rect x="2" y="2" width="92" height="92" rx="22" fill="url(#glass)"/><rect x="2" y="2" width="92" height="30" rx="22" fill="url(#shine)"/><rect x="3" y="3" width="90" height="90" rx="21" fill="none" stroke="#8b979e" stroke-opacity=".5" stroke-width="2"/>"""
MAC = ROOT / "icons/switchkit-mac"


def tiled(place, *parts, small=.7):
    draw(place, KDE, GLASS, f'<g transform="translate({48 - 48 * small:.2f} {48 - 48 * small:.2f}) scale({small})">', *parts, "</g>")


for name, sign in {"folder": None, "user-home": HOUSE, "user-desktop": SIGNS["desktop"], "folder-documents": SIGNS["documents"], "folder-download": SIGNS["downloads"],
                   "folder-downloads": SIGNS["downloads"], "folder-music": SIGNS["music"], "folder-pictures": SIGNS["pictures"], "folder-image": SIGNS["pictures"],
                   "folder-videos": SIGNS["videos"], "folder-video": SIGNS["videos"],
                   "folder-public": PEOPLE, "folder-publicshare": PEOPLE, "folder-templates": STENCIL}.items():
    tiled(MAC / f"places/{name}.svg", ANY_FOLDER, *([ANY_SIGN % sign] if sign else []), small=.8)
for group, names, parts, small in (
        ("devices", "computer", [PC], .72), ("places", "network-workgroup", [NETWORK], .68), ("places", "user-trash", [LID, BIN], .7), ("places", "user-trash-full", [PAPER, BIN], .7),
        ("apps", "preferences-system systemsettings", [SETTINGS.removeprefix(TILE)], 1.02), ("apps", "system-file-manager", [FILES], .72), ("apps", "utilities-terminal", [TERMINAL], .74),
        ("apps", "spectacle", [CAMERA], .72), ("devices", "drive-harddisk", [DRIVE, SLITS], .8), ("devices", "drive-harddisk-root", [DRIVE, SLITS, MARK], .8),
        ("devices", "drive-removable-media-usb drive-removable-media-usb-pendrive", [USB], .74)):
    for name in names.split():
        tiled(MAC / f"{group}/{name}.svg", *parts, small=small)
(MAC / "index.theme").write_text("""[Icon Theme]
Name=@DISTRO@ rounded
Comment=The icons of the Mac layout. Our own design
Inherits=breeze-dark,breeze,hicolor
Example=folder
Directories=apps,places,devices
""" + "".join(f"""
[{one}]
Size=64
MinSize=40
MaxSize=512
Type=Scalable
Context={what}
""" for one, what in (("apps", "Applications"), ("places", "Places"), ("devices", "Devices"))), encoding="utf-8")

# The Power button: a rev counter. The green fills up with each gear, and Track has the redline.
# The arc and the needle are thicker than on a real one, because it sits in the taskbar at 22 pixels.
import math  # noqa: E402
GAUGE = """<defs><linearGradient id="arc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5ff5bd"/><stop offset="1" stop-color="#14a873"/></linearGradient>
<radialGradient id="dial" cx=".5" cy=".3" r=".8"><stop offset="0" stop-color="#2d353a"/><stop offset="1" stop-color="#0c1114"/></radialGradient></defs>
<circle cx="48" cy="48" r="46" fill="url(#rim)"/><circle cx="48" cy="48" r="42" fill="url(#dial)"/>"""


def arc(start, end, color):
    """Part of the ring, in degrees from straight up, to the right."""
    def spot(turn):
        return f"{48 + 31 * math.sin(math.radians(turn)):.2f} {48 - 31 * math.cos(math.radians(turn)):.2f}"
    return (f'<path d="M{spot(start)}A31 31 0 {int(end - start > 180)} 1 {spot(end)}" fill="none" stroke="{color}" stroke-width="10.500" stroke-linecap="round"/>')


def needle(turn):
    return (f'<g transform="rotate({turn} 48 48)"><path d="M48 48V26" stroke="#0a0f12" stroke-width="15" stroke-linecap="round"/><path d="M48 48V26" stroke="#f4f7f9" stroke-width="9.500" stroke-linecap="round"/></g>'
            '<circle cx="48" cy="48" r="11" fill="#0a0f12"/><circle cx="48" cy="48" r="8" fill="url(#rim)"/>')


FROM, TO, EMPTY = -132, 132, "#46535a"
for name, turn in (("cruise", -75), ("street", 0), ("track", 75)):
    ring = arc(FROM, TO, EMPTY) + (arc(98, TO, "#f23b45") if name == "track" else "") + arc(FROM, turn, "url(#arc)")
    draw(ICONS.parent / f"status/switchkit-power-{name}.svg", GAUGE, ring, needle(turn))
draw(ICONS.parent / "status/switchkit-power-auto.svg", GAUGE, arc(FROM, TO, "url(#arc)"),
     '<path d="M35 63 48 31 61 63M40 53h16" fill="none" stroke="#f4f7f9" stroke-width="8.500" stroke-linecap="round" stroke-linejoin="round"/>')
