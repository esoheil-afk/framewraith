#!/usr/bin/env python3
"""Two tiny translations, from English to English, for the names in title bars.

KDE writes a program's own name behind the title: "Home - Dolphin". The name goes through
KDE's translations, so this makes it "Home - Files". The credits stay in the About windows.
Usage: names.py FOLDER
"""
import struct
import sys
from pathlib import Path

HEADER = "Content-Type: text/plain; charset=UTF-8\nLanguage: en_US\n"
NAMES = {
    "dolphin": {"": HEADER, "Dolphin": "Files"},
    "konsole": {"": HEADER, "@title\x04Konsole": "Terminal", "Konsole": "Terminal"},
}


def catalog(words):
    """The .mo format: a header, a table of the words, a table of the answers, then the text."""
    pairs = sorted((k.encode(), v.encode()) for k, v in words.items())
    at = 28 + 16 * len(pairs)
    tables, text = [b"", b""], b""
    for side in (0, 1):
        for pair in pairs:
            tables[side] += struct.pack("<II", len(pair[side]), at + len(text))
            text += pair[side] + b"\0"
    return struct.pack("<7I", 0x950412DE, 0, len(pairs), 28, 28 + 8 * len(pairs), 0, 0) + tables[0] + tables[1] + text


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=True)
    for name, words in NAMES.items():
        (folder / f"{name}.mo").write_bytes(catalog(words))
