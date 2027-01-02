import configparser
import gzip
import hashlib
import importlib.util
import io
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import threading
import time
import types
import time
import unittest
import unittest.mock
import xml.dom.minidom
import xml.etree.ElementTree as ET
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
os.environ["SWITCHKIT_SHARE"] = str(SYS / "usr/share/switchkit")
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
            "how do I copy files to another computer": "scp ", "what is my ip address": "network",
            "flush dns": "resolvectl", "undo an update": "brh", "how much memory is free": "memory", "how full is my disk": "space",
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

    def test_our_window_frame(self):
        frame = SYS / "usr/share/aurorae/themes/switchkit"
        with tempfile.TemporaryDirectory() as temp:
            def ends_up(name, had):
                said, out = {"theme": had}, types.SimpleNamespace(stdout=had + "\n", returncode=0)

                def run(command, **_more):
                    if command[0] == "kwriteconfig6":
                        said[command[-2]] = command[-1]
                    return out
                with unittest.mock.patch.object(switchkit, "FRAME", frame), unittest.mock.patch.object(switchkit.subprocess, "run", run), \
                        unittest.mock.patch.object(switchkit, "call"), unittest.mock.patch.dict(os.environ, {"XDG_DATA_HOME": temp}):
                    switchkit.set_frame(name)
                return said["theme"]
            ours = switchkit.OWN_FRAME["theme"]
            self.assertEqual([ends_up(*one) for one in (("windows", ""), ("classic", "Breeze"), ("mac", ours), ("mac", ""), ("mac", "Oxygen"), ("windows", "Oxygen"), ("windows", ours))],
                             [ours, ours, ours, ours, "Oxygen", "Oxygen", ours])
            # Without this copy, going back to an older version would leave windows without a title bar.
            copy = Path(temp, "aurorae/themes/switchkit")
            self.assertEqual({one.name: one.read_bytes() for one in copy.iterdir()}, {one.name: one.read_bytes() for one in frame.iterdir()})


class Portal(unittest.TestCase):
    ours = (SYS / "usr/share/switchkit/portal/switching.yml").read_text()
    upstream = 'title: Bazzite Portal\nscreens:\n  - title: "Welcome!"\n    actions: []\n'

    def test_inserted_first_and_only_once(self):
        once = portal.patch(self.upstream, self.ours, "Testo")
        data = yaml.safe_load(once)
        self.assertEqual(data["title"], "Testo Tools")
        self.assertEqual([s["title"] for s in data["screens"]], ["Switching to Testo", "Privacy and Security", "Help and Apps"])
        self.assertEqual(portal.patch(once, self.ours, "Testo"), once)

    def test_fails_loudly_if_upstream_changes(self):
        with self.assertRaises(ValueError):
            portal.patch("title: x\npages: []\n", self.ours, "Testo")

    def test_portal_only_calls_recipes_that_exist(self):
        recipes = (SYS / "usr/share/ublue-os/just/70-switchkit.just").read_text()
        for name in set(re.findall(r"ujust ([a-z-]+)", self.ours)):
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


class BootScreen(unittest.TestCase):
    def test_one_pulsing_logo_and_a_bar(self):
        text = ("[two-step]\nImageDir=/usr/share/plymouth/themes/spinner\nTitleVerticalAlignment=.382\nVerticalAlignment=.7\n"
                "ProgressBarBackgroundColor=0x606060\nProgressBarForegroundColor=0xffffff\n\n[boot-up]\nUseEndAnimation=false\n"
                "UseFirmwareBackground=true\n\n[shutdown]\nUseEndAnimation=false\n")
        with tempfile.TemporaryDirectory() as root:
            for name in ("spinner", "bgrt"):
                folder = Path(root) / "usr/share/plymouth/themes" / name
                folder.mkdir(parents=True)
                (folder / f"{name}.plymouth").write_text(text)
            circle = folder.parent / "spinner"
            for old in ("throbber-0001.png", "throbber-0099.png", "watermark.png"):
                (circle / old).write_text("old")
            subprocess.run(["bash", str(ROOT / "build_files/boot-screen.sh")], check=True,
                           env={**os.environ, "ROOT": root, "ENV_FILE": str(ROOT / "distro.env")})
            theme = configparser.ConfigParser(strict=True)
            theme.optionxform = str
            theme.read(folder / "bgrt.plymouth")
            self.assertEqual(sorted(p.name for p in circle.glob("*.png")), [f"throbber-{n:04d}.png" for n in range(1, 46)])
        self.assertEqual(theme["boot-up"]["UseProgressBar"], "true")
        self.assertEqual(theme["boot-up"]["UseFirmwareBackground"], "false")
        self.assertEqual(theme["boot-up"]["SubTitle"], "Starting Framewraith")
        self.assertEqual(theme["reboot"]["SubTitle"], "Restarting")
        self.assertEqual(theme["shutdown"]["SubTitle"], "Shutting down")
        self.assertEqual(theme["two-step"]["ProgressBarForegroundColor"], "0x2fe39b")
        self.assertNotIn("UseProgressBar", theme["shutdown"])
        # From top to bottom: the logo, the text, the bar, and on the ISO a note. None of them touch.
        at = {key: float(theme["two-step"][key]) for key in ("VerticalAlignment", "TitleVerticalAlignment", "ProgressBarVerticalAlignment")}
        tall = {f: int.from_bytes(f.read_bytes()[20:24], "big") for f in
                (ROOT / "build_files/brand/pulse/throbber-0001.png", ROOT / "installer/live/art/boot-logo.png")}
        logo, note = tall.values()
        for screen in (768, 800, 1080, 1440):
            middle, title, bar = (screen * value for value in at.values())
            self.assertGreater(title - (middle + logo / 2), 15)
            self.assertGreater(bar - title, 40)
            self.assertGreater((screen - note) * .96 - bar, 15)

    def test_black_screen_draws_the_name(self):
        out = subprocess.run(["bash", str(ROOT / "system_files/usr/libexec/switchkit/boot-text"), "Framewraith", "One more."],
                             check=True, capture_output=True, text=True).stdout
        drawn = [line for line in out.splitlines() if "#" in line]
        self.assertEqual(len(drawn), 5)
        for line in out.splitlines():
            # Fits the smallest screen.
            self.assertRegex(line, r"^  (clear|set color_normal=[a-z-]+/black|echo( '[^']{0,79}')?|if \[ \"\$shim_lock\" = \"y\" \]; then echo \"[^\"]{0,79}\"; fi)$")
        # It's all drawn before anything has loaded, so nothing may claim to be finished.
        self.assertNotRegex(out.lower(), r"\b(done|complete|completed|ready|finished|secured|verified)\b")


class MinutesLeft(unittest.TestCase):
    """Replays real installs, with the apps copied while the system is set up (since 0.8).
    0.5 said "87 minutes left" two minutes before the end, and 0.7.4 said 7 with 4 to go."""
    G = 13e9
    # Name: start, points of the copy (seconds, bytes), setting up, account, apps, finish, how far off it may be
    INSTALLS = {
        "0.5 on the laptop": (11, [[0, 0], [160, G], [221, G]], 102, 7, 77, 45, 70),
        "0.6 on the laptop": (11, [[0, 0], [37, 1.6e9], [59, 2.9e9], [165, G], [191, G]], 81, 6, 60, 57, 70),
        "0.7.4 on the desktop": (8, [[0, 0], [190, G], [211, G]], 50, 7, 40, 25, 70),
        "0.7.4 on GitHub": (22, [[0, 0], [9, .22e9], [98, 2.3e9], [199, 5e9], [299, 7.9e9], [399, 10.3e9], [480, 12.8e9], [486, G]], 45, 15, 113, 35, 200),
        "a PC three times as slow": (33, [[0, 0], [111, 1.6e9], [177, 2.9e9], [495, G], [573, G]], 243, 18, 180, 171, 450),
    }
    REPLAY = """const { estimator } = require(process.argv[1]);
        const [wait, points, deploy, setup, apps, finish] = JSON.parse(process.argv[2]), G = 13e9, A = 6.5e9;
        const copied = s => { const i = points.findIndex(p => p[0] > s); if (i < 0) return G;
            const [a, b] = [points[i - 1], points[i]]; return a[1] + (b[1] - a[1]) * (s - a[0]) / (b[0] - a[0]); };
        const c = points[points.length - 1][0], d = wait + c, e = Math.max(deploy + setup, apps), end = d + e + finish;
        const at = s => s < wait ? {phase: "waiting"} : s < d ? {phase: "copy", total: G, done: copied(s - wait)} :
            s < d + deploy ? {phase: "deploy"} : s < d + deploy + setup ? {phase: "setup"} :
            s < d + e ? {phase: "apps", total: A, done: A * (s - d) / apps} : {phase: "finish"};
        let t = 0, off = 0, when = 0; const say = estimator(() => t);
        for (; t < end; t++) { const rest = say(at(t)).rest; if (rest !== null && Math.abs(rest - (end - t)) > Math.abs(off)) { off = rest - (end - t); when = t; } }
        console.log(off, when, end);"""

    def test_real_installs(self):
        for name, (*install, limit) in self.INSTALLS.items():
            out = subprocess.run(["node", "-e", self.REPLAY, str(ROOT / "installer/live/webui/switchkit.js"), json.dumps(install)],
                                 check=True, capture_output=True, text=True).stdout.split()
            print(f"{name}: {float(out[0]):.0f} seconds off at {out[1]} of {out[2]}")
            self.assertLess(abs(float(out[0])), limit, name)


class WhichDrive(unittest.TestCase):
    """The installer's sentence about each drive. A wrong one could cost someone their Windows."""
    WINDOWS = {"id": "nvme0n1", "name": "2 TB WD", "parts": ["nvme0n1p1", "nvme0n1p2", "nvme0n1p3"], "windows": ["nvme0n1p1", "nvme0n1p3"], "locked": []}
    EMPTY = {"id": "nvme1n1", "name": "1 TB Samsung", "parts": [], "windows": [], "locked": []}
    LOCKED = {"id": "sda", "name": "500 GB Drive", "parts": ["sda1"], "windows": [], "locked": ["sda1"]}

    def say(self, drives, plan):
        code = "console.log(JSON.stringify(require(process.argv[1]).driveWords(JSON.parse(process.argv[2]), JSON.parse(process.argv[3]))))"
        return json.loads(subprocess.run(["node", "-e", code, str(ROOT / "installer/live/webui/switchkit.js"), json.dumps(drives), json.dumps(plan)],
                                         check=True, capture_output=True, text=True).stdout)

    def test_the_other_drive_keeps_windows(self):
        self.assertEqual(self.say([self.WINDOWS, self.EMPTY], {"nvme1n1": {"gone": [], "smaller": []}}),
                         [["stays", "Windows on the 2 TB WD stays as it is. Nothing on that drive changes."],
                          ["erased", "Everything on the 1 TB Samsung is erased."]])

    def test_says_it_loudly_when_windows_goes(self):
        gone = {"nvme0n1": {"gone": self.WINDOWS["parts"], "smaller": []}}
        self.assertEqual(self.say([self.WINDOWS], gone), [["windows", "Everything on the 2 TB WD is erased, and that includes Windows. You can't undo this."]])
        some = self.say([self.WINDOWS], {"nvme0n1": {"gone": ["nvme0n1p3"], "smaller": []}})
        self.assertEqual(some[0][0], "windows")
        locked = self.say([self.LOCKED], {"sda": {"gone": ["sda1"], "smaller": []}})
        self.assertEqual(locked[0][0], "windows")
        self.assertIn("most likely Windows", locked[0][1])

    def test_the_whole_drive_only_when_windows_is_on_another(self):
        def whole(drives, *picked):
            code = "console.log(require(process.argv[1]).wantsWhole(JSON.parse(process.argv[2]), JSON.parse(process.argv[3])))"
            return subprocess.run(["node", "-e", code, str(ROOT / "installer/live/webui/switchkit.js"), json.dumps(drives), json.dumps(picked)],
                                  check=True, capture_output=True, text=True).stdout.strip() == "true"
        old = {**self.EMPTY, "parts": ["nvme1n1p1"]}
        self.assertTrue(whole([self.WINDOWS, old], "nvme1n1"))
        self.assertTrue(whole([self.LOCKED, self.EMPTY], "nvme1n1"))
        self.assertFalse(whole([self.WINDOWS, old], "nvme0n1"))
        self.assertFalse(whole([self.WINDOWS, old], "nvme0n1", "nvme1n1"))
        self.assertFalse(whole([self.WINDOWS, self.LOCKED, old], "sda"))
        self.assertFalse(whole([old], "nvme1n1"))
        self.assertFalse(whole([self.WINDOWS, old], "nvme1n1", "not-known"))

    def test_next_to_windows_and_nothing_known(self):
        beside = self.say([self.WINDOWS], {"nvme0n1": {"gone": [], "smaller": ["nvme0n1p3"]}})
        self.assertEqual([kind for kind, _ in beside], ["stays", "erased"])
        self.assertEqual(self.say([self.WINDOWS], {}), [])


class Windows(unittest.TestCase):
    """Windows on the same PC."""
    tool = load("windows_tool", SYS / "usr/libexec/switchkit/windows")
    E = "c12a7328-f81f-11d2-ba4b-00a0c93ec93b"

    def disk(self, name, *parts, **more):
        kids = [{"name": f"{name}p{n}", "path": f"/dev/{name}p{n}", "type": "part", "fstype": f, "parttype": self.E if f == "vfat" else "x",
                 "uuid": f"{name.upper()}-{n}", "partuuid": f"part-{name}-{n}"} for n, f in enumerate(parts, 1)]
        return {"name": name, "type": "disk", "size": 1000204886016, "model": "Samsung SSD 980 1TB", "rm": False, "tran": "nvme", "children": kids, **more}

    @staticmethod
    def has(*names):
        return lambda part, _file: part["name"] in names

    def test_names_people_recognize(self):
        two = self.tool.drives([self.disk("nvme0n1", "vfat", "ntfs"), self.disk("nvme1n1")], self.has("nvme0n1p1"))
        self.assertEqual([d["name"] for d in two], ["1 TB Samsung SSD 980 (nvme0n1)", "1 TB Samsung SSD 980 (nvme1n1)"])
        self.assertEqual([d["windows"] for d in two], [["nvme0n1p1"], []])
        self.assertEqual(self.tool.size(85899345920), "86 GB")
        self.assertEqual(self.tool.size(2000398934016), "2 TB")

    def test_states(self):
        see = self.has("nvme0n1p1")
        open_one, locked = self.disk("nvme0n1", "vfat", "ntfs"), self.disk("nvme0n1", "vfat", "BitLocker")
        stick = self.disk("sdb", "vfat", "BitLocker", tran="usb")
        for tree, line, expected in ([[open_one], "0001", "menu"], [[open_one], None, "menu-only"], [[locked], "0001", "locked"],
                                     [[locked], None, "locked-only"], [[self.disk("nvme1n1", "vfat", "btrfs")], "0001", "none"],
                                     [[open_one, stick], "0001", "menu"], [[self.disk("nvme1n1", "BitLocker")], None, "none"]):
            self.assertEqual(self.tool.state(*self.tool.look(tree, see), line), expected)

    def test_firmware_line(self):
        text = ("BootCurrent: 0001\nBootOrder: 0001,0000,0003\nBoot0000* Windows Boot Manager\tHD(1,GPT,AAAA-1,0x800,0x32000)/\\EFI\\Microsoft\\Boot\\bootmgfw.efi\n"
                "Boot0001* Framewraith\tHD(1,GPT,BBBB,0x800)/\\EFI\\fedora\\shimx64.efi\nBoot0003* Windows Boot Manager\tHD(1,GPT,part-nvme0n1-1,0x800)\n")
        self.assertEqual(self.tool.firmware_line(text, ["PART-nvme0n1-1"]), "0003")
        self.assertEqual(self.tool.firmware_line(text, []), "0000")
        self.assertIsNone(self.tool.firmware_line("Boot0001* Framewraith\n", []))

    def test_menu_keeps_what_was_there_and_comes_off_again(self):
        before = "function load_video {\n  insmod all_video\n}\n"
        found, _ = self.tool.look([self.disk("nvme0n1", "vfat", "ntfs")], self.has("nvme0n1p1"))
        once = self.tool.menu(before, found)
        self.assertTrue(once.startswith(before))
        self.assertIn("search --no-floppy --fs-uuid --set=root NVME0N1-1", once)
        self.assertIn("menuentry 'Start Windows' ", once)
        self.assertRegex(once, r"connectefi pciroot\n    sleep [3-9]\n    search")   # without the pause it finds nothing
        self.assertNotRegex(once, r"echo '[^']{80}")   # fits the smallest screen
        self.assertEqual(self.tool.menu(once, found), once)
        self.assertEqual(self.tool.menu(once, []), before)
        fast = self.tool.without_tpm_wait(once, True)
        self.assertEqual(self.tool.without_tpm_wait(fast, True), fast)   # not once more at every start
        self.assertIn("rmmod tpm", fast)
        with tempfile.TemporaryDirectory() as temp, unittest.mock.patch.object(self.tool, "FASTER", Path(temp, "f")):
            for virtual in (True, False):   # nobody chose: only a virtual machine has it
                with unittest.mock.patch.object(self.tool, "in_a_virtual_machine", return_value=virtual):
                    self.assertEqual(self.tool.faster_start(), virtual)
                    for way in ("on", "off"):
                        Path(temp, "f").write_text(way + "\n")
                        self.assertEqual(self.tool.faster_start(), way == "on")
                    Path(temp, "f").unlink()
        # A real PC keeps the measurements, because Fortnite asks for them, and gets them back.
        self.assertEqual(self.tool.without_tpm_wait(fast, False), once)
        self.assertEqual(self.tool.without_tpm_wait(once, False), once)
        self.assertTrue(fast.endswith(once))
        # The error line from the first look stays out of sight.
        self.assertRegex(once, r"color_normal=black/black\n  if search .*\n    set color_normal=light-gray/black\n    clear")
        if shutil.which("grub-script-check"):
            # With Windows, without it (only our loading screen is left), and with a mistake.
            for text, good in ((once, True), (before, True), (once + "if true; then\n", False)):
                self.assertEqual(self.tool.check_menu(text, "grub-script-check").returncode == 0, good)

    def test_older_pcs_get_the_new_words(self):
        old = ("# Written by the Testo installer.\nfunction load_video {\n  insmod all_video\n  clear\n  echo 'Loading. This can take a minute.'\n}\n"
               "# mine\nset x=1\n")
        with unittest.mock.patch.object(self.tool, "our_name", return_value="Testo"):
            new = self.tool.with_our_screen(old)
            self.assertNotIn("This can take a minute", new)
            self.assertIn("Systems coming online.", new)
            self.assertTrue(new.endswith("}\n# mine\nset x=1\n"))
            self.assertEqual(self.tool.with_our_screen(new), new)
            for other in ("", "set x=1\n", "function load_video {\n  insmod all_video\n}\n"):
                self.assertEqual(self.tool.with_our_screen(other), other)
        if shutil.which("grub-script-check"):
            self.assertEqual(self.tool.check_menu(new, "grub-script-check").returncode, 0)

    def test_restart_into_windows(self):
        """KDE does the restart. When someone stops it, the next start is ours again."""
        def press(kde, session, stopping=False, no_line=False):
            with tempfile.TemporaryDirectory() as temp:
                log = Path(temp, "log")
                fakes = {
                    "systemctl": f"""echo "systemctl $*" >> {log}
                        case "$*" in *is-system-running) echo {'stopping' if stopping else 'running'} ;;
                        *is-active*) {session} ;; "start switchkit-boot"*) exit {int(no_line)} ;; esac""",
                    "busctl": f"""case "$*" in *NameHasOwner*) echo "b false" ;;
                        *) echo "$*" >> {log}; {kde} ;; esac""",
                    "notify-send": f'echo "says $5" >> {log}', "sleep": "exit 0"}
                for name, text in fakes.items():
                    Path(temp, name).write_text(f"#!/usr/bin/env bash\n{text}\n")
                    Path(temp, name).chmod(0o755)
                subprocess.run(["bash", SYS / "usr/libexec/switchkit/restart-into-windows"], check=False,
                               env={**os.environ, "PATH": f"{temp}:{os.environ['PATH']}", "XDG_RUNTIME_DIR": temp})
                return log.read_text()
        for ends in (press("true", "exit 3"), press("true", "exit 0", stopping=True)):
            self.assertIn("logoutAndReboot", ends)
            self.assertIn("says Restarting into Windows", ends)
            self.assertNotIn("stay-here", ends)
            self.assertNotIn("systemctl reboot", ends)
        stopped = press("true", "exit 0")
        self.assertIn("start switchkit-stay-here.service", stopped)
        self.assertIn("says Not restarting", stopped)
        self.assertIn("systemctl reboot", press("exit 1", "exit 0"))   # no KDE there
        nothing = press("true", "exit 0", no_line=True)
        self.assertNotIn("logoutAndReboot", nothing)
        self.assertIn("says Windows can't be started from here", nothing)

    def test_taking_windows_off_the_next_start(self):
        for text, calls in (("BootNext: 0003\nBootOrder: 0001\n", 2), ("BootOrder: 0001\n", 1)):
            with unittest.mock.patch.object(self.tool, "run", return_value=types.SimpleNamespace(stdout=text)) as ran:
                self.assertEqual(self.tool.main("stay"), 0)
                self.assertEqual(ran.call_count, calls)

    def test_the_look_is_copied_once_and_has_all_its_files(self):
        with tempfile.TemporaryDirectory() as temp:
            to = Path(temp, "switchkit-look")
            self.tool.writable = lambda: None   # /boot, which this PC may not have
            self.tool.copy_look(to)
            for theme in ("open.txt", "secure.txt"):
                text = (to / theme).read_text()
                for name in re.findall(r'"([\w-]+\.png)"', text):
                    self.assertTrue((to / name).is_file(), name)
            self.assertNotIn("FW ", (to / "secure.txt").read_text())   # Secure Boot refuses our letters
            before = {one.name: one.stat().st_mtime_ns for one in to.iterdir()}
            self.tool.copy_look(to)
            self.assertEqual({one.name: one.stat().st_mtime_ns for one in to.iterdir()}, before)
            if shutil.which("grub-script-check"):
                self.assertEqual(self.tool.check_menu((to / "look.cfg").read_text(), "grub-script-check").returncode, 0)

    def test_the_installer_writes_the_same_tpm_lines(self):
        with tempfile.TemporaryDirectory() as temp:
            for name in ("installer/live/libexec/boot-message",):
                shutil.copy(ROOT / name, temp)
            Path(temp, "names").write_text('DISTRO_NAME="Framewraith"\n')
            fake = Path(temp, "systemd-detect-virt")
            for virtual in (True, False):
                fake.write_text(f"#!/bin/sh\nexit {int(not virtual)}\n")
                fake.chmod(0o755)
                subprocess.run(["bash", f"{temp}/boot-message", f"{temp}/grub"], check=True,
                               env={**os.environ, "PATH": f"{temp}:{os.environ['PATH']}", "TOOLS": str(SYS / "usr/libexec/switchkit"),
                                    "LOOK": str(SYS / "usr/share/switchkit/startup-menu")})
                text = Path(temp, "grub/custom.cfg").read_text()
                # The same look too, so the first start doesn't rewrite the file.
                self.assertEqual(self.tool.without_tpm_wait(self.tool.with_look(text), virtual), text)
                self.assertTrue(Path(temp, "grub/switchkit-look/look.cfg").is_file())
                self.assertEqual("rmmod tpm" in text, virtual)
                self.assertEqual(self.tool.without_tpm_wait(text, virtual), text)
                if shutil.which("grub-script-check"):
                    self.assertEqual(self.tool.check_menu(text, "grub-script-check").returncode, 0)

    def test_the_installer_puts_windows_in_the_menu(self):
        disk = self.disk("nvme0n1", "vfat", "ntfs")
        good = subprocess.CompletedProcess([], 0, "", "")
        bad = subprocess.CompletedProcess([], 1, "", "a mistake")
        with tempfile.TemporaryDirectory() as temp:
            file = Path(temp, "custom.cfg")
            for found, locked, checked, wanted in (([(disk, disk["children"][0])], False, good, "'Start Windows'"),
                                                   ([(disk, disk["children"][0])], True, good, "start it from the Hub"),
                                                   ([(disk, disk["children"][0])], False, bad, None), ([], False, good, None)):
                file.write_text("function load_video {\n}\n")
                with unittest.mock.patch.object(self.tool, "lsblk", return_value=[]), unittest.mock.patch.object(self.tool, "look", return_value=(found, locked)), \
                        unittest.mock.patch.object(self.tool, "our_name", return_value="Framewraith"), unittest.mock.patch.object(self.tool, "check_menu", return_value=checked):
                    self.tool.main(f"first {temp}")
                text = file.read_text()
                self.assertTrue(text.startswith("function load_video {\n}\n"))
                self.assertEqual("Windows: begin" in text, wanted is not None)
                self.assertIn(wanted or "load_video", text)

    def test_our_lines_get_names_that_stay_right(self):
        def entry(n, title):
            return f"title {title}\nversion {n}\noptions root=UUID=x ostree=/ostree/boot.1/default/abc/{n}\nlinux /vmlinuz\n"
        files = {"ostree-1.conf": entry(1, "Framewraith 0.7.1 (ostree:1)"), "ostree-2.conf": entry(2, "Framewraith 0.7.2 (ostree:0)")}
        out = self.tool.named(files, "Framewraith")
        self.assertEqual(out["ostree-2.conf"], entry(2, "Framewraith"))
        self.assertEqual(out["ostree-1.conf"], entry(1, "Framewraith, the version before"))
        self.assertEqual(self.tool.named(out, "Framewraith"), {})
        self.assertEqual(self.tool.named(files, "Framewraith", {1})["ostree-1.conf"], entry(1, "Framewraith, the newer version"))
        # With the version of each (Sam, January 1), first the one that starts by itself.
        out = self.tool.named(files, "Framewraith", (), ["0.9.6", "0.9.5"])
        self.assertEqual(out, {"ostree-2.conf": entry(2, "Framewraith 0.9.6"), "ostree-1.conf": entry(1, "Framewraith 0.9.5, the version before")})
        self.assertEqual(self.tool.named(out, "Framewraith", (), ["0.9.6", "0.9.5"]), {})
        self.assertEqual(self.tool.named(files, "Framewraith", (), ["0.9.6", ""])["ostree-1.conf"], entry(1, "Framewraith, the version before"))
        self.assertEqual(self.tool.named(files, "Framewraith", (), ["0.9.6"])["ostree-2.conf"], entry(2, "Framewraith"))   # they don't fit
        with tempfile.TemporaryDirectory() as temp:
            place = Path(temp, "default/deploy/abc.0/usr/lib")
            place.mkdir(parents=True)
            (place / "os-release").write_text('NAME="Framewraith"\nVERSION="0.9.6 (01012027)"\nVERSION_ID=45\n')
            self.assertEqual(self.tool.version_of({"checksum": "abc"}, Path(temp)), "0.9.6")
            self.assertEqual(self.tool.version_of({"checksum": "gone"}, Path(temp)), "")

    def test_a_locked_windows_gets_a_line_that_says_where_to_start_it(self):
        with unittest.mock.patch.object(self.tool, "our_name", lambda: "Testo"):
            text = self.tool.menu("set x=1\n", [], True)
            self.assertEqual(self.tool.menu(text, [], True), text)
            self.assertEqual(self.tool.menu(text, []), "set x=1\n")
        self.assertIn("set timeout=10\n", text)
        self.assertIn("open Testo Hub, then Your PC", text)
        self.assertNotIn("chainloader", text)


class Drives(unittest.TestCase):
    """The read-only system leaves the list of drives in Files."""
    def test_hidden_once_and_never_again(self):
        fake = WelcomeWindow.fake()
        with unittest.mock.patch.dict(sys.modules, {"gi": fake, "gi.repository": fake.repository}):
            window = load("window2", SYS / "usr/bin/switchkit-welcome")
        ours = SYS / "etc/skel/.local/share/user-places.xbel"
        old = ours.read_text().replace("    <IsHidden>true</IsHidden>\n", "")
        for start in (None, old, old.replace("fstab/overlay/", "something-else")):
            with tempfile.TemporaryDirectory() as temp:
                window.CONFIG, places = Path(temp, "config"), Path(temp, "share/user-places.xbel")
                if start:
                    places.parent.mkdir()
                    places.write_text(start)
                window.hide_system_drive(ours, places)
                text = places.read_text()
                xml.dom.minidom.parseString(text)
                self.assertRegex(text, r"fstab/overlay/</UDI>\s*(<isSystemItem>true</isSystemItem>\s*)?<IsHidden>true")
                places.write_text("mine")
                window.hide_system_drive(ours, places)
                self.assertEqual(places.read_text(), "mine")


class DriveNames(unittest.TestCase):
    """What "This PC", `space` and Files show for a PC with two inside drives and a stick."""
    @classmethod
    def setUpClass(cls):
        cls.tool = load("windows_drives", SYS / "usr/libexec/switchkit/windows")
        cls.drives = load("drives_tool", SYS / "usr/libexec/switchkit/drives")
        cls.tool.our_name = lambda: "Testo"

    @staticmethod
    def part(name, size, kind, label=None, use="ebd0a0a2-b9e5-4433-87c0-68b6b72699c7", mounts=(), children=None):
        return {"name": name, "path": f"/dev/{name}", "size": int(size), "type": "part", "fstype": kind, "label": label, "uuid": f"id-{name}",
                "parttype": use, "partuuid": f"pu-{name}", "mountpoints": list(mounts) or [None], **({"children": children} if children else {})}

    def tree(self, windows="ntfs"):
        def disk(name, size, model, parts, **more):
            return {"name": name, "path": f"/dev/{name}", "size": int(size), "type": "disk", "fstype": None, "model": model, "rm": False, "tran": "nvme", "children": parts, **more}
        return [
            disk("nvme0n1", 1e12, "WINDOWS DISK 1TB", [
                self.part("nvme0n1p1", 1e8, "vfat", "SYSTEM", self.tool.ESP), self.part("nvme0n1p2", 16e6, None, use="e3c9e316-0b5c-4db8-817d-f92df00215ae"),
                self.part("nvme0n1p3", 998e9, windows), self.part("nvme0n1p4", 9e8, "ntfs", "Windows RE tools", "de94bba4-06d1-4d40-a16a-bfd50179d6ac")]),
            disk("nvme1n1", 5e11, "OURS", [
                self.part("nvme1n1p1", 6e8, "vfat", None, self.tool.ESP, ["/boot/efi"]), self.part("nvme1n1p2", 2e9, "ext4", "bazzite_xboot", mounts=["/boot"]),
                self.part("nvme1n1p3", 497e9, "btrfs", "framewraith", mounts=["/etc", "/sysroot", "/var/home"])]),
            disk("sda", 2e12, "BIG", [self.part("sda1", 1e12, "ntfs", "Games"), self.part("sda2", 1e12, "ext4")], tran="sata"),
            disk("sdb", 64e9, "Stick", [self.part("sdb1", 64e9, "exfat", "PHOTOS")], rm=True, tran="usb")]

    def has(self, part, file):
        return file == self.tool.BOOT_FILE and part["name"] == "nvme0n1p1" or "ntoskrnl" in file and part["name"] == "nvme0n1p3" and part["fstype"] == "ntfs"

    def shown(self, **how):
        tree = self.tree(**how)
        parts = self.tool.windows_parts(tree, self.has)
        return tree, parts, [one for one in self.tool.described(tree, parts) if not one["hide"]]

    def test_only_what_people_call_a_drive_with_names_that_help(self):
        for windows in ("ntfs", "BitLocker"):
            _tree, parts, found = self.shown(windows=windows)
            self.assertEqual(parts, ["pu-nvme0n1p3"])
            self.assertEqual([(one["name"], one["kind"]) for one in found],
                             [("Windows (C:)", "windows" if windows == "ntfs" else "locked"), ("This PC (Testo)", "own"), ("Games", "data"), ("1 TB drive", "data"), ("PHOTOS", "usb")])

    def test_a_locked_drive_without_windows_is_not_called_windows(self):
        tree = self.tree()
        tree[2]["children"][0].update(fstype="BitLocker", label=None)
        found = {one["part"]: one for one in self.tool.described(tree, ["pu-nvme0n1p3"])}
        self.assertEqual((found["/dev/sda1"]["name"], found["/dev/sda1"]["windows"]), ("Locked drive", False))

    def test_our_own_drive_inside_encryption(self):
        tree = self.tree()
        inside = {**self.part("luks-1", 496e9, "btrfs", "framewraith", mounts=["/sysroot"]), "path": "/dev/mapper/luks-1", "type": "crypt", "partuuid": None}
        tree[1]["children"][2] = self.part("nvme1n1p3", 497e9, "crypto_LUKS", children=[inside])
        own = next(one for one in self.tool.described(tree) if one["kind"] == "own")
        self.assertEqual((own["path"], own["part"]), ("/dev/mapper/luks-1", "/dev/nvme1n1p3"))
        text = self.tool.rules([own])
        self.assertIn('ENV{ID_FS_UUID}=="id-luks-1"', text)
        self.assertIn('ENV{ID_PART_ENTRY_UUID}=="pu-nvme1n1p3", ENV{UDISKS_IGNORE}="1"', text)

    def test_what_files_gets_to_know(self):
        tree, parts, _found = self.shown()
        lines = {re.search(r"id-\w+|pu-\w+", line)[0]: line for line in self.tool.rules(self.tool.described(tree, parts, True)).splitlines()}
        self.assertIn('ENV{UDISKS_NAME}="Windows (C:)"', lines["pu-nvme0n1p3"])
        self.assertIn('ENV{UDISKS_ICON_NAME}="switchkit-drive-windows"', lines["pu-nvme0n1p3"])
        self.assertIn('ENV{ID_PART_ENTRY_NAME}="Windows (C:)"', lines["pu-nvme0n1p3"])   # Files shows this one, see rules
        self.assertIn('ENV{UDISKS_MOUNT_OPTIONS_DEFAULTS}="ro"', lines["pu-sda1"])     # Windows is only paused
        self.assertNotIn("MOUNT_OPTIONS", lines["pu-sda2"])                              # not a Windows format
        for hidden in ("pu-nvme0n1p1", "pu-nvme0n1p2", "pu-nvme0n1p4", "pu-nvme1n1p1", "pu-nvme1n1p2", "id-nvme1n1p3"):
            self.assertIn('ENV{UDISKS_IGNORE}="1"', lines[hidden])
        self.assertNotIn("pu-sdb1", lines)   # a stick keeps what KDE says
        for line in lines.values():
            self.assertRegex(line, r'^SUBSYSTEM=="block"(, ENV\{\w+\}==?"[^"$%\\]*")+$')

    def test_a_label_cannot_write_a_rule(self):
        tree = self.tree()
        tree[2]["children"][0]["label"] = 'x", RUN+="/bin/sh $kernel'
        name = next(one["name"] for one in self.tool.described(tree) if one["part"] == "/dev/sda1")
        self.assertNotRegex(name, r'["$%\\=]')

    def test_a_paused_windows_is_noticed(self):
        tree, parts, _found = self.shown()
        with tempfile.TemporaryDirectory() as temp:
            tree[0]["children"][2]["mountpoints"] = [temp]
            file = Path(temp, "hiberfil.sys")
            for start, paused in ((None, False), (b"HIBR", True), (b"hibr", True), (b"wake", False), (b"\0\0\0\0", False)):
                if start is not None:
                    file.write_bytes(start + b"rest")
                self.assertEqual(self.tool.asleep(tree, parts), paused, start)

    def test_what_opens_by_itself(self):
        _tree, parts, found = self.shown()
        by = {one["name"]: {**one, "mount": None} for one in found}
        calm = {"windows": parts, "paused": False, "unknown": False}

        def opens(knows):
            return [name for name, one in by.items() if self.drives.opens_by_itself(one, knows)]
        self.assertEqual(opens(calm), ["Games", "1 TB drive"])
        self.assertEqual(opens({**calm, "paused": True}), ["1 TB drive"])
        self.assertEqual(opens({**calm, "unknown": True}), ["1 TB drive"])
        self.assertFalse(self.drives.opens_by_itself({**by["Games"], "mount": "/x"}, calm))
        with unittest.mock.patch.object(self.drives, "FOUND", Path("/nowhere")):   # too early: Windows itself looks like any drive
            self.assertEqual(opens(self.drives.found()), ["1 TB drive"])

    def test_words_and_numbers(self):
        self.assertEqual([self.drives.amount(n) for n in (105e9, 1e12, 1.88e12, 9.44e9, 999.7e9, 5e5, 2e12)], ["105 GB", "1 TB", "1.9 TB", "9.4 GB", "1 TB", "500 KB", "2 TB"])
        self.assertEqual(self.drives.dbus_place("/dev/nvme0n1p1"), "/org/freedesktop/UDisks2/block_devices/nvme0n1p1")
        self.assertEqual(self.drives.dbus_place("/dev/dm-0"), "/org/freedesktop/UDisks2/block_devices/dm_2d0")
        self.assertIn("password", self.drives.plain("GDBus.Error:org.freedesktop.UDisks2.Error.NotAuthorizedDismissed: Not authorized to perform operation"))
        self.assertIn("still open", self.drives.plain("Error unmounting /dev/sda1: target is busy"))
        one = {"kind": "usb", "format": "exfat"}
        for wrong in ("twelve chars", "a/b", "", "-x"):
            self.assertTrue(self.drives.bad_name(one, wrong), wrong)
        self.assertEqual(self.drives.bad_name(one, "PHOTOS 26"), "")


class Gears(unittest.TestCase):
    """Cruise, Street and Track are what people see. The files keep the plain words."""
    def test_names_and_what_they_do(self):
        for said, kept, profile in (("cruise", "eco", "power-saver"), ("street", "balanced", "balanced"), ("track", "performance", "performance"), ("performance", "performance", "performance"), ("auto", "auto", "balanced")):
            with tempfile.TemporaryDirectory() as temp, unittest.mock.patch.object(switchkit, "STATE", Path(temp)), \
                    unittest.mock.patch.object(switchkit.subprocess, "run") as run, unittest.mock.patch.object(switchkit, "say") as say:
                run.return_value = types.SimpleNamespace(returncode=0, stderr="")
                self.assertEqual(switchkit.main(["power", said, "quietly"]), 0)
                self.assertEqual(Path(temp, "power").read_text(), kept + "\n")
                self.assertEqual(run.call_args[0][0][-1], profile)
                say.assert_not_called()

    @unittest.skipUnless(shutil.which("lua"), "needs lua")
    def test_the_panel_knows_python_programs(self):
        with tempfile.TemporaryDirectory() as temp:
            for pid, line in (("7", "/usr/bin/python3\0/usr/bin/switchkit-welcome\0--page\0start\0"), ("8", "python3\0-m\0http.server\0"),
                              ("9", "/usr/bin/python3\0-I\0/usr/bin/protonup\0")):
                Path(temp, pid).mkdir()
                Path(temp, pid, "cmdline").write_text(line)
            code = (f"dofile('{SYS}/usr/share/switchkit/panel/net.lua') "
                    "function conky_parse(t) return t:find('name') and 'python3 ' or (tonumber(t:match('%d+')) + 6) .. ' ' end "
                    "print(conky_top_name(1), conky_top_name(2), conky_top_name(3))")
            out = subprocess.run(["lua", "-e", code], capture_output=True, text=True, check=True, env={**os.environ, "SWITCHKIT_PROC": temp})
            self.assertEqual(out.stdout.split("\t"), ["The Hub", "python3", "protonup\n"])

    def test_every_place_uses_the_same_names(self):
        widget = (SYS / "usr/share/plasma/plasmoids/io.github.switchkit.power/contents/ui/main.qml").read_text()
        panel = (SYS / "usr/share/switchkit/panel/net.lua").read_text()
        hub = (SYS / "usr/share/switchkit/welcome/pages.json").read_text()
        for name in ("Cruise", "Street", "Track"):
            self.assertIn(f'title: "{name}"', widget)
            self.assertIn(f"return '{name}'", panel)
            self.assertIn(f'"label": "{name}"', hub)
            self.assertTrue((SYS / f"usr/share/icons/hicolor/scalable/status/switchkit-power-{name.lower()}.svg").is_file())
        json.loads((SYS / "usr/share/plasma/plasmoids/io.github.switchkit.power/metadata.json").read_text())


class PowerShell(unittest.TestCase):
    def test_installs_updates_and_refuses_a_damaged_download(self):
        import hashlib
        import tarfile
        tool = SYS / "usr/libexec/switchkit/install-powershell"
        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            (temp / "pwsh").write_text("#!/bin/sh\necho $POWERSHELL_TELEMETRY_OPTOUT $1\n")
            with tarfile.open(temp / "p.tar.gz", "w:gz") as pack:
                pack.add(temp / "pwsh", "./pwsh")
            home = temp / "home"
            home.mkdir()

            def go(version, sum_, *words):
                (temp / "latest.json").write_text(json.dumps({"tag_name": version, "assets": [
                    {"name": f"powershell-{version[1:]}-linux-arm64.tar.gz", "browser_download_url": "file:///wrong", "digest": "sha256:0"},
                    {"name": f"powershell-{version[1:]}-linux-x64.tar.gz", "browser_download_url": (temp / "p.tar.gz").as_uri(), "digest": sum_}]}))
                return subprocess.run(["bash", str(tool), *words], capture_output=True, text=True, env={**os.environ, "HOME": str(home), "SWITCHKIT_RELEASES": (temp / "latest.json").as_uri()})
            good = "sha256:" + hashlib.sha256((temp / "p.tar.gz").read_bytes()).hexdigest()
            self.assertNotEqual(go("v7.6.0", "sha256:" + "0" * 64).returncode, 0)
            self.assertNotEqual(go("v7.6.0", None).returncode, 0)
            self.assertFalse((home / ".local/bin/pwsh").exists())
            for version in ("v7.6.0", "v7.6.1"):
                done = go(version, good)
                self.assertEqual(done.returncode, 0, done.stderr)
            self.assertEqual([one.name for one in (home / ".local/share/switchkit/powershell").iterdir()], ["v7.6.1"])
            self.assertEqual(subprocess.run([home / ".local/bin/pwsh", "hello"], capture_output=True, text=True).stdout, "1 hello\n")
            self.assertIn("newest one already", go("v7.6.1", good).stdout)
            go("v7.6.1", good, "remove")
            self.assertFalse((home / ".local/bin/pwsh").exists())


class CleanUp(unittest.TestCase):
    def test_only_what_was_picked_goes_and_links_are_not_followed(self):
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            for place in ("Documents/letter.txt", ".cache/thumbnails/large/a.png", ".var/app/org.test.App/cache/b", ".var/app/com.valvesoftware.Steam/cache/c",
                          ".var/app/org.open.App/cache/d", ".local/share/Trash/files/old.iso"):
                (home / place).parent.mkdir(parents=True, exist_ok=True)
                (home / place).write_bytes(b"x" * 2_000_000)
            for link in (".cache/thumbnails/link", ".var/app/org.test.App/cache/link"):
                (home / link).symlink_to(home / "Documents")
            with unittest.mock.patch.dict(os.environ, {"HOME": temp}):
                for gone in ("XDG_CACHE_HOME", "XDG_DATA_HOME"):
                    os.environ.pop(gone, None)
                tool = load("cleanup", SYS / "usr/libexec/switchkit/cleanup")
                tool.running = lambda: {"org.open.App"}
                self.assertEqual([one["id"] for one in tool.listed()], ["trash", "pictures", "apps"])
                self.assertEqual(tool.main(["do", "pictures", "apps"]), 0)
                self.assertEqual(tool.main(["do", "everything"]), 2)
                tool.running = lambda: None
                self.assertEqual(tool.app_folders(), [])
            left = {str(one.relative_to(home)) for one in home.rglob("*") if one.is_file()}
            self.assertEqual(left, {"Documents/letter.txt", ".var/app/com.valvesoftware.Steam/cache/c", ".var/app/org.open.App/cache/d", ".local/share/Trash/files/old.iso"})


class EasyCommands(unittest.TestCase):
    def run_it(self, name, *words, **more):
        return subprocess.run([sys.executable, "-B", str(SYS / "usr/bin" / name), *words], capture_output=True, text=True,
                              env={**os.environ, "SWITCHKIT_LIB": str(SYS / "usr/libexec/switchkit"), **more})

    def test_space_says_it_in_plain_words(self):
        gb = 10 ** 9
        base = {"usb": False, "mount": "/x", "kind": "data"}
        with tempfile.NamedTemporaryFile("w", suffix=".json") as file:
            json.dump([{**base, "name": "This PC (Testo)", "size": 105 * gb, "free": 92 * gb, "used": 13 * gb},
                       {**base, "name": "Windows (C:)", "kind": "locked", "mount": None, "size": 512 * gb, "free": None, "used": None}], file)
            file.flush()
            out = self.run_it("space", SWITCHKIT_DRIVES=file.name)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("92 GB free of 105 GB", out.stdout)
        self.assertIn("Locked, so nobody can see how full it is. 512 GB in all", out.stdout)
        self.assertIn("df -h", out.stdout)
        self.assertNotIn("\033", out.stdout)   # no colors in a file

    def test_network(self):
        tool = load("space2", SYS / "usr/bin/space")
        def card(name, *found):
            return {"ifname": name, "address": "02:00:00:00:00:01", "addr_info": [{"family": "inet" if "." in a else "inet6", "local": a, "prefixlen": n, "scope": s, **more} for a, n, s, more in found]}
        cards = [card("lo", ("127.0.0.1", 8, "host", {})), card("enp5s0"), card("enp6s0"), card("docker0", ("172.17.0.1", 16, "global", {})),
                 card("wlp7s0", ("192.0.2.20", 24, "global", {}), ("2001:db8::9", 64, "global", {"temporary": True}), ("2001:db8::1", 64, "global", {}), ("fe80::1", 64, "link", {}))]
        said = tool.connections(cards, [{"dev": "wlp7s0", "gateway": "192.0.2.1", "metric": 600}], "Global:\nLink 2 (enp5s0):\nLink 4 (wlp7s0): 192.0.2.1\n",
                                "wlp7s0:wifi:connected:My\\: Home\nenp5s0:ethernet:unavailable:\nlo:loopback:connected (externally):lo\n", {"enp5s0", "enp6s0", "wlp7s0"})
        self.assertEqual([(one["title"], one["on"]) for one in said], [("Wi-Fi", True), ("Cable 1", False), ("Cable 2", False)])
        self.assertEqual((said[0]["called"], said[0]["four"], said[0]["six"][0], said[0]["gate"], said[0]["dns"]),
                         ("My: Home", [("192.0.2.20", 24)], "2001:db8::1", ["192.0.2.1"], ["192.0.2.1"]))
        secure = tool.connections(cards, [], "Global: 9.9.9.9#dns.quad9.net\nLink 4 (wlp7s0): 192.0.2.1", "", {"wlp7s0"})
        self.assertEqual(secure[0]["dns"], ["9.9.9.9"])   # encrypted DNS is on, so that's the one in use
        self.assertEqual([tool.mask(one) for one in (24, 16, 0, 32, 22)], ["255.255.255.0", "255.255.0.0", "0.0.0.0", "255.255.255.255", "255.255.252.0"])
        self.assertIn("Network", self.run_it("network").stdout)

    def test_the_others_answer_too(self):
        self.assertIn("free -h", self.run_it("memory").stdout)
        tool = load("space", SYS / "usr/bin/space")
        self.assertEqual([tool.in_the_pc(one) for one in (62.7, 15.3, 11.6, 5.7, 13.4)], ["64", "16", "12", "5.7", "13.4"])
        self.assertEqual(tool.named([("steamwebhelper", 637), ("claude-desktop", 569), ("steam", 162), ("gimp", 9)]),
                         [("Steam", 799), ("Claude", 569), ("gimp", 9)])
        listed = self.run_it("commands").stdout
        head, first = listed.split("In Windows")[1].split("\n")[:2]
        self.assertEqual(listed.split("\n")[[one.strip()[:10] for one in listed.split("\n")].index("In Windows")].index("Here"), first.index("ls"), head)
        for one in json.loads((SYS / "usr/share/switchkit/cheatsheet.json").read_text())["easy"]:
            self.assertIn(one["cmd"], listed)
            self.assertTrue((SYS / "usr/bin" / one["cmd"]).exists())
        self.assertEqual(self.run_it("space", "--delete").returncode, 2)

    def test_they_cannot_change_anything(self):
        text = (SYS / "usr/bin/space").read_text()
        for word in ("unlink(", "rmtree", "os.remove", "write_text", "pkexec", "os.replace"):
            self.assertNotIn(word, text)


class OwnPlace(unittest.TestCase):
    @staticmethod
    def window(name):
        fake = WelcomeWindow.fake()
        with unittest.mock.patch.dict(sys.modules, {"gi": fake, "gi.repository": fake.repository}):
            return load(name, SYS / "usr/bin/switchkit-welcome")

    def test_added_once_and_stays_gone(self):
        window = self.window("window_place")
        with tempfile.TemporaryDirectory() as temp:
            window.CONFIG, places = Path(temp, "config"), Path(temp, "user-places.xbel")
            places.write_text((SYS / "etc/skel/.local/share/user-places.xbel").read_text())
            window.own_place(places, Path("/var/home/anna b"), "Testo")
            xml.dom.minidom.parseString(places.read_text())
            self.assertIn('href="file:///var/home/anna%20b"', places.read_text())
            self.assertEqual(places.read_text().count("This PC (Testo)"), 1)
            places.write_text("mine")
            window.own_place(places, Path("/var/home/anna"), "Testo")
            self.assertEqual(places.read_text(), "mine")

    def test_the_old_desktop_icon_gets_the_new_page(self):
        window = self.window("window_icon")
        old = "[Desktop Entry]\nType=Application\nName=This PC\nExec=dolphin\nIcon=computer\nActions=about;\n\n[Desktop Action about]\nExec=x\n"
        for text, changes in ((old, True), (old.replace("Exec=dolphin", "Exec=dolphin /x"), False)):
            with tempfile.TemporaryDirectory() as temp:
                Path(temp, "This PC.desktop").write_text(text)
                window.renamed_icon(SYS / "etc/skel/Desktop", Path(temp))
                self.assertEqual("Exec=switchkit-pc" in Path(temp, "This PC.desktop").read_text(), changes)


class Addresses(unittest.TestCase):
    info = load("info2", SYS / "usr/bin/switchkit-info")

    def test_card_and_vpn_but_no_bridges(self):
        def link(name, address, kind=None, flags=()):
            return {"ifname": name, "address": "aa:bb", "flags": list(flags), "linkinfo": {"info_kind": kind} if kind else {},
                    "addr_info": [{"family": "inet", "local": address, "scope": "global"}]}
        rows = self.info.own_addresses([link("lo", "127.0.0.1"), link("proton0", "10.2.0.2", "wireguard"), link("virbr0", "192.168.122.1", "bridge"),
                                        link("enp1s0", "192.168.1.5"), link("docker0", "172.17.0.1", "bridge")], {"enp1s0"})
        self.assertEqual(rows, [("This PC", "192.168.1.5"), ("MAC", "aa:bb"), ("VPN", "10.2.0.2")])

    def test_websites_address_is_asked_only_when_something_changed(self):
        asked = []
        with tempfile.TemporaryDirectory() as temp, unittest.mock.patch.object(self.info, "run", lambda *a: asked.append(a) or "203.0.113.9\n"):
            home, vpn = [("This PC", "192.168.1.5")], [("This PC", "192.168.1.5"), ("VPN", "10.2.0.2")]
            for rows, now in ((home, 0), (home, 300), (vpn, 310), (vpn, 320), (vpn, 1000)):
                self.assertEqual(self.info.public_address(rows, now, temp), "203.0.113.9")
        self.assertEqual(len(asked), 3)

    def test_off_unless_someone_turns_it_on(self):
        with tempfile.TemporaryDirectory() as temp, unittest.mock.patch.object(switchkit, "STATE", Path(temp)):
            self.assertEqual(switchkit.addresses_shown(), "")
        self.assertIn("os.getenv('SWITCHKIT_ADDRESSES')", (SYS / "usr/share/switchkit/panel/panel.conf").read_text())


class FirewallScript(unittest.TestCase):
    def status(self, active, zone="", masked=False):
        text = (SYS / "usr/libexec/switchkit/firewall").read_text()
        with tempfile.TemporaryDirectory() as temp:
            mask = Path(temp, "mask")
            if masked:
                mask.symlink_to("/dev/null")
            Path(temp, "firewall").write_text(text.replace("/etc/systemd/system/firewalld.service", str(mask)))
            for name, code in {"systemctl": f"exit {0 if active else 3}", "firewall-cmd": f"echo {zone}"}.items():
                Path(temp, name).write_text(f"#!/usr/bin/env bash\n{code}\n")
                Path(temp, name).chmod(0o755)
            return subprocess.run(["bash", f"{temp}/firewall", "status"], capture_output=True, text=True,
                                  env={"PATH": f"{temp}:{os.environ['PATH']}"}).stdout.strip()

    def test_every_answer(self):
        self.assertEqual([self.status(True, "switchkit"), self.status(True, "FedoraWorkstation"), self.status(True, "home"),
                          self.status(False), self.status(False, masked=True)], ["closed", "open", "other", "off", "off-stay"])

    def test_the_card_knows_every_answer(self):
        page = next(p for p in json.loads((SYS / "usr/share/switchkit/welcome/pages.json").read_text())["pages"] if p["name"] == "Security")
        card = next(c for c in cards(page) if "switch" in c)
        self.assertEqual(set(card["switch"]["off"]), set(card["texts"]))
        states = next(c for p in json.loads((SYS / "usr/share/switchkit/welcome/pages.json").read_text())["pages"] for c in cards(p) if "states" in c)["states"]
        self.assertEqual(set(states), {"none", "menu", "menu-only", "locked", "locked-only"})


class SecurityLab(unittest.TestCase):
    """The Open button gets the tools only when they aren't there yet."""
    def run_it(self, there, install_works=True):
        with tempfile.TemporaryDirectory() as tmp:
            script = Path(tmp, "open-security-lab")
            script.write_text((SYS / "usr/libexec/switchkit/open-security-lab").read_text())
            (Path(tmp, "there").touch() if there else None)
            for name, code in {"podman": f"[ -e {tmp}/there ]", "distrobox": 'echo "box $*"',
                               "install-security-lab": f"echo installing; {'true' if install_works else 'false'}"}.items():
                Path(tmp, name).write_text(f"#!/usr/bin/env bash\n{code}\n")
                Path(tmp, name).chmod(0o755)
            done = subprocess.run(["bash", str(script)], capture_output=True, text=True, input="\n",
                                  env={"PATH": f"{tmp}:{os.environ['PATH']}"})
            return done.returncode, done.stdout

    def test_every_way(self):
        code, said = self.run_it(True)
        self.assertEqual((code, "installing" in said, "box enter security-lab" in said), (0, False, True))
        code, said = self.run_it(False)
        self.assertEqual((code, "installing" in said, "box enter security-lab" in said), (0, True, True))
        code, said = self.run_it(False, install_works=False)
        self.assertEqual((code, "did not work" in said, "box enter" in said), (1, True, False))

    def test_nmap_gets_the_way_that_works_in_the_box(self):
        script = (SYS / "usr/libexec/switchkit/open-security-lab").read_text()
        inside = re.search(r"-- sh -c '\n(.*?)\n' < /dev/null", script, re.S)[1]
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "sudo").write_text('#!/bin/sh\nexec "$@"\n')
            Path(tmp, "sudo").chmod(0o755)
            Path(tmp, "real").write_text('#!/bin/sh\nprintf "[%s]" "$@"\n')
            Path(tmp, "real").chmod(0o755)
            # Kali's own message, in the two places where such a thing can be.
            for place, first in (("profile.d", ""), ("bin", "#!/bin/sh\n")):
                Path(tmp, place).mkdir()
                Path(tmp, place, "kali-motd.sh").write_text(first + "echo 'Message from Kali developers'\n")
            inside = inside.replace("/etc/profile.d/", f"{tmp}/profile.d/").replace("/usr/bin/kali", f"{tmp}/bin/kali")
            inside = inside.replace("/usr/local/bin/nmap", f"{tmp}/nmap").replace("/usr/bin/nmap", f"{tmp}/real")
            env = {"PATH": f"{tmp}:{os.environ['PATH']}"}
            for _ in range(2):   # the second time it leaves the file alone
                self.assertEqual(subprocess.run(["sh", "-c", inside], env=env, capture_output=True).returncode, 0)
            for command in (f". {tmp}/profile.d/kali-motd.sh; echo on", f"sh {tmp}/bin/kali-motd.sh; echo on"):
                self.assertEqual(subprocess.run(["bash", "-c", command], capture_output=True, text=True).stdout, "on\n")
            said = subprocess.run([f"{tmp}/nmap", "-p", "1 2"], capture_output=True, text=True).stdout
            self.assertEqual(said, "[--unprivileged][-p][1 2]")


class Versions(unittest.TestCase):
    """The Restore page, with real files in a made-up home folder."""
    HOUR = 3600

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.home = Path(os.path.realpath(self.temp.name))
        self.tool = load("versions", SYS / "usr/libexec/switchkit/versions")
        store = self.home / ".local/share/switchkit-versions"
        patch = unittest.mock.patch.multiple(self.tool, HOME=self.home, STORE=store, COPY=True, MODE=self.home / ".config/switchkit/versions",
                                             room=lambda: (100, 10))
        patch.start()
        self.addCleanup(patch.stop)
        (self.home / "Documents").mkdir()
        self.letter = self.home / "Documents/letter.txt"
        self.now = 1_800_000_000

    def write(self, text, at, path=None):
        path = path or self.letter
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        os.utime(path, (at, at))

    def save(self, at):
        with unittest.mock.patch("builtins.print"):
            return self.tool.save(at)

    def test_a_changed_file_comes_back(self):
        self.write("good", self.now)
        self.save(self.now)
        self.save(self.now + self.HOUR)
        self.write("broken", self.now + 2 * self.HOUR)
        self.save(self.now + 2 * self.HOUR)
        found = self.tool.listed(str(self.letter))
        self.assertEqual([(one["name"], one["size"]) for one in found["versions"]], [("letter.txt", 4)])
        self.tool.restore(found["versions"][0]["id"])
        self.assertEqual(self.letter.read_text(), "good")
        # And the one it replaced isn't lost either.
        again = self.tool.listed(str(self.letter))["versions"]
        self.assertEqual([one["size"] for one in again], [6])
        there = self.tool.restore(again[0]["id"], beside=True)
        self.assertEqual((Path(there).read_text(), self.letter.read_text()), ("broken", "good"))
        self.assertRegex(Path(there).name, r"^letter \(\w+ \d+, [\d.]+ [AP]M\)\.txt$")

    def test_what_was_never_saved_isnt_lost_by_putting_an_older_one_back(self):
        self.write("good", self.now)
        self.save(self.now)
        self.write("an hour of work", self.now + 60)   # not saved yet
        self.tool.restore(self.tool.listed(str(self.letter))["versions"][0]["id"])
        self.assertEqual(self.letter.read_text(), "good")
        self.assertEqual([one["size"] for one in self.tool.listed(str(self.letter))["versions"]], [len("an hour of work")])

    def test_put_back_and_deleted_before_the_next_hour(self):
        """The test in a virtual machine found it on January 2, 2027: the version with the mistake came back."""
        self.letter.write_text("good")
        self.tool.save(5000)
        self.letter.write_text("a mistake")
        self.tool.restore(self.tool.listed(str(self.letter))["versions"][0]["id"])
        self.assertEqual(self.letter.read_text(), "good")
        self.assertEqual(len(self.tool.listed(str(self.letter))["versions"]), 1)   # the mistake, and nothing twice
        self.letter.unlink()
        self.tool.save()
        self.tool.restore(self.tool.gone()[0]["id"])
        self.assertEqual(self.letter.read_text(), "good")
        self.letter.write_text("something new")
        sizes = [one["size"] for one in self.tool.listed(str(self.letter))["versions"]]
        self.assertEqual(sizes, [len("good"), len("a mistake")])   # the newest first

    def test_a_deleted_file_and_its_folder_come_back(self):
        photo = self.home / "Pictures/Trip/one.jpg"
        self.write("photo", self.now, photo)
        self.write("x", self.now)
        self.save(self.now)
        shutil.rmtree(photo.parent)
        self.save(self.now + self.HOUR)
        gone = self.tool.gone()
        self.assertEqual([one["path"] for one in gone], ["Pictures/Trip/one.jpg"])
        self.assertEqual(self.tool.listed(str(self.home / "Pictures"))["gone"], gone)
        self.tool.restore(gone[0]["id"])
        self.assertEqual(photo.read_text(), "photo")
        self.assertEqual(self.tool.gone(), [])
        self.assertEqual(self.tool.listed(str(self.home / "Pictures"))["changed"], [])   # it's the same again

    def test_a_moved_file_isnt_called_deleted(self):
        self.write("same", self.now)
        self.save(self.now)
        self.letter.rename(self.letter.with_name("other.txt"))
        self.save(self.now + self.HOUR)
        self.assertEqual(self.tool.gone(), [])

    def test_games_hidden_and_huge_files_stay_out(self):
        for path in ("Games/big.pak", ".ssh/key", ".hidden", "My Steam/steamapps/common/x", "code/node_modules/a.js", "code/.git/b"):
            self.write("x", self.now, self.home / path)
        self.write("x", self.now, self.home / "code/main.py")
        os.symlink("/etc/passwd", self.home / "link")
        with open(self.home / "film.mkv", "wb") as film:
            film.truncate(self.tool.LARGEST + 1)
        self.save(self.now)
        kept = self.tool.Kept()
        self.assertEqual([os.fsdecode(one[0]) for one in kept.list.execute("select path from versions")], ["code/main.py"])

    def test_they_get_fewer_and_then_go(self):
        for hour in range(50):
            self.write(str(hour), self.now + hour * self.HOUR)
            self.save(self.now + hour * self.HOUR)
        end = self.now + 49 * self.HOUR
        count = len(self.tool.listed(str(self.letter))["versions"])
        self.assertTrue(24 <= count <= 28, count)
        self.save(end + 29 * self.tool.DAY)
        self.assertTrue(1 <= len(self.tool.listed(str(self.letter))["versions"]) <= 4)
        # After a month without a change, what the file looks like now stays. Deleted then, it's still there.
        self.save(end + 60 * self.tool.DAY)
        self.assertEqual(self.tool.listed(str(self.letter))["versions"], [])
        self.letter.unlink()
        self.save(end + 61 * self.tool.DAY)
        self.assertEqual(len(self.tool.gone()), 1)
        self.save(end + 92 * self.tool.DAY)
        self.assertEqual(self.tool.gone(), [])
        self.assertEqual([one for one in (self.tool.STORE / "data").glob("*/*")], [])

    def test_a_full_drive(self):
        for hour in range(5):
            self.write("x" * 100 + str(hour), self.now + hour * self.HOUR)
            self.save(self.now + hour * self.HOUR)
        with unittest.mock.patch.object(self.tool, "room", lambda: (50, 200)):   # two of them are enough
            self.assertEqual(self.save(self.now + 6 * self.HOUR), 0)
        self.assertEqual(len(self.tool.listed(str(self.letter))["versions"]), 2)
        with unittest.mock.patch.object(self.tool, "room", lambda: (50, 10 ** 9)):
            self.assertEqual(self.save(self.now + 7 * self.HOUR), 1)
        self.assertEqual(self.tool.status()["state"], "full")
        self.assertEqual(self.tool.status()["files"], 1)

    def test_a_drive_that_cant(self):
        self.write("x", self.now)
        with unittest.mock.patch.object(self.tool, "COPY", False), unittest.mock.patch.object(self.tool.fcntl, "ioctl", side_effect=OSError):
            self.assertEqual(self.save(self.now), 1)
            self.assertFalse(self.tool.status()["possible"])
        self.assertEqual(self.tool.status()["state"], "impossible")

    def test_a_damaged_list_starts_again(self):
        self.write("x", self.now)
        self.save(self.now)
        (self.tool.STORE / "list.db").write_bytes(b"not a list" * 500)
        self.assertEqual(self.save(self.now + self.HOUR), 0)
        self.assertEqual(self.tool.status()["files"], 1)

    def test_on_off_forget_and_private(self):
        self.assertEqual(self.tool.mode(), "off")
        self.tool.main(["on"])
        with unittest.mock.patch.object(self.tool, "a_game_runs", lambda: False):
            self.assertEqual(self.tool.main(["wanted"]), 0)
        with unittest.mock.patch.object(self.tool, "a_game_runs", lambda: True):
            self.assertEqual(self.tool.main(["wanted"]), 1)
        self.assertIn(self.tool.a_game_runs(), (True, False))   # it finds the program that knows
        self.write("one", self.now)
        self.save(self.now)
        self.write("two", self.now + 1)
        self.save(self.now + 1)
        self.assertEqual(self.tool.STORE.stat().st_mode & 0o777, 0o700)
        self.assertTrue((self.tool.STORE / "CACHEDIR.TAG").read_text().startswith("Signature: 8a477f597d28d172789f06886806bc55"))
        old = self.tool.listed(str(self.letter))["versions"][0]["id"]
        copy = Path(self.tool.look(old))
        self.assertEqual((copy.read_text(), copy.stat().st_mode & 0o777), ("one", 0o400))
        with unittest.mock.patch("builtins.print"):
            self.tool.main(["forget"])
        self.assertEqual(self.tool.listed(str(self.letter))["versions"], [])
        self.assertRaises(OSError, self.tool.restore, old)
        self.assertEqual(self.tool.listed("/etc/passwd")["kind"], "elsewhere")


class MemoryWatch(unittest.TestCase):
    def setUp(self):
        self.folder = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.folder)
        self.tool = load("memory_watch", SYS / "usr/libexec/switchkit/memory-watch")
        self.tool.LOG = self.folder / "state/memory.jsonl"
        self.tool.HERE = self.folder / "data/memory-watch"
        self.tool.UNITS = self.folder / "units"
        self.tool.PROC = self.folder / "proc"
        self.tool.DRM = self.folder / "drm"

    def a_day(self, hours=24, gap=300):
        """A panel that leaks 5 MB an hour, a window manager that stays, a browser that goes up and down."""
        looks = []
        for number in range(int(hours * 12)):
            hour = number / 12
            looks.append({"time": 1000 + number * gap, "boot": "a", "free": 20000, "swap": 0, "programs": {
                "conky": 40 + 5 * hour, "kwin_wayland": 300 + number % 7, "firefox": 900 + 400 * (number // 30 % 2), "game": 4000 if 5 < hour < 8 else 0}})
        return looks

    def test_it_finds_what_only_grows_and_nothing_else(self):
        found = self.tool.growing(self.a_day())
        self.assertEqual([one["name"] for one in found], ["conky"])
        self.assertTrue(found[0]["desktop"])
        self.assertAlmostEqual(found[0]["day"], 120, delta=15)

    def test_time_asleep_does_not_count(self):
        looks = self.a_day(hours=2)
        for look in looks[12:]:
            look["time"] += 36000
        self.assertLess(self.tool.length(looks), 2.2)

    def test_the_report_says_when_it_is_too_short_to_tell(self):
        self.tool.LOG.parent.mkdir()
        for hours, words in ((3, "Too short"), (24, "LOOK AT THIS")):
            self.tool.LOG.write_text("".join(json.dumps(one) + "\n" for one in self.a_day(hours)) + '{"time": 5')
            with unittest.mock.patch.object(self.tool, "ask", return_value=""), unittest.mock.patch("sys.stdout", io.StringIO()) as said:
                self.tool.report()
            self.assertIn(words, said.getvalue())

    def test_one_look_writes_only_names_and_numbers(self):
        for number, name, line in (("10", "python3", "python3\0/home/me/secret/tool.py\0--key=abc"), ("11", "welcome", "/usr/bin/python3\0/usr/libexec/switchkit/welcome"), ("12", "gone", "")):
            (self.tool.PROC / number).mkdir(parents=True)
            (self.tool.PROC / number / "comm").write_text(name + "\n")
            (self.tool.PROC / number / "cmdline").write_text(line)
            if name != "gone":
                (self.tool.PROC / number / "status").write_text("RssAnon:\t 20480 kB\nVmSwap:\t 10240 kB\n")
        (self.tool.PROC / "sys/kernel/random").mkdir(parents=True)
        (self.tool.PROC / "sys/kernel/random/boot_id").write_text("1234567890\n")
        (self.tool.PROC / "meminfo").write_text("MemAvailable: 1048576 kB\nSwapTotal: 0 kB\nSwapFree: 0 kB\nSUnreclaim: 102400 kB\nShmem: 0 kB\n")
        self.tool.sample()
        text = self.tool.LOG.read_text()
        self.assertEqual(json.loads(text)["programs"], {"tool.py": 30, "switchkit welcome": 30, "memory of the system": 100})
        self.assertNotIn("secret", text)
        self.assertNotIn("abc", text)

    def test_nothing_starts_it_by_itself(self):
        for folder in (SYS, ROOT / "build_files"):
            for file in folder.rglob("*"):
                if file.is_file() and file.name != "memory-watch":
                    self.assertNotIn(b"memory-watch", file.read_bytes(), file)


class License(unittest.TestCase):
    def test_every_pc_has_the_same_license_as_the_code(self):
        for name in ("LICENSE", "NOTICE"):
            self.assertEqual((ROOT / name).read_bytes(), (SYS / "usr/share/licenses/switchkit" / name).read_bytes())


class Office(unittest.TestCase):
    def test_it_gets_our_title_bar_once(self):
        with tempfile.TemporaryDirectory() as temp:
            Path(temp, "flatpak").write_text("#!/bin/sh\n")
            Path(temp, "flatpak").chmod(0o755)
            there = Path(temp, ".var/app/org.onlyoffice.desktopeditors/config/onlyoffice/DesktopEditors.conf")

            def install():
                subprocess.run(["bash", str(SYS / "usr/libexec/switchkit/install-flatpaks"), "onlyoffice"], check=True,
                               env={**os.environ, "HOME": temp, "PATH": f"{temp}:{os.environ['PATH']}"})
            install()
            self.assertEqual(there.read_text(), "[General]\ntitlebar=system\n")
            there.write_text("[General]\ntitlebar=custom\n")
            install()
            self.assertIn("custom", there.read_text())


class SystemSettings(unittest.TestCase):
    """Putting settings back, with a made-up /etc and its originals."""
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        top = Path(os.path.realpath(temp.name))
        self.tool = load("settings", SYS / "usr/libexec/switchkit/settings")
        self.etc, self.originals = top / "etc", top / "usr/etc"
        patch = unittest.mock.patch.multiple(self.tool, ETC=self.etc, ORIGINALS=self.originals, KEPT=top / "var/switchkit/settings", labels=lambda _paths: None)
        patch.start()
        self.addCleanup(patch.stop)
        for path, text in {"hosts": "127.0.0.1 localhost\n", "pam.d/login": "good\n", "passwd": "root\n", "sudoers": "right\n",
                           "cups/cupsd.conf": "a\n", "selinux/config": "SELINUX=enforcing\n", "selinux/targeted/policy": "1"}.items():
            for side in (self.etc, self.originals):
                (side / path).parent.mkdir(parents=True, exist_ok=True)
                (side / path).write_text(text)
                (side / path).chmod(0o644)
            (self.originals / path).touch()
        for side in (self.etc, self.originals):
            (side / "link").symlink_to("hosts")

    def put(self, path, text):
        (self.etc / path).parent.mkdir(parents=True, exist_ok=True)
        (self.etc / path).write_text(text)

    def test_what_is_on_the_list(self):
        self.assertEqual(self.tool.different(), {})
        self.put("hosts", "127.0.0.1 localhost\n0.0.0.0 example.com\n")
        self.put("selinux/config", "SELINUX=disabled\n")
        (self.etc / "sudoers").chmod(0o666)
        shutil.rmtree(self.etc / "pam.d")
        self.put("udev/rules.d/60-openrgb.rules", "mine")
        (self.etc / "link").unlink()
        (self.etc / "link").symlink_to("passwd")
        # Never: who has an account, printers, networks, what the PC made itself, and our own switches.
        for path in ("passwd", "cups/cupsd.conf", "selinux/targeted/policy", "NetworkManager/system-connections/Home.nmconnection", "fstab",
                     "NetworkManager/conf.d/90-switchkit-privacy.conf", "X11/xorg.conf.d/00-keyboard.conf", "something/else.conf"):
            self.put(path, "other")
        self.assertEqual(self.tool.different(), {"hosts": "changed", "selinux/config": "changed", "sudoers": "rights", "pam.d/login": "deleted",
                                                 "udev/rules.d/60-openrgb.rules": "added", "link": "changed"})
        said = self.tool.diff("hosts")
        self.assertIn("Now:       0.0.0.0 example.com", said)
        self.assertIn("-rw-rw-rw-", self.tool.diff("sudoers"))
        found = self.tool.listed()
        self.assertEqual({one["path"]: one["title"] for one in found["different"]}["sudoers"], "Administrator permissions")
        self.assertGreater(found["different"][0]["when"], 0)   # what just changed is on top

    def test_back_and_undo(self):
        self.put("hosts", "broken")
        (self.etc / "hosts").chmod(0o666)
        shutil.rmtree(self.etc / "selinux")
        self.put("udev/rules.d/60-openrgb.rules", "mine")
        before = {"hosts": "changed", "selinux/config": "deleted", "udev/rules.d/60-openrgb.rules": "added"}
        self.assertEqual(self.tool.different(), before)
        name = self.tool.back(list(before))
        self.assertEqual(self.tool.different(), {})
        self.assertEqual(stat.S_IMODE((self.etc / "hosts").stat().st_mode), 0o644)
        self.assertFalse((self.etc / "udev/rules.d/60-openrgb.rules").exists())
        self.assertEqual(stat.S_IMODE((self.tool.KEPT / name / "files").stat().st_mode), 0o700)   # can hold secrets
        self.assertEqual([(one["id"], one["action"]) for one in self.tool.sets()], [(name, "restored")])
        again = self.tool.undo(name)
        self.assertEqual((self.etc / "hosts").read_text(), "broken")
        self.assertEqual(stat.S_IMODE((self.etc / "hosts").stat().st_mode), 0o666)
        self.assertEqual(self.tool.different(), before)
        self.assertEqual([one["action"] for one in self.tool.sets()], ["undone"])
        self.tool.undo(again)   # and the other way round
        self.assertEqual(self.tool.different(), {})
        self.assertEqual(len(self.tool.sets()), 1)
        self.assertEqual(list(self.etc.rglob("*.switchkit")), [])
        self.put("udev/rules.d/60-openrgb.rules", "mine")
        self.tool.back(["udev/rules.d/60-openrgb.rules"])
        self.assertEqual(self.tool.sets()[0]["action"], "removed")

    def test_half_done_is_taken_back(self):
        self.put("hosts", "broken")
        self.put("pam.d/login", "broken too")
        real = self.tool.copy

        def full(old, new):
            if new == self.etc / "pam.d/login" and old == self.originals / "pam.d/login":
                raise OSError(28, "No space left on device")
            real(old, new)
        with unittest.mock.patch.object(self.tool, "copy", full), self.assertRaisesRegex(OSError, "No space.*as it was"):
            self.tool.back(["hosts", "pam.d/login"])
        self.assertEqual(((self.etc / "hosts").read_text(), (self.etc / "pam.d/login").read_text()), ("broken", "broken too"))
        self.assertEqual(self.tool.sets(), [])   # nothing happened, so there's nothing to undo

    def test_nobody_gets_locked_out(self):
        """Getting the original always works. Undo doesn't bring back what would lock someone out."""
        modules = self.etc.parent / "security"
        modules.mkdir()
        (modules / "pam_unix.so").touch()
        good = types.SimpleNamespace(returncode=0)
        wrong = types.SimpleNamespace(returncode=1)
        with unittest.mock.patch.object(self.tool, "MODULES", modules), unittest.mock.patch.object(self.tool.subprocess, "run", return_value=good) as run:
            (self.etc / "pam.d/login").unlink()
            with self.assertRaisesRegex(OSError, "locked out"):
                self.tool.undo(self.tool.back(["pam.d/login"]))
            (self.etc / "sudoers").chmod(0o666)
            with self.assertRaisesRegex(OSError, "every program"):
                self.tool.undo(self.tool.back(["sudoers"]))
            self.put("sudoers", "nonsense")
            name = self.tool.back(["sudoers"])
            run.return_value = wrong
            with self.assertRaisesRegex(OSError, "mistake"):
                self.tool.undo(name)
            self.assertIn("/usr/sbin/visudo", run.call_args[0][0])
            self.put("pam.d/login", "-auth optional pam_gone.so\nauth required pam_strange.so\n")
            with self.assertRaisesRegex(OSError, "pam_strange.so"):
                self.tool.undo(self.tool.back(["pam.d/login"]))
            self.assertEqual(self.tool.different(), {})
            self.put("pam.d/login", "# pam_x.so\n-auth optional pam_gone.so\nauth required pam_unix.so\n")   # a good change can come back
            self.tool.undo(self.tool.back(["pam.d/login"]))
            self.assertEqual(self.tool.different(), {"pam.d/login": "changed"})

    def test_it_changes_nothing_else(self):
        self.put("passwd", "other")
        for path in ("passwd", "hosts", "../secret", "/etc/hosts"):
            with self.assertRaises(OSError):
                self.tool.back([path])
        self.assertEqual(self.tool.sets(), [])
        with self.assertRaises(OSError):
            self.tool.undo("../../x")
        # A folder that became a link to somewhere else is left alone.
        outside = self.etc.parent / "outside"
        outside.mkdir()
        shutil.rmtree(self.etc / "pam.d")
        (self.etc / "pam.d").symlink_to(outside)
        with self.assertRaises(OSError):
            self.tool.back(["pam.d/login"])
        self.assertEqual(list(outside.iterdir()), [])

    def test_old_ones_go(self):
        with unittest.mock.patch.object(self.tool, "SETS", 3):
            for at in range(5):
                self.put("hosts", f"broken {at}")
                self.tool.back(["hosts"])
        self.assertEqual(len(self.tool.sets()), 3)

    def test_restore_points(self):
        self.put("hosts", "mine")
        self.put("udev/rules.d/60-mine.rules", "mine")
        self.put("sudoers", "secret")
        (self.etc / "sudoers").chmod(0o440)
        (self.etc / "selinux/config").unlink()
        before = self.tool.different()
        with unittest.mock.patch.object(self.tool, "POINTS", self.etc.parent / "points"):
            self.tool.point("20270102-101500")
            self.assertEqual(self.tool.since("20270102-101500"), [])
            said = (self.tool.POINTS / "20270102-101500/list.json").read_text()
            self.assertIn(hashlib.sha256(b"mine").hexdigest(), said)
            self.assertNotIn(hashlib.sha256(b"secret").hexdigest(), said)   # everyone can read the list
            with self.assertRaises(OSError):   # a point never changes
                self.tool.point("20270102-101500")
            for wrong in ("../x", "20270102", ""):
                with self.assertRaises(OSError):
                    self.tool.point(wrong)
            # Then everything changes: back to the original, something else, gone, new, and one that wasn't touched then.
            (self.etc / "hosts").write_text("127.0.0.1 localhost\n")
            (self.etc / "udev/rules.d/60-mine.rules").unlink()
            (self.etc / "selinux/config").write_text("SELINUX=disabled\n")
            self.put("sysctl.d/new.conf", "new")
            self.put("pam.d/login", "changed")
            self.assertEqual({path for path, _source in self.tool.since("20270102-101500")},
                             {"hosts", "udev/rules.d/60-mine.rules", "selinux/config", "sysctl.d/new.conf", "pam.d/login"})
            self.assertEqual(self.tool.point_back("20270102-101500"), {"changed": 5, "left": []})
            self.assertEqual(self.tool.different(), before)
            self.assertEqual((self.etc / "hosts").read_text(), "mine")
            self.assertEqual(self.tool.since("20270102-101500"), [])
            # What could lock someone out stays, and the rest still goes back.
            self.put("hosts", "other")
            (self.etc / "pam.d/login").unlink()
            self.tool.point("20270102-111500")
            self.put("hosts", "third")
            self.put("pam.d/login", "good\n")
            self.assertEqual(self.tool.point_back("20270102-111500"), {"changed": 1, "left": ["pam.d/login"]})
            self.assertEqual(((self.etc / "hosts").read_text(), (self.etc / "pam.d/login").read_text()), ("other", "good\n"))
            with unittest.mock.patch.object(self.tool, "MOST_POINTS", 1):
                self.tool.point("20270103-111500")
            self.assertEqual([one.name for one in self.tool.POINTS.iterdir()], ["20270103-111500"])

    def test_the_password(self):
        policy = ET.parse(SYS / "usr/share/polkit-1/actions/io.github.switchkit.settings.policy").getroot().find("action")
        self.assertEqual({one.text for one in policy.find("defaults")}, {"auth_admin"})
        self.assertEqual(policy.find("annotate").text, "/usr/libexec/switchkit/settings")
        # -I: nothing from the folder or the surroundings of who started it gets loaded as administrator.
        self.assertEqual((SYS / "usr/libexec/switchkit/settings").read_text().split("\n")[0], "#!/usr/bin/python3 -I")

    def test_every_special_part_is_known(self):
        """Parts of the Restore page have names, and so has one of Your PC. Mixing them up broke that page on January 1."""
        text = (SYS / "usr/bin/switchkit-welcome").read_text()
        self.assertIn('if group.get("special") in RESTORE:', text)
        ours = set(re.findall(r'"(\w+)": \w+', re.search(r"^RESTORE = \{(.*)\}$", text, re.M)[1]))
        for page in json.loads((SYS / "usr/share/switchkit/welcome/pages.json").read_text())["pages"]:
            for group in page.get("groups", []):
                if "special" in group:
                    self.assertIn(group["special"], ours if page["name"] == "Restore" else {"pc"}, page["name"])

    def test_people_get_told_about_earlier_versions(self):
        slides = (ROOT / "installer/live/webui/switchkit.js").read_text()
        self.assertIn("It keeps earlier versions of your files for up to 30 days, and it's already on.", slides)
        pages = json.loads((SYS / "usr/share/switchkit/welcome/pages.json").read_text())["pages"]
        last = [one for one in pages if one.get("step")][-1]
        self.assertEqual(last["groups"][0]["cards"][0]["turn"], "/usr/libexec/switchkit/versions {}")
        tool = load("versions_gate", SYS / "usr/libexec/switchkit/versions")
        for can, mode, said in ((True, "on", "on"), (True, "off", "off"), (False, "on", "")):
            with unittest.mock.patch.multiple(tool, possible=lambda can=can: can, mode=lambda mode=mode: mode), unittest.mock.patch("builtins.print") as out:
                tool.main(["gate"])
            out.assert_called_once_with(said)

    def test_the_page_looks_for_deleted_files_itself(self):
        text = (SYS / "usr/bin/switchkit-welcome").read_text()
        part = text[text.index("def own_files(box):"):text.index("def system_settings(box):")]
        self.assertIn('box.connect("map", check)', part)
        self.assertIn('"$0" wanted && exec nice "$0" save', part)

    def test_the_page(self):
        fake = WelcomeWindow.fake()
        with unittest.mock.patch.dict(sys.modules, {"gi": fake, "gi.repository": fake.repository}):
            window = load("window_restore", SYS / "usr/bin/switchkit-welcome")
        window.SHARE = SYS / "usr/share/switchkit"
        page = next(one for one in window.pages() if one["name"] == window.UNDO)
        self.assertEqual([group["special"] for group in page["groups"]], list(window.RESTORE))
        entries = window.index({page["name"]: page})
        for typed in ("undo a mistake", "file history", "system restore", "time machine"):
            self.assertEqual(window.find(entries, typed)[0][0], "Restore", typed)
        self.assertIn("is the original", window.settings_words({"possible": True, "different": []}))
        self.assertIn("1 setting differs", window.settings_words({"different": [{}]}))
        self.assertEqual(window.setting_text({"how": "deleted", "path": "pam.d/login", "when": 0}), "Deleted.  /etc/pam.d/login")
        self.assertEqual(window.restore_question({"how": "added", "title": "Devices", "path": "x"})["button"], "Remove")
        self.assertIn("affects", window.restore_question({"how": "changed", "title": "Devices", "about": "What it affects.", "path": "x"})["text"])
        self.assertEqual([window.result_words(*one, "Sound: restored")[:2] for one in ((True, "id"), (False, "Error: Request dismissed"), (False, "No space left"))],
                         [("good", "Sound: restored"), ("info", "Nothing was changed"), ("look", "That didn't work")])
        with unittest.mock.patch.object(window, "am_pm", lambda: True):
            self.assertEqual(window.history_words({"when": 1, "action": "removed", "files": [{"title": "Devices", "path": "a"}]})[0], "Removed: Devices")


class TrashNoticed(unittest.TestCase):
    """Files in the Trash and a note that says it's empty: Sam's desktop on January 2."""
    def test_the_note_gets_right(self):
        with tempfile.TemporaryDirectory() as temp:
            home, tools = Path(temp), Path(temp, "tools")
            tools.mkdir()
            (tools / "kreadconfig6").write_text('#!/bin/sh\ncat "$HOME/note"\n')
            (tools / "kwriteconfig6").write_text('#!/bin/sh\nfor last; do :; done; echo "$last" > "$HOME/note"\n')
            (tools / "busctl").write_text("#!/bin/sh\nexit 1\n")
            for one in tools.iterdir():
                one.chmod(0o755)
            env = {"HOME": temp, "PATH": f"{tools}:{os.environ['PATH']}"}

            def note(before):
                (home / "note").write_text(before + "\n")
                subprocess.run([SYS / "usr/libexec/switchkit/trash-noticed"], env=env, check=True)
                return (home / "note").read_text().strip()
            self.assertEqual(note("true"), "true")   # no Trash at all
            (home / ".local/share/Trash/files").mkdir(parents=True)
            self.assertEqual(note("true"), "true")
            self.assertEqual(note("false"), "false")   # there can be files on another drive
            (home / ".local/share/Trash/files/old.py").touch()
            self.assertEqual(note("true"), "false")
        self.assertIn("switchkit-trash.path switchkit-trash.service", (ROOT / "build_files/build.sh").read_text())


class RestorePoints(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.tool = load("points", SYS / "usr/libexec/switchkit/points")
        self.config, self.flatpak = self.home / ".config", self.home / "flatpak"
        self.tool.subprocess = types.SimpleNamespace(run=unittest.mock.Mock(), DEVNULL=subprocess.DEVNULL, TimeoutExpired=subprocess.TimeoutExpired)
        patch = unittest.mock.patch.multiple(self.tool, CONFIG=self.config, STORE=self.home / "points", SYSTEM=self.home / "system", FLATPAKS=(self.flatpak,))
        patch.start()
        self.addCleanup(patch.stop)
        self.write("kwinrc", "one")
        self.write("autostart/steam.desktop", "x")
        self.write("switchkit/layout", "windows")
        self.write("switchkit/settled-0.9.3", "")
        self.write("switchkit/versions", "on")
        self.app("org.gimp.GIMP", "GIMP")

    def write(self, path, text):
        (self.config / path).parent.mkdir(parents=True, exist_ok=True)
        (self.config / path).write_text(text)

    def app(self, one, name):
        (self.flatpak / "app" / one).mkdir(parents=True)
        entry = self.flatpak / f"exports/share/applications/{one}.desktop"
        entry.parent.mkdir(parents=True, exist_ok=True)
        entry.write_text(f"[Desktop Entry]\nName={name}\n")

    def test_there_and_back(self):
        now = 1_800_000_000
        name = self.tool.make("hand", [], now)
        self.assertEqual(self.tool.subprocess.run.call_args[0][0], ["systemctl", "start", "--no-ask-password", f"switchkit-settings-point@{name}.service"])
        self.write("kwinrc", "two")
        self.write("krunnerrc", "new")
        self.write("somethingelserc", "stays")
        self.write("switchkit/layout", "mac")
        self.write("switchkit/versions", "off")
        (self.config / "autostart/steam.desktop").unlink()
        self.app("org.videolan.VLC", "VLC")
        shutil.rmtree(self.flatpak / "app/org.gimp.GIMP")
        found = self.tool.compare(name)
        self.assertEqual((found["added"], found["gone"]), ([{"id": "org.videolan.VLC", "name": "VLC"}], ["org.gimp.GIMP"]))
        self.tool.back(name, ["desktop"])
        self.assertEqual((self.config / "kwinrc").read_text(), "two")   # not while the desktop runs
        self.tool.apply()
        self.assertEqual([(self.config / one).read_text() for one in ("kwinrc", "switchkit/layout", "autostart/steam.desktop", "somethingelserc", "switchkit/versions")],
                         ["one", "windows", "x", "stays", "off"])
        self.assertFalse((self.config / "krunnerrc").exists())
        self.assertTrue((self.config / "switchkit/settled-0.9.3").exists())
        self.write("kwinrc", "three")
        self.tool.apply()   # only once
        self.assertEqual((self.config / "kwinrc").read_text(), "three")

    def test_only_newer_apps_go(self):
        name = self.tool.make("hand", [])
        self.app("org.videolan.VLC", "VLC")
        self.tool.subprocess.run.reset_mock()
        self.tool.subprocess.run.return_value = types.SimpleNamespace(returncode=0)
        self.tool.back(name, ["org.videolan.VLC", "org.gimp.GIMP", "--all"])
        self.assertEqual([one[0][0][1:] for one in self.tool.subprocess.run.call_args_list], [["--remove", "org.videolan.VLC"]])
        for wrong in ("../points", "20270102-000000"):
            with self.assertRaises(OSError):
                self.tool.back(wrong, ["desktop"])

    def test_several_apps_share_one(self):
        now = 1_800_000_000
        first = self.tool.make("app", ["GIMP"], now)
        self.assertEqual(self.tool.make("app", ["VLC"], now + 60), first)
        self.assertEqual(self.tool.listed()[0]["title"], "Before installing GIMP, VLC")
        self.assertNotEqual(self.tool.make("app", ["Krita"], now + 3600), first)
        by_hand = self.tool.make("hand", [], now + 3601)
        for at in range(20):
            self.tool.make("update", [], now + 4000 + at)
        kept = self.tool.listed()
        self.assertEqual(len(kept), 11)
        self.assertIn(by_hand, [one["id"] for one in kept])

    def test_the_store_always_goes_on(self):
        self.tool.make = unittest.mock.Mock(side_effect=OSError("full"))
        for stage, kind, answer in (("setup", "install", ["ok"]), ("setup", "update", ["pass"]), ("action", "install", []), ("teardown", "install", ["continue"])):
            said = []
            with unittest.mock.patch.dict(os.environ, {"BAZAAR_HOOK_STAGE": stage, "BAZAAR_TS_TYPE": kind, "BAZAAR_TS_APPID": "org.gimp.GIMP"}), \
                    unittest.mock.patch("sys.stderr"):
                self.tool.bazaar(said.append)
            self.assertEqual(said, answer)
        self.tool.make.assert_called_once_with("app", ["GIMP"])

    def test_the_command_still_runs(self):
        home = self.home / "nothing"
        home.write_text("in the way")   # so no point can be made
        done = subprocess.Popen([str(SYS / "usr/libexec/switchkit/points"), "before", "app", "GIMP", "--", "sh", "-c", "echo installed; exit 3"],
                                env={**os.environ, "HOME": str(self.home), "XDG_DATA_HOME": str(home)}, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
        self.assertEqual((done.communicate()[0], done.returncode), ("installed\n", 3))

    def test_it_is_in_place(self):
        rule = (SYS / "usr/share/polkit-1/rules.d/60-switchkit-points.rules").read_text()
        self.assertIn("switchkit-settings-point@[0-9]{8}-[0-9]{6}", rule)
        self.assertIn("settings point %i", (SYS / "usr/lib/systemd/system/switchkit-settings-point@.service").read_text())
        self.assertIn("points apply", (SYS / "etc/xdg/plasma-workspace/env/switchkit-point.sh").read_text())
        self.assertIn("points bazaar", (ROOT / "build_files/build.sh").read_text())


class UndoPage(unittest.TestCase):
    def test_words(self):
        fake = WelcomeWindow.fake()
        with unittest.mock.patch.dict(sys.modules, {"gi": fake, "gi.repository": fake.repository}):
            window = load("window_undo", SYS / "usr/bin/switchkit-welcome")
        now = time.mktime((2027, 1, 2, 9, 0, 0, 0, 0, -1))
        with unittest.mock.patch.object(window, "am_pm", lambda: True):
            self.assertEqual([window.when_words(now - back, now) for back in (3600, 86400, 3 * 86400, 20 * 86400)],
                             ["Today, 8:00 AM", "Yesterday, 9:00 AM", "Dec 30, 2026, 9:00 AM", "Dec 13, 2026, 9:00 AM"])
        self.assertEqual([window.file_size(n) for n in (3, 34000, 2_400_000)], ["3 bytes", "34 KB", "2 MB"])
        for now, words, bad in (({"possible": False}, "needs Btrfs", True), ({"mode": "off"}, "Off. Turn it on", False),
                                ({"mode": "on", "state": "full"}, "almost full", True), ({"mode": "on"}, "first time", False),
                                ({"mode": "on", "saved": 1, "state": "many"}, "left out", False)):
            said = window.saving_words(now)
            self.assertIn(words, said[0])
            self.assertEqual(said[1], bad)

    def test_new_accounts_have_it_and_others_get_asked(self):
        for before, picked, told in (((), "on\n", False), (("settled-0.8.1",), None, True), (("versions",), "off\n", False)):
            with tempfile.TemporaryDirectory() as temp, unittest.mock.patch.object(switchkit, "STATE", Path(temp)), \
                    unittest.mock.patch.object(switchkit, "say") as say:
                for one in before:
                    Path(temp, one).write_text("off\n")
                switchkit.earlier_versions()
                switchkit.earlier_versions()
                there = Path(temp, "versions")
                self.assertEqual(there.read_text() if there.exists() else None, picked)
                self.assertEqual(say.call_count, 1 if told else 0)   # once, not at every sign-in

    def test_the_right_click_and_the_clock(self):
        menu = (SYS / "usr/share/kio/servicemenus/switchkit-versions.desktop")
        self.assertIn("Exec=switchkit-welcome --versions %f", menu.read_text())
        self.assertTrue(os.access(menu, os.X_OK))   # KDE doesn't trust it otherwise
        self.assertIn("switchkit-versions.timer", (ROOT / "build_files/build.sh").read_text())
        self.assertIn("ExecCondition=/usr/libexec/switchkit/versions wanted", (SYS / "usr/lib/systemd/user/switchkit-versions.service").read_text())


class Epic(unittest.TestCase):
    def test_it_installs_once_and_goes_away(self):
        with tempfile.TemporaryDirectory() as tmp:
            good, bad = Path(tmp, "good"), Path(tmp, "bad")
            shutil.copy("/bin/true", good)
            bad.write_text("<html>moved</html>")
            app, entry = Path(tmp, "Applications/EpicGamesLauncher.AppImage"), Path(tmp, "data/applications/switchkit-epic.desktop")

            def run(what, url):
                os.environ.pop("XDG_CONFIG_HOME", None)
                return subprocess.run(["bash", str(SYS / "usr/libexec/switchkit/open-epic"), what], capture_output=True, text=True,
                                      env={**os.environ, "HOME": tmp, "XDG_DATA_HOME": f"{tmp}/data", "SWITCHKIT_EPIC": f"file://{url}"})
            self.assertEqual(run("--install", bad).returncode, 1)
            self.assertEqual(list(Path(tmp, "Applications").iterdir()), [])
            done = run("--install", good)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertTrue(os.access(app, os.X_OK))
            self.assertIn(f'Exec="{app}"', entry.read_text())
            login = Path(tmp, ".config/autostart/epic-games-launcher.desktop")
            with unittest.mock.patch.object(switchkit, "CONFIG", Path(tmp, ".config")):
                switchkit.main(["epic", "on"])
                self.assertIn("/Applications/EpicGamesLauncher.AppImage --autostart\n", login.read_text())
                switchkit.main(["epic", "off"])
                self.assertFalse(login.exists())
                switchkit.main(["epic", "on"])
            # Found and closed like the real one: a program in the folder that an AppImage unpacks itself to.
            with tempfile.TemporaryDirectory(prefix=".mount_EpicGa", dir="/tmp") as unpacked:
                shutil.copy(shutil.which("sleep"), Path(unpacked, "launcher"))
                launcher = subprocess.Popen([Path(unpacked, "launcher"), "60"])
                threading.Thread(target=launcher.wait, daemon=True).start()
                time.sleep(0.3)
                self.assertEqual(switchkit.epic_status(), "open")
                game = subprocess.Popen(["sleep", "60"], env={**os.environ, "WINEPREFIX": "/x/com.epicgames.eglv2/compat/compatdata/Fortnite/pfx"})
                time.sleep(0.3)
                self.assertEqual(switchkit.epic_status(), "game")
                game.kill()
                game.wait()
                self.assertTrue(switchkit.epic_closes())
                self.assertEqual(switchkit.epic_status(), "closed")
            # Epic's own switch says the same, and nothing else in its file changes.
            settings = Path(tmp, "app-settings.json")
            settings.write_text('{"locale": null, "startOnBoot": true, "proxyAddress": "secret"}')
            settings.chmod(0o600)
            with unittest.mock.patch.multiple(switchkit, CONFIG=Path(tmp, ".config"), EPIC_SETTINGS=settings, say=lambda *_: None):
                with unittest.mock.patch.object(switchkit, "epic_status", lambda: "game"):
                    self.assertEqual(switchkit.main(["epic", "off"]), 1)
                with unittest.mock.patch.multiple(switchkit, epic_status=lambda: "open", epic_closes=lambda: False):
                    self.assertEqual(switchkit.main(["epic", "off"]), 1)   # it didn't close, so nothing changes
                self.assertTrue(login.exists() and json.loads(settings.read_text())["startOnBoot"])
                with unittest.mock.patch.multiple(switchkit, epic_status=lambda: "open", epic_closes=lambda: True), \
                        unittest.mock.patch.object(switchkit.subprocess, "Popen") as again:
                    self.assertEqual(switchkit.main(["epic", "off"]), 0)
                self.assertEqual(again.call_args[0][0][-1], "--autostart")
                self.assertEqual(json.loads(settings.read_text()), {"locale": None, "startOnBoot": False, "proxyAddress": "secret"})
                self.assertEqual(stat.S_IMODE(settings.stat().st_mode), 0o600)
                self.assertFalse(login.exists())
                for strange in ("[]", "nonsense", '{"startOnBoot": "maybe"}'):
                    settings.write_text(strange)
                    switchkit.main(["epic", "on"])
                    self.assertEqual(settings.read_text(), strange)
            self.assertNotIn("install-window", (SYS / "usr/libexec/switchkit/open-epic").read_text())   # no terminal
            run("--remove", good)
            self.assertFalse(app.exists() or entry.exists() or login.exists())


class Fortnite(unittest.TestCase):
    """The real answers of Sam's desktop on January 1, 2027, before and after."""
    HEAD = "\x1b[1mEasy Anti-Cheat Linux v2 readiness check\x1b(B\x1b[m\nRequirements: https://www.easy.ac/support/articles#linux-setup\n\n"
    GOOD = ("[PASS] Secure Boot enabled\n[PASS] Only well-known Machine Owner Keys\n[PASS] TPM 2.0\n[PASS] Measured boot\n"
            "       The boot manager recorded its measurements\n[PASS] Signed kernel\n       Kernel 7.3.9 is signed by 'ublue kernel'\n"
            "[PASS] Signed kernel modules\n       All 129 loaded modules are signed\n")
    BEFORE = (HEAD + GOOD + "\x1b[31m\x1b[1m[FAIL]\x1b(B\x1b[m IOMMU enabled, passthrough disabled\n"
              "       EAC needs iommu.passthrough=0 and intel_iommu=on on the kernel command line\n[FAIL] Kernel lockdown integrity mode\n"
              "       Lockdown mode is 'none'. EAC needs lockdown=integrity on the kernel command line.\n[FAIL] Kexec disabled\n"
              "       Kexec is enabled. EAC needs sysctl.kernel.kexec_load_disabled=1 on the kernel command line\n[PASS] BPF LSM active\n\n"
              "3 of 10 checks failed. Fix the items above, then reboot and run this again.\nKernel argument changes take effect after a reboot.\n")
    AFTER = (HEAD + GOOD + "[PASS] IOMMU enabled, passthrough disabled\n[PASS] Kernel lockdown integrity mode\n       Lockdown mode is 'integrity'\n"
             "[PASS] Kexec disabled\n[PASS] BPF LSM active\n\nAll 10 checks passed. This system meets the EAC Linux v2 requirements.\n")
    OFFER = "\nTo set the kernel arguments EAC needs, run ujust check-anticheat --set-kargs\n"

    def setUp(self):
        self.tool = load("fortnite", SYS / "usr/libexec/switchkit/fortnite")

    def test_what_it_says(self):
        before = self.tool.lines(self.BEFORE + self.OFFER)
        self.assertEqual([kind for kind, *_ in before], ["good"] * 6 + ["look"] * 3 + ["good", "next"])
        self.assertEqual(before[-1][1], "settings")
        self.assertEqual({more for kind, _words, more in before if kind == "look"}, {self.tool.OFFERED})
        after = self.tool.lines(self.AFTER)
        self.assertEqual([kind for kind, *_ in after], ["good"] * 10 + ["next"])
        self.assertEqual(after[-1][1], "passed")
        # A change that waits for a restart, in both ways it says so, also when everything passes now.
        for text in (self.BEFORE + "\nThis will run: rpm-ostree kargs\nDone. Reboot to apply, then run 'ujust check-anticheat' to check.\n",):
            self.assertEqual(self.tool.lines(text, "ready")[-1][1], "restart")
        self.assertEqual(self.tool.what_next(self.BEFORE + "\nEAC's kernel arguments are set for the next boot. Reboot to apply them.\n"), "restart")

    def test_what_only_a_person_can_do(self):
        text = self.BEFORE.replace("[PASS] TPM 2.0", "[FAIL] TPM 2.0\n       No TPM found. Enable it in your BIOS").replace(
            "EAC needs iommu.passthrough=0 and intel_iommu=on on the kernel command line", "Enable IOMMU (AMD-Vi) in your BIOS")
        found = {words: more for _kind, words, more in self.tool.lines(text)}
        self.assertEqual(found["next" if "next" in found else "stuck"], "")
        self.assertIn("fTPM", found["No security chip (TPM 2.0) found"])
        self.assertIn("BIOS", found["Devices could read all of the memory (IOMMU)"])
        self.assertNotIn(self.tool.OFFERED, found.values())   # there's no button to set them
        refused = self.tool.lines(self.BEFORE + "\nCan't set EAC's kernel arguments. Secure Boot is off.\n", "ready")[-1]
        self.assertEqual(refused[1], "failed")
        self.assertIn("Secure Boot is off", refused[2])

    def test_it_says_yes_for_people_only_when_they_asked_for_a_change(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "ujust").write_text('#!/bin/sh\nread -r said\necho "$*|$said" >> "$LOG"\nexit ${CODE:-0}\n')
            Path(tmp, "ujust").chmod(0o755)
            log = Path(tmp, "log")

            def run(what, code="0"):
                return subprocess.run([sys.executable, str(SYS / "usr/libexec/switchkit/fortnite"), what], capture_output=True, text=True,
                                      env={**os.environ, "SWITCHKIT_ANTICHEAT": f"{tmp}/ujust", "LOG": str(log), "CODE": code}).stdout
            for what in ("check", "ready", "undo"):
                run(what)
            self.assertEqual(log.read_text().splitlines(), ["check-anticheat|", "check-anticheat --set-kargs|y", "check-anticheat --unset-kargs|y"])
            self.assertEqual(run("check", "126"), "next\tpassword\t\n")


class GoBack(unittest.TestCase):
    """Nothing happens without a clear yes, and the questions have our look."""
    def run_it(self, versions, answers, works=True):
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp, "log")
            log.touch()
            Path(tmp, "go-back").write_text((SYS / "usr/libexec/switchkit/go-back").read_text())
            Path(tmp, "answers").write_text("\n".join(map(str, answers)) + "\n")
            for name, code in {
                    "ask-window": f'echo "ask $2|$4|$5" >> {log}; code=$(head -n 1 {tmp}/answers); sed -i 1d {tmp}/answers; exit $code',
                    "kdialog": f"echo kdialog >> {log}", "updates": "echo 0.9.3", "systemctl": f"echo restart >> {log}",
                    "rpm-ostree": f"if [ $1 = status ]; then echo '{json.dumps({'deployments': [{'staged': False}] * versions})}'; "
                                  f"else echo rollback >> {log}; echo problem; {'true' if works else 'false'}; fi"}.items():
                Path(tmp, name).write_text(f"#!/usr/bin/env bash\n{code}\n")
                Path(tmp, name).chmod(0o755)
            subprocess.run(["bash", f"{tmp}/go-back"], env={"PATH": f"{tmp}:{os.environ['PATH']}"}, check=False)
            return log.read_text().splitlines()

    def test_every_way(self):
        first = "ask Go back to 0.9.3?|Go back|Cancel"
        self.assertEqual(self.run_it(1, [0]), ["ask There's nothing to go back to yet|OK|"])
        self.assertEqual(self.run_it(2, [5]), [first])
        done = "ask 0.9.3 starts with the next restart|Restart now|Later"
        self.assertEqual(self.run_it(2, [0, 5]), [first, "rollback", done])
        self.assertEqual(self.run_it(2, [0, 0]), [first, "rollback", done, "restart"])
        self.assertEqual(self.run_it(2, [0, 0], works=False), [first, "rollback", "ask Nothing was changed|Close|"])
        self.assertEqual(self.run_it(2, [3, 5])[:3], [first, "kdialog", "rollback"])   # ours can't open


class Lights(unittest.TestCase):
    def test_they_go_on_and_what_someone_picked_stays(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            settings = home / ".var/app/org.openrgb.OpenRGB/config/OpenRGB/OpenRGB.json"
            entry = home / "config/autostart/org.openrgb.OpenRGB.desktop"
            with unittest.mock.patch.object(switchkit.Path, "home", return_value=home), \
                    unittest.mock.patch.object(switchkit, "CONFIG", home / "config"):
                switchkit.main(["lights"])
                new = json.loads(settings.read_text())
                self.assertTrue(new["UserInterface"]["minimize_on_close"] and new["AutoStart"]["enabled"])
                self.assertEqual(new["ProfileManager"]["open_profile"], {"enabled": True, "name": "My lights"})
                self.assertIn("--startminimized", entry.read_text())
                entry.unlink()
                mine = {"Devices": {"size": 120}, "UserInterface": {"minimize_on_close": False}, "AutoStart": {"enabled": False},
                        "ProfileManager": {"open_profile": {"enabled": True, "name": "Daily-Lights"}}}
                settings.write_text(json.dumps(mine))
                switchkit.main(["lights"])
                now = json.loads(settings.read_text())
                self.assertEqual(now["Devices"], mine["Devices"])
                self.assertFalse(now["UserInterface"]["minimize_on_close"] or now["AutoStart"]["enabled"] or entry.exists())
                self.assertEqual(now["ProfileManager"]["open_profile"]["name"], "Daily-Lights")
                settings.write_text("broken")   # never lost, only left alone
                switchkit.main(["lights"])
                self.assertEqual((settings.read_text(), entry.exists()), ("broken", False))


class NewerLights(unittest.TestCase):
    def test_the_list_only_gives_access_to_single_devices(self):
        rules = (SYS / "usr/lib/udev/rules.d/61-openrgb-newer.rules").read_text().splitlines()
        rules = [line for line in rules if not line.startswith("#")]
        self.assertTrue(any('"0b05"' in line and '"18ae"' in line for line in rules))
        for line in rules:
            self.assertRegex(line, r'^SUBSYSTEMS=="usb\|hidraw", ATTRS\{idVendor\}=="[0-9a-f]{4}", ATTRS\{idProduct\}=="[0-9a-f]{4}", TAG\+="uaccess"$')


class OpenLights(unittest.TestCase):
    def test_never_a_second_one(self):
        fake = unittest.mock.MagicMock()
        fake.repository.GLib.Error = type("Error", (Exception,), {})
        with unittest.mock.patch.dict(sys.modules, {"gi": fake, "gi.repository": fake.repository}):
            tool = load("open_lights", SYS / "usr/libexec/switchkit/open-lights")
        steps = []
        # (its icons, one look after the other; is it running; has it a window) and what has to happen
        for icons, there, window, wanted in (([("x", "/y")], True, False, ["show"]), ([("x", "/y")], True, True, []),
                                             ([None, None, ("x", "/y")], True, False, ["show"]), ([None], False, False, ["start"])):
            steps.clear()
            with unittest.mock.patch.multiple(tool, start_menu=lambda: None, icon=unittest.mock.Mock(side_effect=icons), running=lambda there=there: there,
                                              to_front=lambda _bus, window=window: window, show=lambda *_: steps.append("show"), time=unittest.mock.Mock()), \
                    unittest.mock.patch.object(tool.subprocess, "run", side_effect=lambda *_a, **_k: steps.append("start") or unittest.mock.Mock(returncode=0)):
                self.assertEqual(tool.main([]), 0)
            self.assertEqual(steps, wanted)


class Steam(unittest.TestCase):
    def test_turns_on_and_off(self):
        with tempfile.TemporaryDirectory() as tmp:
            old, switchkit.CONFIG = switchkit.CONFIG, Path(tmp)
            try:
                entry = Path(tmp) / "autostart/steam.desktop"
                switchkit.main(["steam", "on"])
                self.assertIn("Exec=steam -silent", entry.read_text())
                switchkit.main(["steam", "off"])
                self.assertFalse(entry.exists())
            finally:
                switchkit.CONFIG = old


def cards(page):
    return [c for group in [page, *page.get("groups", [])] for c in group.get("cards", [])]


class GoingBack(unittest.TestCase):
    """After going back, the same version must not come back by itself."""
    check = load("update_wanted", SYS / "usr/libexec/switchkit/update-wanted")

    def wanted(self, here, other, newest, staged=None):
        def one(version):
            return version and {"image": {"image": {"image": "ghcr.io/x/y:latest"}, "timestamp": f"2026-12-2{version}T00:00:00Z",
                                          "imageDigest": f"sha256:{version}"}}
        asked = []
        go = self.check.wanted({"booted": one(here), "rollback": one(other), "staged": staged},
                               lambda image: asked.append(image) or f"sha256:{newest}")
        return go, bool(asked)

    def test_waits_only_after_going_back(self):
        self.assertEqual(self.wanted(4, 3, 5), (True, False))    # a normal PC, not even a question to the server
        self.assertEqual(self.wanted(4, None, 5), (True, False)) # a fresh install
        self.assertEqual(self.wanted(3, 4, 4), (False, True))    # went back, and nothing newer yet
        self.assertEqual(self.wanted(3, 4, 5), (True, True))     # went back, and a newer one is out

    def test_the_hold_is_on_the_background_update_only(self):
        self.assertTrue((SYS / "usr/lib/systemd/system/uupd.service.d/10-switchkit-went-back.conf").exists())
        self.assertFalse((SYS / "usr/lib/systemd/system/uupd-manual.service.d").exists())


class VmClipboard(unittest.TestCase):
    """Text goes from the new clipboard to the one VMware sees. Files are left alone."""
    def copy(self, types, text, state=""):
        with tempfile.TemporaryDirectory() as temp:
            fakes = {"systemd-detect-virt": "echo vmware", "wl-paste": f"printf '{types}'",
                     "xclip": f'if [[ "$*" == *-out* ]]; then echo -n old; else cat > {temp}/x11; fi'}
            for name, code in fakes.items():
                Path(temp, name).write_text(f"#!/usr/bin/env bash\n{code}\n")
                Path(temp, name).chmod(0o755)
            subprocess.run(["bash", str(SYS / "usr/libexec/switchkit/vm-clipboard"), "--copy"], input=text, text=True, check=True,
                           env={"PATH": f"{temp}:{os.environ['PATH']}", "WAYLAND_DISPLAY": "x", "CLIPBOARD_STATE": state})
            return Path(temp, "x11").read_text() if Path(temp, "x11").exists() else None

    def test_passes_on_text_but_not_files_or_passwords(self):
        self.assertEqual(self.copy("text/plain\\n", "hello\n"), "hello\n")
        self.assertIsNone(self.copy("text/uri-list\\ntext/plain\\n", "file:/tmp/VMwareDnD/a/new 3.txt"))
        self.assertIsNone(self.copy("text/plain\\n", "secret", "sensitive"))


class Updates(unittest.TestCase):
    """The Updates page looks first and asks. What it says has to be true in every state."""
    tool = load("updates_tool", SYS / "usr/libexec/switchkit/updates")

    @classmethod
    def setUpClass(cls):
        fake = WelcomeWindow.fake()
        with unittest.mock.patch.dict(sys.modules, {"gi": fake, "gi.repository": fake.repository}):
            cls.window = load("window3", SYS / "usr/bin/switchkit-welcome")

    HERE = {"booted": True, "container-image-reference": "ostree-unverified-registry:ghcr.io/someone/testo:test",
            "container-image-reference-digest": "sha256:old", "checksum": "a", "serial": 0, "timestamp": 1}

    def look(self, server, extra=()):
        def answer(*command, limit=90):
            if command[0] == "rpm-ostree":
                return {"deployments": [*extra, self.HERE]}
            self.assertEqual(command[:3], ("skopeo", "inspect", "--no-tags"))
            found = server[command[3]]
            if isinstance(found, Exception):
                raise found
            return found
        with unittest.mock.patch.object(self.tool, "answer", answer), \
                unittest.mock.patch.object(self.tool, "version_of", lambda one: (one.get("v", "0.7.2"), "12262026")):
            return self.tool.look()

    NEW = {"Digest": "sha256:new", "LayersData": [{"Digest": "a", "Size": 5}, {"Digest": "b", "Size": 700}],
           "Labels": {"io.github.switchkit.version": "0.7.3", "io.github.switchkit.build": "12272026", "io.github.switchkit.notes": "One|Two"}}
    PLACE = "docker://ghcr.io/someone/testo"

    def test_look(self):
        old = {"Digest": "sha256:old", "LayersData": [{"Digest": "a", "Size": 5}]}
        found = self.look({f"{self.PLACE}:test": self.NEW, f"{self.PLACE}@sha256:old": old})
        self.assertEqual((found["state"], found["new"]["version"], found["new"]["size"], found["new"]["notes"]), ("new", "0.7.3", 700, ["One", "Two"]))
        # The old one can be gone from the server. Then no size, and never a wrong one.
        self.assertIsNone(self.look({f"{self.PLACE}:test": self.NEW, f"{self.PLACE}@sha256:old": RuntimeError("gone")})["new"]["size"])
        self.assertEqual(self.look({f"{self.PLACE}:test": {"Digest": "sha256:old"}})["state"], "none")
        lost = self.look({f"{self.PLACE}:test": RuntimeError("dial tcp: lookup ghcr.io: no such host")})
        self.assertEqual((lost["state"], lost["why"]), ("error", "offline"))
        self.assertEqual(self.look({f"{self.PLACE}:test": RuntimeError("500")})["why"], "server")
        self.assertEqual(self.look({}, [{"staged": True, "v": "0.7.3"}])["state"], "ready")

    def test_progress(self):
        start = ("Pulling manifest: ostree-unverified-registry:ghcr.io/x/y:test\nostree chunk layers already present: 31\n"
                 "ostree chunk layers needed: 2 (60.0 MB)\ncustom layers needed: 1 (1.94 GB)\n")
        one = "[0/3] Fetching ostree chunk 597ed862bdf6 (20.0 MB)... done\n"
        self.assertEqual(self.tool.progress(""), (0.0, "Looking at what's new"))
        self.assertAlmostEqual(self.tool.progress(start + one)[0], 0.95 * 20 / 2000, places=2)
        # A large part says nothing while it comes in, so the network's own count fills in.
        middle = start + one + "[1/3] Fetching layer 5acd287c8fa2 (1.94 GB)..."
        self.assertAlmostEqual(self.tool.progress(middle, 1_000_000_000)[0], 0.475, places=2)
        self.assertLessEqual(self.tool.progress(middle, 99_000_000_000)[0], 0.95)
        self.assertEqual(self.tool.progress(middle + " done\nStaging deployment...")[1], "Getting it ready")

    def test_about_shows_the_version_and_if_there_is_a_newer_one(self):
        def said(last, job=None):
            return self.window.version_words("Testo", "0.8.2", "12302026", last, job or {})
        checked = {"checked": 1798650480, "version": "0.8.2"}
        self.assertEqual(said({})[0], "Testo 0.8.2")
        self.assertIn("Build 12302026", said({})[1])
        self.assertIn("Not checked", said({})[1])
        self.assertIn("This is the newest version. Last checked", said({**checked, "state": "none"})[1])
        self.assertIn("0.9 is available", said({**checked, "state": "new", "new": {"version": "0.9"}})[1])
        self.assertIn("next restart", said(checked, {"state": "ready", "version": "0.9"})[1])
        # Right after an update, the last look was from the version before.
        self.assertIn("Not checked", said({"checked": 1, "state": "none", "version": "0.8.1"})[1])
        # Sam's virtual machine, December 30: 0.8.2 said that 0.8.2 is available.
        self.assertIn("Not checked", said({"checked": 1, "state": "new", "version": "0.8.1", "new": {"version": "0.8.2"}})[1])
        self.assertEqual(self.window.last_look({"version": "0.8.2", "build": "12302026"}, "0.8.2", "12312026"), {})

    def test_times_look_like_the_clock_in_the_taskbar(self):
        noon = 1798650480
        with tempfile.TemporaryDirectory() as temp, unittest.mock.patch.dict(os.environ, XDG_CONFIG_HOME=temp, LC_ALL="", LC_TIME=""):
            place = Path(temp, "plasma-org.kde.plasma.desktop-appletsrc")
            for picked, region, half in ((None, "en_US.UTF-8", True), (None, "de_DE.UTF-8", False), ("2", "en_US.UTF-8", False),
                                         ("0", "de_DE.UTF-8", True), ("1", "en_US.UTF-8", True)):
                place.write_text("[General]\n" + (f"use24hFormat={picked}\n" if picked else ""))
                os.environ["LANG"] = region
                self.assertEqual(self.tool.am_pm(), half, (picked, region))
                self.assertEqual("M" in self.tool.clock(noon), half)

    def test_progress_when_the_system_says_nothing(self):
        whole = 1_300_000_000
        self.assertEqual(self.tool.progress("", 5_000_000, whole)[1], "Looking at what's new")
        self.assertEqual(self.tool.progress("", 650_000_000, whole), (0.45, "Downloading"))
        self.assertIn("Putting it together", self.tool.progress("", 1_345_000_000, whole)[1])
        self.assertEqual(self.tool.progress("", 650_000_000), (0.0, "Downloading"))   # the size isn't known

    def test_get_writes_down_how_it_ended(self):
        with tempfile.TemporaryDirectory() as temp:
            here = Path(temp, "update.json")
            for text, code, state, why in (("Staging deployment... done", 0, "ready", ""), ("No upgrade available.", 0, "none", ""),
                                           ("error: No space left on device", 1, "failed", "full"), ("error: Transaction in progress: upgrade", 1, "failed", "busy")):
                with unittest.mock.patch.multiple(self.tool, NOW=here, FINISHED=Path(temp, "finished"), HISTORY=Path(temp, "history.json"), look=lambda: {}, bytes_received=lambda: 0):
                    with unittest.mock.patch("builtins.print"):
                        self.assertEqual(self.tool.get(["sh", "-c", f"echo '{text}'; exit {code}"]), code)
                now = json.loads(here.read_text())
                self.assertEqual((now["state"], now["why"]), (state, why))
                self.assertTrue(Path(temp, "finished").exists())

    def test_words(self):
        def say(found, job=None):
            return self.window.update_words(found, job or {}, "Testo")
        base = {"version": "0.7.2", "checked": 100}
        new = {**base, "state": "new", "new": {"version": "0.7.3", "build": "12272026", "size": 1_420_000_000}}
        self.assertEqual(say(new)[1], "Testo 0.7.3 is available")
        self.assertIn("You have 0.7.2.", say(new)[2])
        self.assertIn("1.4 GB to download", say(new)[2])
        self.assertEqual(say(new)[3:], ("Update now", "Later"))
        self.assertIn("newer build", say({**new, "new": {"version": "0.7.2"}})[1])
        self.assertEqual(say({**base, "state": "none"})[1], "You're up to date")
        # Not being able to look must never read as being up to date.
        for why in ("offline", "server", "strange"):
            self.assertEqual(say({**base, "state": "error", "why": why})[1], "Couldn't check for updates")
        self.assertIsNone(say({})[3])
        self.assertIsNone(say(new, {"state": "running", "version": "0.7.3"})[3])
        self.assertEqual(say(new, {"state": "ready", "version": "0.7.3", "finished": 1})[3], "Restart now")
        self.assertEqual(say(new, {"state": "failed", "finished": 200, "why": "full"})[3], "Try again")
        self.assertEqual(say(new, {"state": "failed", "finished": 50})[3], "Update now")   # looked again since
        # The automatic update is at it, so there's nothing to click. Sam's desktop, December 31, 2026.
        waiting = self.window.update_words(new, {}, "Testo", busy=True)
        self.assertIn("already updating", waiting[1])
        self.assertIn("Testo 0.7.3", waiting[2])
        self.assertEqual(waiting[3:], (None, None))
        self.assertEqual(self.window.update_words({**base, "state": "ready"}, {}, "Testo", busy=True)[3], "Restart now")

    def test_notes_fit_on_the_page(self):
        notes = [line for line in (ROOT / "whats-new.txt").read_text().splitlines() if line and not line.startswith("#")]
        self.assertTrue(1 <= len(notes) <= 5)
        self.assertFalse([one for one in notes if len(one) > 90 or "|" in one])

    def test_search(self):
        everything = {p["name"]: p for p in json.loads((SYS / "usr/share/switchkit/welcome/pages.json").read_text())["pages"]}
        entries = self.window.index(everything)
        for typed, first in (("task manager", "Hardware monitor"), ("bitlocker", "Turn on Windows' encryption (BitLocker) next to this system"),
                             ("printer", "Add a printer"), ("windows update", "Check for updates"), ("outlook", "Email, like Outlook"),
                             ("firewall", "Firewall is on"), ("rollback", "Go back to the version before"), ("dual boot", "Windows on this PC"),
                             ("antivirus", "Virus scanner"), ("defender", "Virus scanner"), ("kali", "Kali Linux tools"),
                             ("nmap", "Kali Linux tools"), ("lockdown", "Lockdown"), ("privacy", "Privacy mode"), ("keepassxc", "KeePassXC")):
            found = self.window.find(entries, typed)
            self.assertIn(first, [title for _page, title, _text in found[:3]], typed)
        self.assertEqual(self.window.find(entries, "   "), [])
        self.assertEqual(self.window.find(entries, "qwertz"), [])
        titles = [(page, title) for page, title, *_ in entries]
        self.assertEqual(len(titles), len(set(titles)))   # the search finds a card by its title


class WhatOpensAFile(unittest.TestCase):
    """ChatGPT opened Sam's Excel and PowerPoint files (December 31, 2026)."""
    def test_office_files_open_in_an_office_app(self):
        text = (SYS / "etc/xdg/kde-mimeapps.list").read_text().split("[Removed")[0]
        for end in ("wordprocessingml.document", "spreadsheetml.sheet", "presentationml.presentation", "msword", "ms-excel", "ms-powerpoint"):
            self.assertRegex(text, rf"{re.escape(end)}=org\.onlyoffice\.desktopeditors\.desktop;org\.libreoffice\.LibreOffice\.\w+\.desktop;")

    def test_a_pdf_says_pdf(self):
        for name in ("large", "22", "16"):
            picture = (SYS / f"usr/share/switchkit/art/pdf/{name}.svg").read_text()
            xml.dom.minidom.parseString(picture)
            self.assertNotIn("<text", picture)

    def test_where_the_settings_are(self):
        tool, env = str(SYS / "usr/libexec/switchkit/qtpaths"), {"HOME": "/home/x", "PATH": os.environ["PATH"]}
        ask = lambda *words: subprocess.run([tool, *words], capture_output=True, text=True, env=env).stdout.strip()  # noqa: E731
        self.assertEqual(ask("--writable-path", "ConfigLocation"), "/home/x/.config")
        self.assertEqual(ask("--writable-path", "ApplicationsLocation"), "/home/x/.local/share/applications")
        self.assertEqual(ask("--paths", "ApplicationsLocation"), "/home/x/.local/share/applications:/usr/local/share/applications:/usr/share/applications")

    def test_an_app_from_a_box_keeps_only_its_own_links(self):
        with tempfile.TemporaryDirectory() as temp:
            place = Path(temp, "applications")
            place.mkdir()
            for name, types_ in (("chatgpt-chatgpt", "text/csv;x-scheme-handler/chatgpt;application/pdf;"), ("other-app", "text/csv;"), ("chatgpt-two", "text/csv;")):
                (place / f"{name}.desktop").write_text(f"[Desktop Entry]\nName=A\nMimeType={types_}\nExec=a\n")
            subprocess.run([str(SYS / "usr/libexec/switchkit/only-when-asked"), "chatgpt"], check=True, env={**os.environ, "XDG_DATA_HOME": temp})
            left = {one.stem: re.search(r"^MimeType=(.*)$", one.read_text(), re.M)[1] for one in place.glob("*.desktop")}
        self.assertEqual(left, {"chatgpt-chatgpt": "x-scheme-handler/chatgpt;", "other-app": "text/csv;", "chatgpt-two": ""})


class WelcomeWindow(unittest.TestCase):
    @staticmethod
    def fake():
        fake = types.ModuleType("gi")
        fake.require_version = lambda *_: None
        fake.repository = types.SimpleNamespace(Adw=types.SimpleNamespace(Application=object), Gdk=None, Gio=None, GLib=None, GObject=None, Graphene=None,
                                                Gtk=types.SimpleNamespace(Grid=object))
        return fake

    def test_the_security_page_has_everything(self):
        fake = self.fake()
        with unittest.mock.patch.dict(sys.modules, {"gi": fake, "gi.repository": fake.repository}):
            window = load("window", SYS / "usr/bin/switchkit-welcome")
        window.SHARE = SYS / "usr/share/switchkit"
        pages = {page["name"]: page for page in window.pages()}
        parts = {group["title"]: group for group in pages["Security"]["groups"]}
        self.assertEqual(list(parts), ["Firewall", "Antivirus", "VPN", "Privacy", "Passwords", "Security lab"])
        for group in parts.values():   # each has a button at the top, with a picture, and something to jump to
            self.assertTrue(group["cards"])
            self.assertTrue((SYS / f"usr/share/switchkit/welcome/icons/{group['icon']}-on.svg").exists())
        shared = next(group for group in pages["Apps"]["groups"] if group["title"] == "Passwords")
        self.assertEqual(parts["Passwords"]["cards"], shared["cards"])
        # OpenRGB is a normal app now. Whoever still has it as one file gets Open, not Install.
        lights = next(c for group in pages["Games"]["groups"] for c in group["cards"] if c["title"] == "RGB lights")
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            self.assertEqual((lights["install"], window.already_there(lights, home)), ("openrgb", lights))
            (home / "Applications").mkdir()
            for name in ("OpenRGB_1.0rc2_x86_64_0fca93e.AppImage", "openrgb.appimage"):
                (home / "Applications" / name).touch()
                there = window.already_there(lights, home)
                self.assertEqual((there["button"], there["run"]), ("Open", f"{tmp}/Applications/{name}"))
                (home / "Applications" / name).unlink()
        # The button of the part you're looking at is marked.
        tops = {"Firewall": 100, "VPN": 500, "Passwords": 900, "Security lab": 1200}
        for value, part in ((0, None), (92, "Firewall"), (300, "Firewall"), (492, "VPN"), (1000, "Security lab")):
            self.assertEqual(window.part_at(tops, value, 1000), part)
        self.assertEqual(window.part_at(tops, 0, 0), None)   # everything fits, nothing to scroll
        # A name that a page had before still opens it.
        for old_name, name in window.RENAMED.items():
            self.assertNotIn(old_name, pages)
            self.assertIn(name, pages)

    def test_cards_move_under_each_other(self):
        fake = self.fake()
        with unittest.mock.patch.dict(sys.modules, {"gi": fake, "gi.repository": fake.repository}):
            fit = load("window4", SYS / "usr/bin/switchkit-welcome").fitting
        self.assertEqual(fit([272, 260, 250], 3, 14, 850, True), 3)
        self.assertEqual(fit([272, 260, 250], 3, 14, 602, True), 2)
        self.assertEqual(fit([272, 260, 250], 3, 14, 400, True), 1)
        self.assertEqual(fit([200, 200, 130, 150], 4, 12, 760, False), 4)
        self.assertEqual(fit([], 3, 14, 600, True), 3)

    def test_tools_show_under_our_name(self):
        fake = self.fake()
        with unittest.mock.patch.dict(sys.modules, {"gi": fake, "gi.repository": fake.repository}):
            window = load("window", SYS / "usr/bin/switchkit-welcome")
        found = window.tool_pages("Testo", """
screens:
  - title: "Switching to Testo"
    actions: []
  - title: "Manage Testo"
    actions:
      - title: "Update Bazzite"
        script: 'do-it; status=$?; echo; echo "Press Enter to close..."; read -r _; exit $status'
      - title: "SSH"
        options: [{label: "Enable", script: "ssh on"}]
""")
        self.assertEqual([p["title"] for p in found], ["Manage Testo"])
        self.assertEqual(found[0]["cards"][0]["title"], "Update Testo")
        self.assertTrue(found[0]["cards"][0]["tool"].endswith("to stop. ' _; do-it"))
        self.assertEqual(found[0]["cards"][1]["options"][0]["tool"], "ssh on")
        self.assertEqual(window.tool_pages("Testo", "nonsense"), [])
        # How far an install is, from what Flatpak prints. The package table above
        # the bar has numbers that look like steps, and must not count.
        table = " 2. [-] org.kde.Platform  x86_64/5.15-25.08  18.7 kB / 401.7 MB\r\n"
        self.assertIsNone(window.progress(table))
        self.assertAlmostEqual(window.progress(table + "\x1b[2K\rInstalling 2/5\u2026 \u2588\u2588 50%  1.2 MB/s"), 0.3)
        self.assertAlmostEqual(window.progress("Installing\u2026 \u2588 40%"), 0.4)
        self.assertEqual(window.readable("\x1b[1merror:\x1b[0m No network\r\nInstalling 1/2\u2026 5%\r\n"), "error: No network")
        # The picture that Epic's launcher gives Fortnite, as it is on Sam's desktop.
        with tempfile.TemporaryDirectory() as temp, unittest.mock.patch.dict(os.environ, {"XDG_DATA_HOME": temp}), \
                unittest.mock.patch.object(window, "GLib", unittest.mock.Mock(get_user_special_dir=lambda _which: temp)):
            self.assertIsNone(window.brought({"shortcut": "Fortnite"}))
            shortcut, picture = Path(temp, "Fortnite.desktop"), Path(temp, "0d5d.png")
            shortcut.write_text(f"[Desktop Entry]\nName=Fortnite\nIcon={picture}\n")
            self.assertIsNone(window.brought({"shortcut": "Fortnite"}))   # the picture is gone
            picture.touch()
            self.assertEqual(window.brought({"shortcut": "Fortnite"}), picture)
            self.assertEqual(window.brought({"brings": "0d5d.png"}), picture)
        # A download by curl, for what Flathub doesn't have.
        curl = "Getting it. It's about 170 MB.\r\n\r##                    3.1%\r\n\r" + "#" * 60 + "       80.2%"
        self.assertAlmostEqual(window.progress(curl), 0.8)
        self.assertAlmostEqual(window.progress("\r" + "#" * 72 + " 100.0%"), 1)
        self.assertIsNone(window.progress("It's 12.5% bigger"))
        self.assertEqual(window.readable(curl + "\r\nThe download didn't work."), "Getting it. It's about 170 MB.\nThe download didn't work.")
        # Icons that came with an update are added once, and not again after someone deletes one.
        with tempfile.TemporaryDirectory() as temp:
            ours, desk, window.CONFIG = Path(temp, "skel"), Path(temp, "desk"), Path(temp, "config")
            ours.mkdir()
            desk.mkdir()
            (ours / "Welcome.desktop").write_text("ours")
            (ours / "Apps.desktop").write_text("ours")
            (desk / "Apps").mkdir()
            window.desktop_icons(ours, desk)
            self.assertEqual(sorted(p.name for p in desk.iterdir()), ["Apps", "Welcome.desktop"])
            self.assertTrue(os.access(desk / "Welcome.desktop", os.X_OK))
            (desk / "Welcome.desktop").unlink()
            window.desktop_icons(ours, desk)
            self.assertFalse((desk / "Welcome.desktop").exists())
            # A new account: every icon is there already, and the dates put them in Sam's order.
            fresh = Path(temp, "fresh")
            fresh.mkdir()
            window.CONFIG = Path(temp, "config2")
            for name in window.ICON_ORDER:
                (ours / f"{name}.desktop").write_text("ours")
                (fresh / f"{name}.desktop").write_text("ours")
            window.desktop_icons(ours, fresh)
            (fresh / "Mine.txt").write_text("new files come last")
            self.assertEqual([p.stem for p in sorted(fresh.iterdir(), key=lambda p: p.stat().st_mtime) if p.stem != "Apps"], [*window.ICON_ORDER, "Mine"])
        for name in window.ICON_ORDER:
            self.assertTrue((SYS / f"etc/skel/Desktop/{name}.desktop").exists() or f"/etc/skel/Desktop/{name}.desktop" in (ROOT / "build_files/build.sh").read_text(), name)
        # Bazzite's own updater opens with a tip about an app we don't have.
        found = window.tool_pages("Testo", """
screens:
  - title: "Manage Bazzite"
    actions:
      - {id: "update-bazzite", title: "Update your system", script: "bazzite-updater"}
      - {id: "check-anticheat", title: "Check Anti-Cheat", script: "ujust check-anticheat"}
""")
        self.assertEqual([c["title"] for c in found[0]["cards"]], ["Check this PC for Fortnite"])

    def test_icons_open_pages_that_exist(self):
        pages = {p["name"] for p in json.loads((SYS / "usr/share/switchkit/welcome/pages.json").read_text())["pages"]}
        for file, page in (("usr/share/applications/switchkit-apps.desktop", "Apps"),
                           ("usr/share/applications/switchkit-help.desktop", "Help"),
                           ("usr/share/switchkit/portal/switching.yml", "Apps"),
                           ("usr/libexec/switchkit/tray-icon", "Security")):
            text = (SYS / file).read_text()
            self.assertTrue(f"--page {page}" in text or f'"--page", "{page}"' in text, file)
            self.assertIn(page, pages)

    def test_protection_check_speaks_the_windows_language(self):
        out = subprocess.run(["bash", str(SYS / "usr/libexec/switchkit/privacy-check"), "--lines"], capture_output=True, text=True).stdout
        for line in out.splitlines():
            kind, answer, _advice = line.split("\t")
            self.assertIn(kind, ("good", "look", "info"))
            self.assertTrue(answer)

    def test_only_our_own_apps_can_be_uninstalled_from_a_card(self):
        script = SYS / "usr/libexec/switchkit/install-flatpaks"
        self.assertEqual(subprocess.run(["bash", str(script), "--remove", "org.kde.Platform"], capture_output=True).returncode, 2)

    def test_every_button_does_something_real(self):
        share = SYS / "usr/share/switchkit/welcome"
        sets = (SYS / "usr/libexec/switchkit/install-flatpaks").read_text()
        recipes = (SYS / "usr/share/ublue-os/just/70-switchkit.just").read_text() + "\ncheck-anticheat"
        everything = json.loads((share / "pages.json").read_text())
        for page in everything["pages"] + [{"cards": c} for c in everything["extra"].values()]:
            tiles = [t for s in page.get("sections", []) for t in s["tiles"]]
            for item in tiles:
                self.assertTrue((share / item["image"]).exists(), item["image"])
                self.assertIn(item["run"].split()[2], switchkit.USES + switchkit.DESKTOPS + tuple(switchkit.BUTTONS))
            for item in tiles + cards(page):
                if "icon" in item:
                    self.assertTrue((share / f"icons/{item['icon']}.svg").exists(), item["icon"])
                if "gate" in item:
                    self.assertTrue(os.access(SYS / item["gate"].split()[0].lstrip("/"), os.X_OK))
                    for way in ("on", "off"):
                        unit = item["turn"].format(way).split()[-1]
                        if unit == way:   # a program of ours that takes on and off
                            self.assertTrue(os.access(SYS / item["turn"].split()[0].lstrip("/"), os.X_OK))
                            continue
                        self.assertTrue((SYS / "usr/lib/systemd/system" / unit).exists(), unit)
                elif "toggle" in item:
                    self.assertTrue((SYS / item["toggle"].split()[0].lstrip("/")).exists() or
                                    f"{item['toggle']} on|off" in switchkit.__doc__, item["toggle"])
                elif "own" in item:   # an app that Flathub doesn't have
                    script = SYS / item["own"].lstrip("/")
                    self.assertTrue(os.access(script, os.X_OK), item["own"])
                    for word in ("--install", "--remove", item["file"].split("/")[-1]):
                        self.assertIn(word, script.read_text())
                elif "install" in item:
                    self.assertIn(f'"${{1:-}}" == {item["install"]} ]]' if item["install"] == "--update"
                                  else f"[{item['install']}]=", sets)
                elif "options" in item:
                    for option in item["options"]:
                        self.assertRegex(recipes, rf"(?m)^{option['tool'].split()[1]}\b")
                elif "buttons" in item:
                    for one in item["buttons"]:
                        self.assertTrue((SYS / one["run"].split()[0].lstrip("/")).exists(), one["run"])
                elif "choices" in item:
                    for command in [item["status"], *(one["run"] for one in item["choices"])]:
                        where = command.split()[0].lstrip("/")
                        self.assertTrue((SYS / where).exists() or (SYS / "usr/bin" / where).exists(), command)
                    if "switch" in item:
                        for command in [item["switch"]["on"], *(one["run"] for one in item["switch"]["answers"])]:
                            self.assertIn(command.split()[1], ("on", "off", "off-stay"))
                elif "states" in item:
                    self.assertTrue((SYS / item["status"].split()[0].lstrip("/")).exists(), item["status"])
                    script = SYS / item["run"].split()[0].lstrip("/")
                    self.assertTrue(os.access(script, os.X_OK), item["run"])
                    for unit in re.findall(r"switchkit-[\w-]+\.service", script.read_text()):
                        self.assertTrue((SYS / "usr/lib/systemd/system" / unit).exists(), unit)
                elif "check" in item:
                    where = "usr/libexec/switchkit/fortnite" if item["check"] == "fortnite" else item["check"].split()[0].lstrip("/")
                    self.assertTrue((SYS / where).exists(), item["check"])
                elif item.get("button") != "":
                    self.assertTrue(item["run"])
                for name in re.findall(r"ujust ([a-z-]+)", item.get("run", "")):
                    self.assertRegex(recipes, rf"(?m)^{name}\b")
                for path in re.findall(r"/usr/libexec/\S+", item.get("run", "")):
                    self.assertTrue((SYS / path.lstrip("/")).exists(), path)


class Debrand(unittest.TestCase):
    def run_in(self, root):
        return subprocess.run(["bash", str(ROOT / "build_files/debrand.sh")], capture_output=True, text=True,
                              env={**os.environ, "ROOT": str(root), "DISTRO_NAME": "Testo"})

    def test_replaces_login_picture_and_stops_steam_opening(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(SYS / "usr/share/switchkit/art", root / "usr/share/switchkit/art")
            self.assertNotEqual(self.run_in(root).returncode, 0)  # upstream moved it: stop the build
            splash = root / "usr/share/plasma/look-and-feel/x/contents/splash/images/bazzite_logo.svgz"
            steam = root / "etc/skel/.config/autostart/steam.desktop"
            for f in (splash, steam):
                f.parent.mkdir(parents=True)
                f.write_text("old")
            done = self.run_in(root)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertIn(b"Framewraith", gzip.decompress(splash.read_bytes()))
            self.assertFalse(steam.exists())


class Welcome(unittest.TestCase):
    def test_no_ai_and_no_upstream_support_links(self):
        upstream = (
            'title: Bazzite Portal\nscreens:\n  - title: "Welcome!"\n    description: "Get to know Bazzite"\n    actions:\n'
            '      - id: "bazzite-discord"\n        title: "Discord"\n'
            '      - id: "keep-me"\n        title: "Says explain and available"\n'
            '      - id: "new-thing"\n        title: "Helper"\n        description: "Your AI friend"\n'
            '  - title: "Next"\n    actions: []\n')
        data = yaml.safe_load(portal.patch(upstream, Portal.ours, "Testo"))
        self.assertEqual([a["id"] for a in data["screens"][2]["actions"]], ["keep-me"])
        self.assertEqual(data["screens"][3]["title"], "Next")
        self.assertIsNone(portal.AI_WORDS.search(Portal.ours))


class InfoPanel(unittest.TestCase):
    info = load("info", SYS / "usr/bin/switchkit-info")
    table = json.loads((SYS / "usr/share/switchkit/panel/cpus.json").read_text())

    def cpu(self, **fields):
        one = "\n".join(f"{k.replace('_', ' ') if k != 'vendor_id' else k}\t: {v}" for k, v in fields.items())
        return self.info.cpu("\n\n".join(f"processor\t: {n}\n{one}" for n in range(4)), self.table)

    def test_known_processor(self):
        lines = self.cpu(vendor_id="GenuineIntel", cpu_family=6, model=154, stepping=3,
                         model_name="12th Gen Intel(R) Core(TM) i5-12500H", physical_id=0, core_id=0)
        self.assertEqual(lines[:3], ["Intel Core i5-12500H", "Design   Alder Lake", "Made     2022, Intel 7"])

    def test_unknown_processor_gets_no_guess(self):
        lines = self.cpu(vendor_id="AuthenticAMD", cpu_family=99, model=1, stepping=0, model_name="AMD Ryzen 9 X 8-Core Processor")
        self.assertEqual(lines, ["AMD Ryzen 9 X", "Stepping 0", "Cores    4, threads 4"])


class Heat(unittest.TestCase):
    def heat(self, block="temp", sensors=(), flags="fpu", nvidia=None, mains=None):
        with tempfile.TemporaryDirectory() as root:
            root = Path(root)

            def put(path, text):
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                (root / path).write_text(text + "\n")
            for i, (name, value) in enumerate(sensors):
                put(f"hwmon/{i}/name", name)
                put(f"hwmon/{i}/temp1_input", value)
            put("cpuinfo", f"flags\t\t: {flags}")
            if nvidia:
                put("pci/a/vendor", "0x10de")
                put("pci/a/class", "0x030000")
                put("pci/a/power/runtime_status", nvidia)
            if mains:
                put("power/AC/type", "Mains")
                put("power/AC/online", mains)
            put("bin/nvidia-smi", "#!/bin/sh\necho 47")
            (root / "bin/nvidia-smi").chmod(0o755)
            env = {**os.environ, "PATH": f"{root}/bin:{os.environ['PATH']}", "SWITCHKIT_HWMON": f"{root}/hwmon",
                   "SWITCHKIT_CPUINFO": f"{root}/cpuinfo", "SWITCHKIT_PCI": f"{root}/pci", "SWITCHKIT_POWER": f"{root}/power"}
            return subprocess.run([sys.executable, str(SYS / "usr/bin/switchkit-info"), block], check=True, text=True,
                                  capture_output=True, env=env).stdout.strip().removeprefix("Heat     ")

    def test_processor_and_amd_card(self):
        sensors = [("nvme", "40000"), ("amdgpu", "48000"), ("k10temp", "55250")]
        self.assertEqual(self.heat(sensors=sensors), "55 C / 131 F")
        self.assertEqual(self.heat("gputemp", sensors), "48 C / 118 F")

    def test_nvidia_never_costs_battery(self):
        self.assertEqual(self.heat("gputemp", nvidia="active"), "47 C / 117 F")
        self.assertEqual(self.heat("gputemp", nvidia="active", mains="1"), "47 C / 117 F")
        self.assertEqual(self.heat("gputemp", nvidia="active", mains="0"), "not read on battery")
        self.assertEqual(self.heat("gputemp", nvidia="suspended", mains="1"), "card is asleep")

    def test_says_why_when_there_is_none(self):
        self.assertEqual(self.heat(flags="fpu hypervisor sse"), "hidden in a virtual machine")
        self.assertEqual(self.heat("gputemp", flags="fpu hypervisor"), "hidden in a virtual machine")
        self.assertEqual(self.heat(), "no sensor found")


class Uses(unittest.TestCase):
    """How will you use this PC?"""
    def pins(self, use, have):
        code = """var saved = %s; function panels() { return [{widgets: function () { return [{
            type: "org.kde.plasma.icontasks", readConfig: function () { return saved; },
            writeConfig: function (k, v) { saved = v; }}]; }}]; }
            %s; console.log(JSON.stringify(saved));""" % (json.dumps(have), switchkit.pins_script(use))
        return json.loads(subprocess.run(["node", "-e", code], check=True, capture_output=True, text=True).stdout)

    def test_every_choice_has_a_wallpaper(self):
        for name in (*switchkit.USES, "map", "plain", "arcade"):
            self.assertTrue((SYS / f"usr/share/switchkit/art/wallpaper-{name}.jpg").exists(), name)

    def test_wallpapers_people_already_use_never_go_away(self):
        # A PC keeps the path of its wallpaper. Taking the file out in an update leaves
        # it with a stranger's picture. Add new names here, never remove one.
        for name in ("night", "plain", "gaming", "light", "work", "map", "arcade", "login"):
            self.assertTrue((SYS / f"usr/share/switchkit/art/wallpaper-{name}.jpg").exists(), name)

    def test_work_takes_steam_off_the_taskbar_and_games_put_it_back(self):
        without = self.pins("work", switchkit.PINS)
        self.assertEqual(without, [p for p in switchkit.PINS if "steam" not in p])
        self.assertEqual(self.pins("gaming", without), switchkit.PINS)

    def test_leaves_someones_own_icons_alone(self):
        mine = [*switchkit.PINS, "applications:my-app.desktop"]
        self.assertEqual(self.pins("work", mine), mine)


class NoAi(unittest.TestCase):
    def test_welcome_window_never_offers_ai(self):
        text = (SYS / "usr/share/switchkit/welcome/pages.json").read_text()
        # One card has to say it: Microsoft's editor brings an assistant along (Sam, January 1, 2027).
        card = next(line for line in text.splitlines() if "Copilot" in line)
        self.assertIn("You can turn both off", card)
        self.assertNotRegex(text.replace(card, ""), r"(?i)claude|chatgpt|copilot|\bAI\b")

    def test_start_menu_never_mentions_ai(self):
        """The image build checks this too, but only after ten minutes."""
        for file in [*SYS.rglob("*.desktop"), *SYS.glob("etc/xdg/autostart/*")]:
            self.assertNotRegex(file.read_text(), r"(?i)claude|chatgpt|copilot|ollama|gemini", file.name)


class GuessZone(unittest.TestCase):
    """The live desktop's clock, from the PC's own clock."""
    zone = load("guess_zone", ROOT / "installer/live/libexec/guess-zone")
    DECEMBER, JULY = 1798124400, 1814371200

    def guess(self, hours, now=DECEMBER, wrong_by=0):
        clock = int(now - 180 + 2 + hours * 3600 + wrong_by)
        log = f"[    0.10] x\n[    2.000000] rtc_cmos 00:01: setting system clock to 2026-12-24T10:00:00 UTC ({clock})\n"
        seconds = self.zone.difference(log, 180, now)
        return None if seconds is None else self.zone.zone_for(seconds, now)

    def test_right_hour(self):
        for hours, now, zone in [(-5, self.DECEMBER, "America/New_York"), (-4, self.JULY, "America/New_York"),
                                 (-6, self.DECEMBER, "America/Chicago"), (3.5, self.DECEMBER, "Asia/Tehran"),
                                 (5.75, self.DECEMBER, "Asia/Kathmandu"), (0, self.DECEMBER, "UTC")]:
            self.assertEqual(self.guess(hours, now), zone)

    def test_a_slightly_wrong_clock_is_fine_but_a_broken_one_is_not(self):
        self.assertEqual(self.guess(-5, wrong_by=150), "America/New_York")
        self.assertIsNone(self.guess(-5, wrong_by=420))
        self.assertIsNone(self.guess(-24 * 400))
        self.assertIsNone(self.zone.difference("nothing here", 180, self.DECEMBER))


class About(unittest.TestCase):
    def setUp(self):
        self.about = load("about", SYS / "usr/libexec/switchkit/about")

    def test_processor_names_as_people_say_them(self):
        for long, short in (("12th Gen Intel(R) Core(TM) i5-12500H", "Intel Core i5-12500H"),
                            ("AMD Ryzen 9 3900X 12-Core Processor", "AMD Ryzen 9 3900X"),
                            ("Intel(R) Core(TM) i7-8700K CPU @ 3.70GHz", "Intel Core i7-8700K"),
                            ("AMD Ryzen 7 7840U w/ Radeon 780M Graphics", "AMD Ryzen 7 7840U"),
                            ("AMD Ryzen Threadripper PRO 7995WX 96-Cores", "AMD Ryzen Threadripper PRO 7995WX")):
            self.assertEqual(self.about.processor(f"processor : 0\nmodel name\t: {long}\n"), short)

    def test_processor_speed(self):
        def speed(text, **files):
            with tempfile.TemporaryDirectory() as root:
                for name, words in files.items():
                    place = Path(root) / "sys/devices/system/cpu/cpu0" / name.replace("__", "/")
                    place.parent.mkdir(parents=True, exist_ok=True)
                    place.write_text(words)
                with unittest.mock.patch.object(self.about, "ROOT", Path(root)):
                    return self.about.speed(text)
        self.assertEqual(speed("model name\t: Intel(R) Core(TM) i7-8700K CPU @ 3.70GHz\n", cpufreq__cpuinfo_max_freq="4700000"), (3.7, 4.7))
        self.assertEqual(speed("", cpufreq__base_frequency="2500000", cpufreq__cpuinfo_max_freq="4500000"), (2.5, 4.5))
        self.assertEqual(speed("", acpi_cppc__nominal_freq="3800", cpufreq__cpuinfo_max_freq="4672070"), (3.8, 4.67))
        self.assertEqual(speed("flags\t\t: fpu hypervisor\ncpu MHz\t\t: 3110.399\n"), (3.11, None))
        self.assertEqual(speed("flags\t\t: fpu\ncpu MHz\t\t: 800.1\n"), (None, None))

    def test_both_graphics_cards_and_the_real_one_first(self):
        text = ('00:02.0 "VGA compatible controller" "Intel Corporation" "Alder Lake-P GT2 [Iris Xe Graphics]" -r0c "ASUS" "Device"\n'
                '01:00.0 "3D controller" "NVIDIA Corporation" "GA107M [GeForce RTX 3050 Mobile]" -ra1 "ASUS" "Device"\n'
                '02:00.0 "Ethernet controller" "Realtek" "RTL8111" "" ""\n')
        self.assertEqual(self.about.graphics(text), ["NVIDIA GeForce RTX 3050", "Intel Iris Xe"])
        self.assertEqual(self.about.graphics(""), [])

    def test_memory_of_the_graphics_card(self):
        for size, said in ((8573157376, 8), (536870912, None), (None, None)):
            with tempfile.TemporaryDirectory() as root:
                if size:
                    place = Path(root, "sys/class/drm/card1/device/mem_info_vram_total")
                    place.parent.mkdir(parents=True)
                    place.write_text(f"{size}\n")
                with unittest.mock.patch.object(self.about, "ROOT", Path(root)):
                    self.assertEqual(self.about.graphics_memory(), said)

    def test_one_amd_number_for_many_cards(self):
        text = '0a:00.0 "VGA compatible controller" "Advanced Micro Devices, Inc. [AMD/ATI]" "Ellesmere [Radeon RX 470/480/570/570X/580/580X/590]" -re7 "ASUS" "Device"\n'
        with tempfile.TemporaryDirectory() as root:
            card, names = Path(root) / "sys/bus/pci/devices/0000:0a:00.0", Path(root) / "usr/share/libdrm"
            card.mkdir(parents=True)
            names.mkdir(parents=True)
            (card / "device").write_text("0x67df\n")
            (card / "revision").write_text("0xe7\n")
            with unittest.mock.patch.object(self.about, "ROOT", Path(root)):
                self.assertEqual(self.about.graphics(text), ["AMD Radeon RX 470/480/570/570X/580/580X/590"])
                (names / "amdgpu.ids").write_text("67DF,\tC7,\tAMD Radeon RX 480 Graphics\n67DF,\tE7,\tAMD Radeon RX 580 Series\n")
                self.assertEqual(self.about.graphics(text), ["AMD Radeon RX 580"])

    def test_memory_in_the_pc(self):
        def memory(usable, pieces, each):
            with tempfile.TemporaryDirectory() as root:
                place = Path(root) / "sys/devices/system/memory"
                (Path(root) / "proc").mkdir()
                (Path(root) / "proc/meminfo").write_text(f"MemTotal: {int(usable * 1024 ** 2)} kB\n")
                for number in range(pieces):
                    (place / f"memory{number}").mkdir(parents=True)
                    (place / f"memory{number}/online").write_text("1")
                (place / "block_size_bytes").write_text(f"{int(each * 1024 ** 3):x}")
                with unittest.mock.patch.object(self.about, "ROOT", Path(root)):
                    return self.about.installed_memory()[0]
        self.assertEqual(memory(62.7, 33, 2), 64)      # Sam's desktop said 66
        self.assertEqual(memory(15.3, 128, .125), 16)
        self.assertEqual(memory(11.7, 96, .125), 12)
        self.assertEqual(memory(5.7, 48, .125), 6)     # a virtual machine
        self.assertEqual(memory(27.3, 256, .125), 32)  # the graphics took some

    def test_makers(self):
        self.assertEqual(self.about.maker_of("ASUSTeK COMPUTER INC."), ("ASUS", "https://www.asus.com"))
        self.assertEqual(self.about.maker_of("Micro-Star International Co., Ltd.")[0], "MSI")
        self.assertEqual(self.about.maker_of("Someone Small"), ("Someone Small", None))

    def test_nothing_private_is_on_the_page(self):
        text = (SYS / "usr/libexec/switchkit/about").read_text()
        for word in ("product_serial", "board_serial", "product_uuid", "machine-id", "/address"):
            self.assertNotIn(word, text)


class UpdateOptions(unittest.TestCase):
    def setUp(self):
        self.updates = load("updates_options", SYS / "usr/libexec/switchkit/updates")
        self.place = Path(tempfile.mkdtemp())
        self.updates.KEPT, self.updates.HISTORY, self.updates.PAUSED = self.place, self.place / "h.json", self.place / "p"

    def test_a_pause_ends_by_itself(self):
        self.assertEqual(self.updates.paused_until(), 0)
        self.updates.choose("pause")
        now = time.time()
        self.assertTrue(self.updates.paused_until(now))
        self.assertEqual(self.updates.paused_until(now + 8 * 24 * 3600), 0)
        self.updates.choose("resume")
        self.assertEqual(self.updates.paused_until(now), 0)

    def test_a_broken_or_endless_pause_counts_for_nothing(self):
        for strange in ("", "forever", str(time.time() + 9e8)):
            self.updates.PAUSED.write_text(strange)
            self.assertEqual(self.updates.paused_until(), 0)

    def test_the_page_says_who_updated(self):
        """Sam's PC was on for a while, and nothing told him if it had updated by itself."""
        waiting = {"staged": True, "checksum": "new", "booted": False}
        place = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, place)
        with unittest.mock.patch.multiple(self.updates, WHO=place / "who.json", answer=lambda *_a, **_k: {"deployments": [waiting]}):
            self.assertEqual(self.updates.who_got("new"), {})
            self.updates.main("noticed")
            self.assertEqual(self.updates.who_got("new")["by"], "auto")
            self.assertEqual(self.updates.who_got("other"), {})
            self.updates.noticed("you")   # the first one counts
            self.assertEqual(self.updates.who_got("new")["by"], "auto")
            waiting["staged"] = False
            waiting["checksum"] = "newer"
            self.updates.main("noticed")   # nothing waits, so nothing is written
            self.assertEqual(self.updates.who_got("newer"), {})
        self.assertIn("updates noticed", (SYS / "usr/lib/systemd/system/uupd.service.d/20-switchkit-who.conf").read_text())
        fake = WelcomeWindow.fake()
        with unittest.mock.patch.dict(sys.modules, {"gi": fake, "gi.repository": fake.repository}):
            window = load("window_who", SYS / "usr/bin/switchkit-welcome")
        ready = {"state": "ready", "new": {"version": "0.9.6"}, "got": time.time()}
        self.assertIn("Your PC got this update by itself", window.update_words({**ready, "by": "auto"}, {}, "X")[2])
        self.assertNotIn("itself", window.update_words({**ready, "by": "you"}, {}, "X")[2])
        self.assertIn("already updating by itself", window.update_words({}, {}, "X", busy=True)[1])
        self.assertIn("Looking", window.update_words({}, {}, "X")[1])
        none = {"state": "none", "version": "0.9.6", "checked": time.time()}
        past = [{"version": "0.9.7", "state": "failed", "when": 9}, {"version": "0.9.6", "state": "installed", "by": "auto", "when": time.time()}]
        self.assertIn("Installed automatically today", window.update_words(none, {}, "X", past=past)[2])
        past[1].pop("by")   # from before this was kept
        self.assertIn("Installed today", window.update_words(none, {}, "X", past=past)[2])
        self.assertNotIn("Installed", window.update_words({**none, "version": "0.9.5"}, {}, "X", past=past)[2])

    def test_history_knows_new_back_and_failed(self):
        here = {"booted": True, "checksum": "a", "timestamp": 10}
        self.updates.answer = lambda *_a, **_k: {"deployments": [here]}
        self.updates.version_of = lambda one: ({"a": "1", "b": "2"}[one["checksum"]], "12272026")
        self.updates.booted()
        self.updates.booted()   # the same version again: no second line
        self.updates.add("2", "12282026", "failed")
        here.update(checksum="b", timestamp=20)
        self.updates.booted()
        here.update(checksum="a", timestamp=10)
        self.updates.booted()
        self.assertEqual([(one["version"], one["state"]) for one in self.updates.history()],
                         [("1", "back"), ("2", "installed"), ("2", "failed"), ("1", "installed")])

    def test_only_these_four_can_be_started_without_a_password(self):
        rule = (SYS / "usr/share/polkit-1/rules.d/60-switchkit-update.rules").read_text()
        self.assertIn('["on", "off", "pause", "resume"]', rule)
        self.assertEqual(self.updates.choose("anything"), 2)


@unittest.skipUnless(shutil.which("node"), "needs node")
class PropertiesOfThisPC(unittest.TestCase):
    def test_only_the_window_about_the_icon_is_swapped(self):
        script = (SYS / "usr/share/kwin/scripts/switchkit-properties/contents/code/main.js").read_text()
        play = """
        let come; const calls = [], closed = [];
        const workspace = {windowAdded: {connect: f => come = f}, activeWindow: null};
        const callDBus = (...words) => calls.push(words);
        SCRIPT
        const open = (caption, resourceClass) => { const w = {caption, resourceClass, opacity: 1, closeWindow() { closed.push(caption); }}; come(w); return w; };
        open("Properties for Text File.txt", "org.kde.plasmashell");
        open("This PC.desktop \u2014 Kate", "org.kde.kate");
        const early = open("This PC (Framewraith) Properties", "io.github.switchkit.PC");
        const first = workspace.activeWindow;
        open("Properties for This PC.desktop \u2014 Plasma", "org.kde.plasmashell");
        const ours = open("This PC (Framewraith) Properties", "io.github.switchkit.PC");
        console.log(JSON.stringify({closed, calls, first, front: workspace.activeWindow === ours}));
        """.replace("SCRIPT", script)
        said = json.loads(subprocess.run(["node", "-e", play], capture_output=True, text=True, check=True).stdout)
        self.assertEqual(said["closed"], ["Properties for This PC.desktop \u2014 Plasma"])
        self.assertEqual(said["calls"][0][3:], ["StartUnit", "switchkit-properties.service", "replace"])
        self.assertEqual(len(said["calls"]), 1)
        self.assertIsNone(said["first"])
        self.assertTrue(said["front"])


if __name__ == "__main__":
    unittest.main()


class MacIcons(unittest.TestCase):
    def test_every_icon_of_ours_has_a_rounded_one(self):
        ours = {one.name for one in (SYS / "usr/share/switchkit/art/icons").glob("*.svg")}
        rounded = {one.name for one in (SYS / "usr/share/icons/switchkit-mac").glob("*/*.svg")}
        self.assertEqual(ours, rounded)

    def test_they_come_and_go_with_the_layout(self):
        with tempfile.TemporaryDirectory() as temp:
            theme, changed = ["breeze-dark"], []

            def run(command, **_more):
                if command[0] == "kreadconfig6":
                    return subprocess.CompletedProcess(command, 0, theme[0] + "\n", "")
                theme[0] = command[1]
                changed.append(command[1])
                return subprocess.CompletedProcess(command, 0)
            with unittest.mock.patch.object(switchkit.subprocess, "run", run), unittest.mock.patch.object(switchkit, "STATE", Path(temp)):
                for layout in ("windows", "mac", "mac", "classic"):
                    switchkit.set_icons(layout)
                self.assertEqual(changed, ["switchkit-mac", "breeze-dark"])
                theme[0] = "Papirus"      # picked by the person
                switchkit.set_icons("mac")
                switchkit.set_icons("windows")
                self.assertEqual(len(changed), 2)


class SidePanel(unittest.TestCase):
    """Conky 1.24 reads the old setting too late, and then the panel hides the wallpaper."""
    def test_see_through_is_part_of_the_color(self):
        conf = (SYS / "usr/share/switchkit/panel/panel.conf").read_text()
        self.assertNotIn("own_window_argb", conf)
        solid = int(re.search(r"own_window_colour = '#([0-9a-f]{2})[0-9a-f]{6}'", conf)[1], 16)
        self.assertLess(solid, 0xff)

    def test_logo_and_power_line(self):
        panel = SYS / "usr/share/switchkit/panel"
        self.assertIn("/logo.png", (panel / "panel.conf").read_text())
        self.assertTrue((panel / "logo.png").read_bytes().startswith(b"\x89PNG"))
        self.assertIn("${lua power}", (panel / "panel.conf").read_text())
        self.assertIn("function conky_power()", (panel / "net.lua").read_text())


class Desk(unittest.TestCase):
    """Full speed while a game runs, and nothing that gets stuck."""
    desk = load("desk", SYS / "usr/libexec/switchkit/desk")

    def test_knows_a_game_by_how_it_was_started(self):
        def game(line):
            return self.desk.is_game(line.encode().split(b" "))
        self.assertTrue(game("/home/sam/.local/share/Steam/ubuntu12_32/reaper SteamLaunch AppId=750920 -- /x/proton waitforexitandrun game.exe"))
        self.assertTrue(game("python3 /usr/bin/umu-run game.exe"))
        self.assertTrue(game("lutris-wrapper: Quake"))
        self.assertTrue(game("/app/bin/legendary launch Fortnite"))
        for line in ("steam -silent", "/usr/bin/steam -srt-logger-opened", "steamwebhelper --type=renderer", "/app/bin/legendary list",
                     "python3 heroic", "wineserver", "lutris", "bash", ""):
            self.assertFalse(game(line), line)

    def machine(self, temp, battery=False):
        """A made-up PC: its programs, its clock, and a log of what was asked for."""
        log, clock = [], [0.0]
        proc = Path(temp, "proc")
        proc.mkdir()
        self.desk.PROC, self.desk.MODE = proc, Path(temp, "power")
        desk = self.desk.Desk(lambda what: log.append(what) or len(log), lambda cookie: log.append(f"let go {cookie}"),
                              lambda: battery, lambda: clock[0])
        desk.quiet = lambda: True

        def start(pid="42", line="reaper SteamLaunch AppId=1"):
            (proc / pid).mkdir()
            (proc / pid / "cmdline").write_bytes(line.replace(" ", "\0").encode())

        def stop(pid="42"):
            shutil.rmtree(proc / pid)
        return desk, log, clock, start, stop

    def test_a_game_starts_and_ends(self):
        with tempfile.TemporaryDirectory() as temp:
            desk, log, _clock, start, stop = self.machine(temp)
            desk.look()
            self.assertEqual(log, [])
            start()
            desk.look()
            desk.look()
            self.assertEqual(log, ["performance"])
            stop()
            desk.look()
            self.assertEqual(log, ["performance", "let go 1"])

    def test_someones_own_choice_wins_until_the_next_game(self):
        with tempfile.TemporaryDirectory() as temp:
            desk, log, _clock, start, stop = self.machine(temp)
            start()
            desk.look()
            desk.released(1)
            desk.look()
            self.assertEqual(log, ["performance"])
            stop()
            desk.look()
            start()
            desk.look()
            self.assertEqual(log, ["performance", "performance"])
            (Path(temp) / "power").write_text("balanced\n")
            desk.look()
            self.assertEqual(log[-1], "let go 2")

    def test_not_on_battery(self):
        with tempfile.TemporaryDirectory() as temp:
            desk, log, _clock, start, _stop = self.machine(temp, battery=True)
            start()
            desk.look()
            self.assertEqual(log, [])

    def test_low_power_after_four_hours_and_back(self):
        with tempfile.TemporaryDirectory() as temp:
            desk, log, clock, start, _stop = self.machine(temp)
            desk.locked(True)
            clock[0] = 4 * 3600 - 1
            desk.look()
            self.assertEqual(log, [])
            clock[0] += 61
            desk.look()
            self.assertEqual(log, ["power-saver"])
            desk.quiet = lambda: False   # a download started
            clock[0] += 61
            desk.look()
            self.assertEqual(log[-1], "let go 1")
            desk.quiet = lambda: True
            clock[0] += 61
            desk.look()
            start()                      # a game wins over nobody being here
            desk.look()
            self.assertEqual(log[-1], "performance")
            desk.locked(False)


class Terminal(unittest.TestCase):
    LINE = SYS / "etc/profile.d/zz-switchkit-terminal.sh"

    def line(self, folder, failed=0, **more):
        env = {"HOME": "/tmp", "PATH": os.environ["PATH"], "LANG": "C.UTF-8", "LC_ALL": "C.UTF-8", "TERM": "xterm-256color", **more}
        done = subprocess.run(["bash", "--norc", "-ic", f'source "$1"; cd "$2"; __switchkit_line {failed}', "_", self.LINE, folder],
                              capture_output=True, text=True, env=env, check=True)
        return re.sub(r"\x01.*?\x02", "", done.stdout)

    def test_the_line_has_the_folder_and_no_names(self):
        said = self.line("/usr/share")
        self.assertRegex(said, r"^(root )?share \u279c $")   # these tests can run as root
        self.assertRegex(self.line("/tmp"), r"^(root )?Home \u279c $")
        self.assertRegex(self.line("/"), r"^(root )?/ \u279c $")
        self.assertIn(">", self.line("/usr", TERM="linux"))

    def test_from_another_pc_it_says_which_one_this_is(self):
        self.assertTrue(self.line("/usr", SSH_CONNECTION="1 2 3 4").startswith(os.uname().nodename.split(".")[0] + " "))

    def test_nothing_changes_for_scripts(self):
        done = subprocess.run(["bash", "-c", f'PS1=mine; source "{self.LINE}"; echo "$PS1"; type command_not_found_handle'], capture_output=True, text=True)
        self.assertEqual(done.stdout.strip(), "mine")

    def test_a_mistyped_word(self):
        tool = load("not_found", SYS / "usr/libexec/switchkit/not-found")
        sheet = json.loads((SYS / "usr/share/switchkit/cheatsheet.json").read_text())
        for word, wanted in (("spcae", "space"), ("memroy", "memory"), ("IPCONFIG", "network"), ("ipconfig.exe", "network"), ("gti", "git")):
            self.assertEqual(tool.tip(word, sheet, {"git", "gzip"})[0], wanted, word)
        self.assertIsNone(tool.tip("xqzvvq", sheet, {"git"}))
        self.assertIsNone(tool.tip("x", sheet, {"git"}))
        self.assertEqual((tool.far("spcae", "space"), tool.far("dir", "dir"), tool.far("", "abc")), (1, 0, 3))

    def test_words_from_windows_that_only_show_something_just_work(self):
        tool = load("not_found2", SYS / "usr/libexec/switchkit/not-found")
        for words, ran in ((["ipconfig"], ["network"]), (["IPCONFIG.EXE", "/all"], ["network", "all"]), (["cls"], ["clear"]),
                           (["ipconfig", "/flushdns"], None), (["del"], None), (["shutdown"], None), (["taskkill"], None), (["spcae"], None)):
            with unittest.mock.patch.object(tool.subprocess, "run", return_value=subprocess.CompletedProcess([], 0)) as run, \
                    unittest.mock.patch.object(tool, "SHARE", SYS / "usr/share/switchkit"), unittest.mock.patch.object(tool.sys, "stderr", io.StringIO()):
                self.assertEqual(tool.main(words), 0 if ran else 127, words)
            self.assertEqual(run.call_args and run.call_args[0][0], ran, words)

    def test_every_color_can_be_read(self):
        text = (SYS / "usr/share/konsole/switchkit.colorscheme").read_text()
        colors = {name: [int(one) for one in value.split(",")] for name, value in re.findall(r"\[(\w+)\]\nColor=([\d,]+)", text)}

        def light(color):
            parts = [one / 255 / 12.92 if one / 255 <= 0.03928 else ((one / 255 + 0.055) / 1.055) ** 2.4 for one in color]
            return 0.2126 * parts[0] + 0.7152 * parts[1] + 0.0722 * parts[2]
        behind = light(colors["Background"])
        for name, color in colors.items():
            if not name.startswith(("Background", "Color0")) or name == "Color0Intense":
                self.assertGreater((light(color) + 0.05) / (behind + 0.05), 7, name)


class SidePanel(unittest.TestCase):
    PANEL = SYS / "usr/share/switchkit/panel"

    def test_the_drawing_is_valid(self):
        for name in ("draw", "net"):
            if shutil.which("luac"):
                subprocess.run(["luac", "-p", self.PANEL / f"{name}.lua"], check=True)
        self.assertIn("own_window_colour = '#00000000'", (self.PANEL / "drawn.conf").read_text())

    @unittest.skipUnless(shutil.which("lua5.4"), "needs lua5.4")
    def test_heat_with_a_fraction_and_a_broken_card(self):
        """Sam's processor says 51.875. The panel stopped there and flickered (December 30)."""
        for use in ("gaming", "light", "work"):
            for heat, broken in ((51875, ""), (31000, ""), (51875, "yes")):
                with tempfile.TemporaryDirectory() as temp:
                    Path(temp, "cpu").write_text(f"{heat}\n")
                    Path(temp, "gpu").write_text("55000\n")
                    Path(temp, "load").write_text("3\n")
                    info = Path(temp, "info")
                    info.write_text(f"""#!/bin/sh
case "$1" in places) echo "cpuheat {temp}/cpu"; echo "gpuheat {temp}/gpu"; echo "gpu {temp}/load";; title) echo Testo;; version) echo 0.9;; esac
""")
                    info.chmod(0o755)
                    done = subprocess.run(["lua5.4", Path(__file__).parent / "panel.lua", self.PANEL, broken], check=True, capture_output=True, text=True,
                                          env={**os.environ, "SWITCHKIT_USE": use, "SWITCHKIT_INFO": str(info), "SWITCHKIT_PANEL": str(self.PANEL)})
                    said = done.stdout.split("\n")
                    self.assertIn("made 3 gone 3", said, done.stderr)
                    self.assertIn("Using the most" if use != "light" else "Firewall", said, done.stderr)
                    if broken:
                        self.assertEqual(done.stderr.count("side panel, card 1"), 1)   # said once, not every 2 seconds
                    else:
                        self.assertEqual(done.stderr, "")
                        if use == "gaming":   # processor first, the gauge and the numbers
                            self.assertLess(said.index("Processor"), said.index("Graphics"))
                            self.assertIn("50.0", said)   # MB/s read, without counting a partition or memory
                            self.assertIn("512", said)    # KB/s written
                        if use != "work":
                            self.assertIn("52 \u00b0C / 126 \u00b0F" if heat == 51875 else "31 \u00b0C / 88 \u00b0F", said)

    def test_the_plain_one_is_there_when_conky_cannot_draw(self):
        for said, wanted in (("Lua bindings:\n  * Cairo\n", "drawn.conf"), ("Lua bindings:\n", "panel.conf")):
            with unittest.mock.patch.object(switchkit.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, said, "")), \
                    unittest.mock.patch.object(switchkit, "STATE", Path("/nowhere")):
                self.assertTrue(switchkit.panel_file().endswith(wanted), said)

    def test_it_fits_the_lowest_monitor(self):
        with tempfile.TemporaryDirectory() as temp:
            for name, status, modes in (("card1-DP-1", "connected", "2560x1080\n1920x1080\n"), ("card1-DP-2", "connected", "1366x768\n"), ("card1-HDMI-A-1", "disconnected", "")):
                (Path(temp) / name).mkdir()
                (Path(temp) / name / "status").write_text(status + "\n")
                (Path(temp) / name / "modes").write_text(modes)
            self.assertEqual(switchkit.room_for_panel(Path(temp)), 658)
            self.assertEqual(switchkit.room_for_panel(Path(temp, "none")), 970)
        with tempfile.TemporaryDirectory() as temp, unittest.mock.patch.object(switchkit, "STATE", Path(temp)):
            for found, place in (([(0, 0, 3440, 1440)], (0, 1330)), ([(0, 0, 3440, 1440), (3440, 0, 1080, 1920)], (0, 1330)),
                                 ([(0, 0, 1920, 1080), (0, 0, 1920, 1080)], (0, 970))):
                with unittest.mock.patch.object(switchkit, "x_monitors", lambda found=found: found):
                    self.assertEqual(switchkit.panel_place(), place)
            with unittest.mock.patch.object(switchkit, "panel_follows"):
                switchkit.main(["panel-second", "on"])
            with unittest.mock.patch.object(switchkit, "x_monitors", lambda: [(0, 0, 3440, 1440), (3440, 0, 1080, 1920)]):
                self.assertEqual(switchkit.panel_place(), (1, 1810))

    def test_sensors_are_found_once(self):
        info = load("info3", SYS / "usr/bin/switchkit-info")
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for place, words in (("hwmon/hwmon1/name", "k10temp"), ("hwmon/hwmon1/temp1_input", "48000"), ("hwmon/hwmon2/name", "amdgpu"), ("hwmon/hwmon2/temp1_input", "67000"),
                                 ("pci/0/vendor", "0x1002"), ("pci/0/class", "0x030000"), ("pci/0/gpu_busy_percent", "78"), ("pci/0/mem_info_vram_total", "8589934592"), ("pci/0/mem_info_vram_used", "5")):
                (root / place).parent.mkdir(parents=True, exist_ok=True)
                (root / place).write_text(words + "\n")
            with unittest.mock.patch.multiple(info, HWMON=root / "hwmon", PCI=root / "pci"):
                said = dict(line.split(" ", 1) for line in info.places())
                self.assertEqual(set(said), {"cpuheat", "gpuheat", "gpu", "vram_used", "vram_total"})
                self.assertIn("vram_total 8.0", info.numbers())
                (root / "pci/0/vendor").write_text("0x10de")
                self.assertEqual(info.places(), ["ask numbers"])


class EveryMonitor(unittest.TestCase):
    def test_each_monitor_gets_a_taskbar_once(self):
        with tempfile.TemporaryDirectory() as temp:
            state, asked = Path(temp, "switchkit"), []

            def plasma(script):
                asked.append(json.loads(re.search(r"SCREENS = (\[.*?\])", script)[1]))
                return "".join(f"has {name} new\n" for name in asked[-1] if name != "HDMI-A-1")
            with unittest.mock.patch.multiple(switchkit, STATE=state, LAYOUT_DIR=SYS / "usr/share/switchkit/layouts", ask_plasma=plasma), \
                    unittest.mock.patch.dict(os.environ, SWITCHKIT_SCREENS="DP-1,DP-2,HDMI-A-1"):
                switchkit.taskbars()
                switchkit.taskbars()     # only the one that wasn't ready
                switchkit.taskbars(again=True)
            self.assertEqual(asked, [["DP-1", "DP-2", "HDMI-A-1"], ["HDMI-A-1"], ["DP-1", "DP-2", "HDMI-A-1"]])

    def test_the_scripts_are_valid(self):
        for name in ("second", "settle", "clocks", "wallpaper", "windows", "classic", "mac"):
            subprocess.run(["node", "--check", SYS / f"usr/share/switchkit/layouts/{name}.js"], check=True)

    def test_one_entry_for_each_box(self):
        with tempfile.TemporaryDirectory() as temp:
            apps = Path(temp)
            (apps / "claude.desktop").write_text("[Desktop Entry]\nName=Claude\nExec=distrobox enter claude\n")
            (apps / "claude-claude-desktop.desktop").write_text("[Desktop Entry]\nName=Claude (on claude)\nGenericName=AI Assistant (on claude)\nExec=x\n")
            (apps / "chatgpt.desktop").write_text("[Desktop Entry]\nName=My own website app\nExec=firefox\n")
            switchkit.one_entry_each(apps)
            self.assertFalse((apps / "claude.desktop").exists())
            self.assertIn("Name=Claude\nGenericName=AI Assistant\n", (apps / "claude-claude-desktop.desktop").read_text())
            self.assertTrue((apps / "chatgpt.desktop").exists())

    def in_plasma(self, name, before, first=""):
        """Runs one of the scripts with a made-up desktop, and gives back its settings."""
        script = (SYS / f"usr/share/switchkit/layouts/{name}.js").read_text()
        done = subprocess.run(["node", "-e", before + """
            function thing(o) { o.readConfig = (k, d) => k in o.set ? o.set[k] : d
                o.writeConfig = (k, v) => { o.set[k] = v; o.wrote = (o.wrote || 0) + 1 }; return o }
            var print = () => {}
            """ + first + script + "\nconsole.log(JSON.stringify(result()))"], check=True, capture_output=True, text=True)
        return json.loads(done.stdout)

    def test_each_monitor_gets_the_wallpaper_that_fits(self):
        art, package = "file:///usr/share/switchkit/art/wallpaper-", "file:///usr/share/wallpapers/switchkit-"
        cases = [([2560, 1080], package + "gaming", art + "gaming-wide.jpg"),
                 ([1080, 1920], package + "gaming", art + "gaming-tall.jpg"),
                 ([1080, 1920], art + "gaming-wide.jpg", art + "gaming-tall.jpg"),
                 ([1920, 1080], "/usr/share/switchkit/art/wallpaper-work.jpg", art + "work.jpg"),
                 ([1080, 1920], art + "light.jpg", art + "light.jpg"),
                 ([1080, 1920], "file:///home/me/car.jpg", "file:///home/me/car.jpg")]
        after = self.in_plasma("wallpaper", f"""
            var cases = {json.dumps(cases)}
            var all = cases.map((c, i) => thing({{screen: i, set: {{Image: c[1]}}}}))
            var desktops = () => all, screenGeometry = i => ({{width: cases[i][0][0], height: cases[i][0][1]}})
            var result = () => all.map(d => d.set.Image)
            """)
        self.assertEqual(after, [c[2] for c in cases])

    def test_the_clock_has_am_and_pm_in_the_us_only(self):
        fake = """
            var locale = LOCALE, gridUnit = 18, before = OLD, made = []
            function widget(type) { return thing({type: type, set: {}}) }
            function Panel() { this.addWidget = t => { var w = widget(t); made.push(w); return w } }
            var old = {type: "org.kde.plasma.digitalclock", set: {use24hFormat: before}}
            var panels = () => before === null ? [] : [{widgets: () => [thing(old), {type: "org.kde.plasma.systemtray"}], remove: () => {}}]
            var result = () => made.filter(w => w.type == "org.kde.plasma.digitalclock").map(w => w.set.use24hFormat)
            """
        for name in ("windows", "classic", "mac"):
            for place, had, hours in (("en_US", None, 0), ("C", None, 0), ("en_GB", None, 1), ("de_DE", None, 1),
                                      ("en_US", 2, 2), ("en_US", 0, 0), ("de_DE", 2, 2)):
                start = fake.replace("LOCALE", json.dumps(place)).replace("OLD", json.dumps(had))
                self.assertEqual(self.in_plasma(name, start, switchkit.REMOVE_PANELS), [hours], (name, place, had))
                if had is None:   # a new account, without anything in front of the script
                    self.assertEqual(self.in_plasma(name, start), [hours], (name, place))

    def test_only_the_main_clock_keeps_its_seconds(self):
        after = self.in_plasma("clocks", """
            var clock = n => thing({type: "org.kde.plasma.digitalclock", set: {showSeconds: n}})
            var one = clock(2), two = clock(2), three = clock(1)
            var panels = () => [[one, {type: "org.kde.plasma.systemtray"}], [two], [three]].map(w => ({widgets: () => w}))
            var result = () => [one, two, three].map(c => c.set.showSeconds)
            """)
        self.assertEqual(after, [2, 0, 1])
        self.assertIn('writeConfig("showSeconds", 0)', (SYS / "usr/share/switchkit/layouts/second.js").read_text())

    def test_wallpapers_for_every_shape(self):
        for name in ("gaming", "work"):
            for shape in ("wide", "tall"):
                self.assertTrue((SYS / f"usr/share/switchkit/art/wallpaper-{name}-{shape}.jpg").exists())


class TitleBars(unittest.TestCase):
    def test_the_names_can_be_read_by_gettext(self):
        import gettext
        names = load("names", ROOT / "build_files/names.py")
        with tempfile.TemporaryDirectory() as temp:
            for name, words in names.NAMES.items():
                Path(temp, name).write_bytes(names.catalog(words))
            with open(Path(temp, "dolphin"), "rb") as file:
                self.assertEqual(gettext.GNUTranslations(file).gettext("Dolphin"), "Files")
            with open(Path(temp, "konsole"), "rb") as file:
                self.assertEqual(gettext.GNUTranslations(file).pgettext("@title", "Konsole"), "Terminal")


class InstallerClock(unittest.TestCase):
    """The installer must not replace the exact time with the PC's own clock."""
    installer = load("patch_anaconda", ROOT / "installer/live/patch-anaconda.py")

    def test_keeps_the_exact_time(self):
        before = "def time_initialize(proxy):\n" + self.installer.CLOCK + "    execWithRedirect(cmd, args)\n"
        after = self.installer.patch_clock(before)
        compile(after, "timezone.py", "exec")
        self.assertLess(after.index("waitsync"), after.index("hctosys"))

    def test_steps_aside_for_fedoras_fix_and_stops_on_surprises(self):
        fixed = "def is_system_clock_synchronized(): pass\n"
        self.assertEqual(self.installer.patch_clock(fixed), fixed)
        with self.assertRaises(ValueError):
            self.installer.patch_clock("something else")
