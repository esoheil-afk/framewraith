#!/usr/bin/env python3
"""Insert our screen at the top of Bazzite's welcome portal config.

Works on text, not parsed YAML, so upstream's comments and layout survive.
Fails the build if upstream changes shape, instead of shipping a broken portal.
"""
import re
import sys


def patch(upstream: str, ours: str, name: str) -> str:
    if len(re.findall(r"^screens:\s*$", upstream, flags=re.M)) != 1:
        raise ValueError("expected exactly one top-level 'screens:' line")
    ours = ours.replace("@DISTRO@", name).rstrip("\n") + "\n"
    if ours in upstream:
        return upstream
    out = re.sub(r"^screens:\s*\n", lambda m: "screens:\n" + ours, upstream, count=1, flags=re.M)
    return re.sub(r"^title: .*$", lambda m: f"title: {name} Welcome", out, count=1, flags=re.M)


if __name__ == "__main__":
    target, screen, name = sys.argv[1:4]
    with open(target, encoding="utf-8") as f:
        text = f.read()
    with open(screen, encoding="utf-8") as f:
        ours = f.read()
    with open(target, "w", encoding="utf-8") as f:
        f.write(patch(text, ours, name))
