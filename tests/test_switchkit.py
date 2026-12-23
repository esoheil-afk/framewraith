import importlib.util
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from importlib.machinery import SourceFileLoader
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SYS = ROOT / "system_files"


def load(name, path):
    loader = SourceFileLoader(name, str(path))
    module = importlib.util.module_from_spec(importlib.util.spec_from_loader(name, loader))
    loader.exec_module(module)
    return module


openexe = load("openexe", SYS / "usr/bin/switchkit-open-exe")
portal = load("portal", ROOT / "build_files/patch-portal.py")
os.environ["SWITCHKIT_LAYOUTS"] = str(SYS / "usr/share/switchkit/layouts")
switchkit = load("switchkit", SYS / "usr/bin/switchkit")
APPS = json.loads((SYS / "usr/share/switchkit/apps.json").read_text())["apps"]


class OpenExe(unittest.TestCase):
    def test_known_installers(self):
        for filename, expected in {
            "hwi_832.exe": "HWiNFO", "HWiNFO64.exe": "HWiNFO", "cpu-z_2.15-en.exe": "CPU-Z",
            "SteamSetup.exe": "Steam", "ChromeSetup.exe": "Google Chrome",
            "EpicInstaller-17.2.0.msi": "Epic Games or GOG", "vlc-3.0.21-win64.exe": "VLC",
            "DiscordSetup.exe": "Discord", "OfficeSetup.exe": "Microsoft Office",
        }.items():
            with self.subTest(filename):
                self.assertEqual(openexe.find(filename, APPS)["name"], expected)

    def test_unknown_goes_to_bottles(self):
        for filename in ("setup.exe", "MyTool.exe", "game-steam-fix.exe"):
            self.assertIsNone(openexe.find(filename, APPS))

    def test_entries_are_complete(self):
        recipes = (SYS / "usr/share/ublue-os/just/70-switchkit.just").read_text()
        for app in APPS:
            self.assertEqual(len({"flatpak", "installed", "ujust"} & app.keys()), 1, app["name"])
            if "ujust" in app:
                self.assertRegex(recipes, rf"(?m)^{app['ujust']}\b")


class How(unittest.TestCase):
    how = load("how", SYS / "usr/bin/how")
    entries = json.loads((SYS / "usr/share/switchkit/commands.json").read_text())

    def test_plain_questions(self):
        for question, expected in {
            "how do I copy files to another computer": "scp ", "what is my ip address": "ip ",
            "flush dns": "resolvectl", "undo an update": "brh", "how much memory is free": "free",
            "which graphics card do I have": "lspci", "extract a zip": "unzip",
        }.items():
            with self.subTest(question):
                self.assertTrue(self.how.search(question, self.entries)[0]["cmd"].startswith(expected))

    def test_nonsense_finds_nothing(self):
        self.assertEqual(self.how.search("purple elephants", self.entries), [])


class Layouts(unittest.TestCase):
    def test_every_layout_clears_panels_first(self):
        for name in switchkit.BUTTONS:
            script = switchkit.script_for(name)
            self.assertLess(script.index("remove()"), script.index("new Panel"))


class Portal(unittest.TestCase):
    ours = (SYS / "usr/share/switchkit/portal/switching.yml").read_text()
    upstream = 'title: Bazzite Portal\nscreens:\n  - title: "Welcome!"\n    actions: []\n'

    def test_inserted_first_and_only_once(self):
        once = portal.patch(self.upstream, self.ours, "Testo")
        data = yaml.safe_load(once)
        self.assertEqual(data["title"], "Testo Welcome")
        self.assertEqual([s["title"] for s in data["screens"]], ["Switching to Testo", "Privacy and Security", "Welcome!"])
        self.assertEqual(portal.patch(once, self.ours, "Testo"), once)

    def test_fails_loudly_if_upstream_changes(self):
        with self.assertRaises(ValueError):
            portal.patch("title: x\npages: []\n", self.ours, "Testo")

    def test_portal_only_calls_recipes_that_exist(self):
        recipes = (SYS / "usr/share/ublue-os/just/70-switchkit.just").read_text()
        for name in re.findall(r"ujust ([a-z-]+)", self.ours):
            self.assertRegex(recipes, rf"(?m)^{name}\b")


class Branding(unittest.TestCase):
    def test_renames_but_keeps_id(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for d in ("usr/lib", "usr/share/ublue-os", "etc/xdg"):
                (root / d).mkdir(parents=True)
            (root / "usr/lib/os-release").write_text('NAME="Bazzite"\nID=bazzite\nPRETTY_NAME="Bazzite"\n')
            info = root / "usr/share/ublue-os/image-info.json"
            info.write_text('{"image-name":"bazzite","image-branch":"stable","base-image-name":"kinoite"}')
            shutil.copy(ROOT / "distro.env", root / "distro.env")
            subprocess.run(["bash", str(ROOT / "build_files/branding.sh")], check=True, capture_output=True,
                           env={**os.environ, "ROOT": tmp, "ENV_FILE": f"{tmp}/distro.env",
                                "IMAGE_NAME": "framewraith", "IMAGE_VENDOR": "someone"})
            text = (root / "usr/lib/os-release").read_text()
            self.assertIn("ID=bazzite\n", text)
            self.assertNotIn('NAME="Bazzite"', text)
            data = json.loads(info.read_text())
            self.assertEqual(data["image-ref"], "ostree-unverified-registry:ghcr.io/someone/framewraith")
            self.assertEqual(data["image-name"], "framewraith-nvidia")
            self.assertEqual(data["base-image-name"], "kinoite")


if __name__ == "__main__":
    unittest.main()
