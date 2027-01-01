#!/usr/bin/env python3
"""Starts a system image in a virtual machine and signs in, before PCs get it.

  try-system.py DISK_FILE RESULTS_DIR

The disk comes from "bootc install to-disk". See .github/workflows/build.yml.
Uses the same virtual machine as the test of the ISO, in tests/vm/try.py.
"""
import importlib.util
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("vm", HERE.parent / "vm/try.py")
vm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vm)


def screenshot(machine):
    """Print Screen, then a box with the mouse, like a person does it."""
    def move(across, down):
        machine.command("input-send-event", events=[{"type": "abs", "data": {"axis": "x", "value": across}},
                                                    {"type": "abs", "data": {"axis": "y", "value": down}}])
        time.sleep(0.1)

    def button(down):
        machine.command("input-send-event", events=[{"type": "btn", "data": {"button": "left", "down": down}}])
        time.sleep(0.2)
    machine.press("print")
    time.sleep(4)
    machine.picture("screenshot-box")
    move(8000, 8000)
    button(True)
    for at in range(9000, 20000, 1000):
        move(at, at)
    button(False)
    time.sleep(2)
    machine.picture("screenshot-after")


def main(disk, results):
    results = Path(results)
    results.mkdir(parents=True, exist_ok=True)
    tools = Path(tempfile.mkdtemp())
    shutil.copy("/usr/share/OVMF/OVMF_CODE_4M.fd", tools / "code.fd")
    shutil.copy("/usr/share/OVMF/OVMF_VARS_4M.fd", tools / "vars.fd")
    subprocess.run(["genisoimage", "-quiet", "-V", "SKTEST", "-R", "-J", "-o", tools / "system.iso", HERE / "guest-system.sh"], check=True)
    # A second drive inside the PC, still empty. The script puts files on it, in Windows' format.
    second = tools / "second.img"
    with open(second, "wb") as file:
        file.truncate(4 * 1024 ** 3)
    machine = vm.Machine("system", "guest-system.sh", None, disk, results, tools, second)
    machine.watch(29 * 60, on={"TEST login": lambda: machine.type("tester1\n"),
                              "TEST show-this-pc": lambda: machine.picture("this-pc"),
                              "TEST show-properties": lambda: machine.picture("properties"),
                              "TEST show-swapped": lambda: machine.picture("swapped"),
                              "TEST show-versions": lambda: machine.picture("versions"),
                              "TEST show-undo": lambda: machine.picture("undo"),
                              "TEST show-games": lambda: machine.picture("games"),
                              "TEST press-print": lambda: screenshot(machine),
                              "TEST press-print-again": lambda: screenshot(machine)})
    vm.show_pictures(results, "system")
    for name in ("this-pc", "properties", "versions", "undo", "games", "swapped", "screenshot"):
        vm.show_pictures(results, name)
    log = machine.log()
    print(log[-30000:])
    if "TEST system-up" not in log:
        sys.exit("This system doesn't start. PCs keep the one they have.")
    if "TEST system-good" not in log:
        sys.exit("This system starts, but something important doesn't work. PCs keep the one they have.")
    print("It starts, signs in and works. PCs can have it.")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
