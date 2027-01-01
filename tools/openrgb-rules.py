#!/usr/bin/env python3
"""The USB devices that a newer OpenRGB knows and Fedora's permission list doesn't.

Fedora's openrgb-udev-rules is from 1.0 rc2. Devices added after that stay hidden: the app runs, but it
isn't allowed to touch them (Sam's water cooler, January 1, 2027). OpenRGB can print the whole list itself,
with --print-udev-rules, but it can't run while our system is built. So this reads its code.

  tools/openrgb-rules.py OLD NEW > system_files/usr/lib/udev/rules.d/61-openrgb-newer.rules

OLD and NEW are two folders with OpenRGB's code: the version that Fedora has, and the one on Flathub.
Once Fedora has the newer one, delete that file and this tool.
"""
import pathlib
import re
import sys

NUMBER = re.compile(r"#define\s+(\w+)\s+\(?(0x[0-9A-Fa-f]+)\)?")
DEVICE = re.compile(r'^\s*REGISTER_\w*DETECTOR\w*\s*\(\s*"([^"]*)"\s*,\s*\w+\s*,\s*(\w+)\s*,\s*(\w+)', re.M)


def devices(root):
    root = pathlib.Path(root)
    everywhere, out = {}, {}
    for header in root.glob("**/*.h"):
        for name, number in NUMBER.findall(header.read_text(errors="replace")):
            everywhere.setdefault(name, number)
    for code in sorted((root / "Controllers").glob("**/*.cpp")):
        text = code.read_text(errors="replace")
        if "REGISTER_" not in text:
            continue
        here = dict(NUMBER.findall(text))
        for include in re.findall(r'#include "([^"]+)"', text):
            for header in code.parent.rglob(pathlib.Path(include).name):
                for name, number in NUMBER.findall(header.read_text(errors="replace")):
                    here.setdefault(name, number)
        for name, *ids in DEVICE.findall(text):
            ids = [one if one.startswith("0x") else here.get(one) or everywhere.get(one) for one in ids]
            if None not in ids:   # "any device of this maker" is left out on purpose
                out.setdefault(tuple(f"{int(one, 16):04x}" for one in ids), name)
    return out


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    old, new = devices(sys.argv[1]), devices(sys.argv[2])
    print("# Devices that OpenRGB learned after the version of Fedora's list. Made by tools/openrgb-rules.py")
    for (vendor, product), name in sorted(new.items(), key=lambda one: one[1].lower()):
        if (vendor, product) not in old:
            print(f'# {name}\nSUBSYSTEMS=="usb|hidraw", ATTRS{{idVendor}}=="{vendor}", ATTRS{{idProduct}}=="{product}", TAG+="uaccess"')
