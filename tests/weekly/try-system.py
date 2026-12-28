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
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("vm", HERE.parent / "vm/try.py")
vm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vm)


def main(disk, results):
    results = Path(results)
    results.mkdir(parents=True, exist_ok=True)
    tools = Path(tempfile.mkdtemp())
    shutil.copy("/usr/share/OVMF/OVMF_CODE_4M.fd", tools / "code.fd")
    shutil.copy("/usr/share/OVMF/OVMF_VARS_4M.fd", tools / "vars.fd")
    subprocess.run(["genisoimage", "-quiet", "-V", "SKTEST", "-R", "-J", "-o", tools / "system.iso", HERE / "guest-system.sh"], check=True)
    machine = vm.Machine("system", "guest-system.sh", None, disk, results, tools, None)
    machine.watch(20 * 60, on={"TEST login": lambda: machine.type("tester1\n")})
    vm.show_pictures(results, "system")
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
