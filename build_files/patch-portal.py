#!/usr/bin/env python3
"""Insert our screen at the top of Bazzite's welcome portal config.

Works on text, not parsed YAML, so upstream's comments and layout survive.
Fails the build if upstream changes shape, instead of shipping a broken portal.
"""
import re
import sys


# Left out of upstream's page: AI apps (ours are opt-in, in their own folder) and
# Bazzite's support channels, which can't help with things we changed.
UNWANTED = ("antigravity-linux", "lm-studio", "bazzite-discord", "bazzite-discourse", "reddit",
            # These move the PC to Bazzite's own images, which aren't ours.
            "rebase-bazzite-stable", "rebase-bazzite-testing", "verify-image")
AI_WORDS = re.compile(r"\bAI\b|\bLLMs?\b|ChatGPT|Copilot|Claude|Gemini|Ollama", re.I)


def drop_unwanted(text: str) -> str:
    """Removes whole entries, from their '- id:' line to the next one."""
    parts = re.split(r"(?m)^(?=      - id: |  - title: )", text)
    kept = []
    for part in parts:
        found = re.match(r"      - id: [\"']?([^\"'\n]+)", part)
        if found and (found.group(1) in UNWANTED or AI_WORDS.search(part)):
            print(f"Left out of the welcome page: {found.group(1)}")
            continue
        kept.append(part)
    return "".join(kept)


def patch(upstream: str, ours: str, name: str) -> str:
    if len(re.findall(r"^screens:\s*$", upstream, flags=re.M)) != 1:
        raise ValueError("expected exactly one top-level 'screens:' line")
    ours = ours.replace("@DISTRO@", name).rstrip("\n") + "\n"
    if ours in upstream:
        return upstream
    upstream = drop_unwanted(upstream).replace("Get to know Bazzite", f"{name} is built on Bazzite")
    upstream = upstream.replace('title: "Welcome!"', 'title: "Help and Apps"')
    upstream = upstream.replace('title: "Manage Bazzite"', f'title: "Manage {name}"')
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
