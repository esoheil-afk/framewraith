#!/usr/bin/env python3
"""Watches what Framewraith is built on, and says so early when something was
renamed, moved, removed or went quiet. Runs on GitHub every morning.

  tools/upstream.py FOLDER          print what it found, as JSON
  tools/upstream.py FOLDER --fix    also put the new names of renamed apps in FOLDER

An app that Flathub itself lists under a new name is fixed by itself, on the test
branch only. A system or project that moved to another owner is never followed by
itself: somebody could take over an old name, and it would reach every PC.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

FEDORA = "45"   # what we build on now
IMAGES = ("ublue-os/bazzite-nvidia-open", "ublue-os/bazzite")
# Projects we depend on, and what for.
PROJECTS = {"ublue-os/bazzite": "the system underneath and the ISO's installer",
            "ublue-os/titanoboa": "how the ISO is put together",
            "rfrench3/bazzite-updater": "the Updates window",
            "PowerShell/PowerShell": "PowerShell on the Apps page",
            "goproslowyo/ovt-wayland": "copy and paste with VMware, planned for 0.8",
            "cisagov/kev-data": "which vulnerabilities are used in attacks, for the Security page"}
PLACES = {"Website": "https://framewraith.com/", "Download": "https://dl.framewraith.com/framewraith.iso.sha256",
          "The server for \"The address websites see\"": "https://ipv4.icanhazip.com",
          "Epic's launcher": "https://launcher.epicgames.com/"}
APP_FILES = ("system_files/usr/libexec/switchkit/install-flatpaks", "system_files/usr/share/switchkit/apps.json",
             "system_files/usr/share/switchkit/welcome/pages.json")


def get(url, headers=None, method="GET"):
    request = urllib.request.Request(url, headers={"User-Agent": "framewraith-upstream-watch", **(headers or {})}, method=method)
    with urllib.request.urlopen(request, timeout=40) as answer:
        return answer.read(), answer.headers


def days_since(text):
    return (datetime.now(timezone.utc) - datetime.fromisoformat(text.replace("Z", "+00:00"))).days


def image_note(name, created, version, fedora=FEDORA):
    """What the age and version of a base system mean for us."""
    release = version.split(".")[0]
    if days_since(created) > 21:
        return "problem", f"`{name}` had no new version for {days_since(created)} days. Our updates would bring nothing new."
    if release.isdigit() and release != fedora:
        return "look", f"`{name}` moved from Fedora {fedora} to {release}. Test before the weekly build brings it to PCs."
    return "ok", f"`{name}`: {version}, {days_since(created)} days old"


def image(name):
    token = json.loads(get(f"https://ghcr.io/token?scope=repository:{name}:pull")[0])["token"]
    accept = {"Authorization": f"Bearer {token}", "Accept": ", ".join((
        "application/vnd.oci.image.index.v1+json", "application/vnd.docker.distribution.manifest.list.v2+json",
        "application/vnd.oci.image.manifest.v1+json", "application/vnd.docker.distribution.manifest.v2+json"))}
    manifest = json.loads(get(f"https://ghcr.io/v2/{name}/manifests/stable", accept)[0])
    if "manifests" in manifest:
        one = next(m for m in manifest["manifests"] if m.get("platform", {}).get("architecture") == "amd64")
        manifest = json.loads(get(f"https://ghcr.io/v2/{name}/manifests/{one['digest']}", accept)[0])
    config = json.loads(get(f"https://ghcr.io/v2/{name}/blobs/{manifest['config']['digest']}", accept)[0])
    labels = config.get("config", {}).get("Labels") or {}
    return image_note(name, labels.get("org.opencontainers.image.created") or config["created"], labels.get("org.opencontainers.image.version", "?"))


def project_note(name, why, data):
    if data["full_name"].lower() != name.lower():
        return "problem", f"`{name}` is now `{data['full_name']}` ({why}). Check who runs it before changing the name in our files."
    if data["archived"]:
        return "problem", f"`{name}` was closed by its owners ({why}). It needs a replacement."
    if days_since(data["pushed_at"]) > 90:
        return "look", f"`{name}` had no change for {days_since(data['pushed_at'])} days ({why})."
    return "ok", f"`{name}`: last change {days_since(data['pushed_at'])} days ago"


def project(name, why):
    token = os.environ.get("GH_TOKEN")
    return project_note(name, why, json.loads(get(f"https://api.github.com/repos/{name}", {"Authorization": f"Bearer {token}"} if token else {})[0]))


def our_apps(folder):
    text = (folder / APP_FILES[0]).read_text()
    found = {i for ids in re.findall(r'^\s*\[[\w-]+\]="([^"]+)"', text, re.M) for i in ids.split()}
    found |= {a["flatpak"] for a in json.loads((folder / APP_FILES[1]).read_text())["apps"] if a.get("flatpak")}
    return sorted(found)


def renamed(apps, moves):
    """Flathub's list goes from the new name to the old ones."""
    old = {was: now for now, ones in moves.items() for was in ones}
    return {app: old[app] for app in apps if app in old}


def rename(folder, names):
    for file in APP_FILES:
        path = folder / file
        text = before = path.read_text()
        for was, now in names.items():
            text = re.sub(rf"(?<![\w.-]){re.escape(was)}(?![\w.-])", now, text)
        if text != before:
            path.write_text(text)


def apps(folder, fix):
    ours = our_apps(folder)
    moves = renamed(ours, json.loads(get("https://flathub.org/api/v2/eol/rebase")[0]))
    out = [("fixed" if fix else "look", f"Flathub renamed `{was}` to `{now}`." + (" Changed on the test branch, to go out with the next version." if fix else ""))
           for was, now in moves.items()]
    if fix and moves:
        rename(folder, moves)
    for app in ours:
        if app in moves:
            continue
        try:
            get(f"https://flathub.org/api/v2/appstream/{app}")
        except urllib.error.HTTPError as problem:
            if problem.code == 404:
                out.append(("problem", f"`{app}` is no longer on Flathub. Its card needs another app, or has to go."))
            else:
                raise
    return out or [("ok", f"All {len(ours)} apps are on Flathub under the same names")]


def installer(folder):
    pinned = re.search(r"^BAZZITE_COMMIT=(\w+)", (folder / "installer/prepare.sh").read_text(), re.M)[1]
    token = os.environ.get("GH_TOKEN")
    data = json.loads(get(f"https://api.github.com/repos/ublue-os/bazzite/compare/{pinned}...HEAD",
                          {"Authorization": f"Bearer {token}"} if token else {})[0])
    changed = [f["filename"] for f in data.get("files", []) if f["filename"].startswith("installer/")]
    if changed:
        return "look", f"Bazzite changed its installer since the version we use ({len(changed)} files). Ours keeps working. Look at it before the next ISO."
    return "ok", "The ISO's installer is the same as Bazzite's newest"


def place(name, url):
    get(url)
    return "ok", f"{name} answers"


def check(folder, fix=False):
    """Every check on its own, so one that can't be reached doesn't hide the others."""
    out = []
    jobs = [(name, lambda n=name: image(n)) for name in IMAGES]
    jobs += [(name, lambda n=name, w=why: project(n, w)) for name, why in PROJECTS.items()]
    jobs += [("Flathub", lambda: apps(folder, fix)), ("Installer", lambda: installer(folder))]
    jobs += [(name, lambda n=name, u=url: place(n, u)) for name, url in PLACES.items()]
    for name, job in jobs:
        try:
            found = job()
        except urllib.error.HTTPError as problem:
            gone = problem.code in (401, 403, 404) and name in IMAGES or problem.code == 404
            found = ("problem", f"`{name}` is gone, or no longer public (answer {problem.code}).") if gone else \
                    ("unknown", f"{name} couldn't be checked today (answer {problem.code})")
        except (OSError, KeyError, TypeError, ValueError, StopIteration) as problem:
            found = ("unknown", f"{name} couldn't be checked today ({type(problem).__name__})")
        out += found if isinstance(found, list) else [found]
    return [{"kind": kind, "text": text} for kind, text in out]


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    print(json.dumps(check(Path(sys.argv[1]), "--fix" in sys.argv), indent=1))
