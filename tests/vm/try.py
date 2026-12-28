#!/usr/bin/env python3
"""Installs an ISO in a virtual machine and starts the result, with nobody there.

  try.py ISO DISK_FILE RESULTS_DIR

There is a second drive with a pretend Windows. The install must leave it exactly as
it was, and afterwards it has to start from the startup menu and from our button. Then
the drive comes out, and its line in the menu has to go.

The ISO isn't changed. The test script gets in through a small extra disc and
systemd's credentials, which the virtual machine passes along like a BIOS would.
"""
import base64
import hashlib
import json
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
UNIT = """[Unit]
Description=Automatic test
[Service]
Type=exec
ExecStartPre=/usr/bin/mkdir -p /run/sktest
ExecStartPre=/usr/bin/mount -o ro /dev/disk/by-label/SKTEST /run/sktest
ExecStart=/usr/bin/bash /run/sktest/%s
"""


def credential(name, text):
    data = base64.b64encode(text.encode()).decode()
    return ["-smbios", f"type=11,value=io.systemd.credential.binary:{name}={data}"]


STARTED = "TEST pretend-windows-started"


class Machine:
    def __init__(self, label, script, iso, disk, results, tools, windows):
        self.label, self.results, self.start = label, results, time.time()
        self.serial = results / f"{label}.log"
        self.sock = tools / f"{label}.sock"
        args = ["qemu-system-x86_64", "-machine", "q35,accel=kvm", "-cpu", "host", "-smp", "4", "-m", "10G",
                "-drive", f"if=pflash,format=raw,readonly=on,file={tools}/code.fd",
                "-drive", f"if=pflash,format=raw,file={tools}/vars.fd",
                "-drive", f"file={disk},if=none,id=d0,cache=unsafe,discard=unmap",
                "-device", "nvme,drive=d0,serial=test,bootindex=2",
                "-device", "virtio-vga,xres=1600,yres=900", "-display", "none",
                "-device", "virtio-tablet-pci", "-nic", "user,model=virtio-net-pci",
                # Every Windows 11 PC has a TPM, and it changes how the startup menu loads files.
                "-chardev", f"socket,id=tpm,path={tools}/tpm.sock", "-tpmdev", "emulator,id=tpm0,chardev=tpm",
                "-device", "tpm-crb,tpmdev=tpm0",
                "-serial", f"file:{self.serial}", "-qmp", f"unix:{self.sock},server,nowait"]
        if windows:
            args += ["-drive", f"file={windows},if=none,id=w0,format=raw",
                     "-device", "ide-hd,drive=w0,bus=ide.5,serial=windows"]
        if iso:
            args += ["-drive", f"file={iso},if=none,id=cd0,media=cdrom,readonly=on",
                     "-device", "ide-cd,drive=cd0,bus=ide.0,bootindex=1",
                     # Windows PCs keep local time in the PC's clock. This is New York in winter.
                     "-rtc", "base=" + time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(time.time() - 5 * 3600))]
        if script:
            args += ["-drive", f"file={tools}/{label}.iso,if=none,id=cd1,media=cdrom,readonly=on",
                     "-device", "ide-cd,drive=cd1,bus=ide.1"]
            args += credential("systemd.extra-unit.sktest.service", UNIT % script)
            args += credential("systemd.unit-dropin.multi-user.target", "[Unit]\nWants=sktest.service\n")
        (tools / "tpm").mkdir(exist_ok=True)
        # It stops by itself together with the virtual machine, and keeps its state for the next one.
        self.tpm = subprocess.Popen(["swtpm", "socket", "--tpm2", "--terminate", "--tpmstate", f"dir={tools}/tpm",
                                     "--ctrl", f"type=unixio,path={tools}/tpm.sock"])
        time.sleep(1)
        self.process = subprocess.Popen(args)
        time.sleep(3)
        if self.process.poll() is not None:
            sys.exit("The virtual machine itself didn't start. The message above says why. This says nothing about the ISO.")
        self.qmp = socket.socket(socket.AF_UNIX)
        self.qmp.connect(str(self.sock))
        self.reader = self.qmp.makefile()
        self.reader.readline()
        self.command("qmp_capabilities")

    def command(self, name, **arguments):
        self.qmp.sendall(json.dumps({"execute": name, "arguments": arguments}).encode() + b"\n")
        while True:
            line = self.reader.readline()
            if not line:
                return None
            answer = json.loads(line)
            if "return" in answer or "error" in answer:
                return answer

    def picture(self, label=None):
        name = self.results / f"{label or self.label}-{int(time.time() - self.start):04d}.png"
        self.command("screendump", filename=str(name.resolve()), format="png")

    def type(self, text):
        for key in text:
            code = "ret" if key == "\n" else key
            self.command("send-key", keys=[{"type": "qcode", "data": code}])
            time.sleep(0.15)

    def press(self, *keys):
        """A shortcut: all keys at once."""
        self.command("send-key", keys=[{"type": "qcode", "data": key} for key in keys])

    def log(self):
        return self.serial.read_text(errors="replace") if self.serial.exists() else ""

    def watch_start(self, seconds):
        """A picture every second, for screens that are gone in a moment."""
        for _ in range(seconds):
            self.picture("startup")
            time.sleep(1)

    def watch(self, limit, on=None):
        """Takes a picture every 15 seconds until the machine turns itself off."""
        seen = set()
        while self.process.poll() is None and time.time() - self.start < limit:
            try:
                self.picture()
                for marker, action in (on or {}).items():
                    if marker not in seen and marker in self.log():
                        seen.add(marker)
                        action()
            except (BrokenPipeError, ConnectionResetError):
                break
            time.sleep(15)
        off = self.process.poll() is not None or "TEST done" in self.log()
        self.process.kill()
        self.process.wait()
        return off


def fingerprint(file):
    sums = hashlib.sha256()
    with open(file, "rb") as data:
        while block := data.read(1 << 24):
            sums.update(block)
    return sums.hexdigest()


def start_from_menu(machine):
    """Picks the last line of the startup menu, which is Windows."""
    for second in range(40):
        machine.picture()
        # Any key stops the countdown. Before the menu is there, nothing happens.
        if second < 14:
            machine.press("end")
        elif second in (14, 17):
            machine.press("ret")
        if STARTED in machine.log() or machine.process.poll() is not None:
            break
        time.sleep(1)
    machine.process.kill()
    machine.process.wait()
    return STARTED in machine.log()


def show_pictures(results, label):
    """Prints a small overview in the log, where it can be read without a download."""
    pictures = sorted(results.glob(f"{label}-*.png"))
    if not pictures:
        return
    step = max(1, -(-len(pictures) // 12))
    chosen = pictures[::step]
    if pictures[-1] not in chosen:
        chosen.append(pictures[-1])
    sheet = results / f"overview-{label}.jpg"
    subprocess.run(["montage", "-label", "%t", *map(str, chosen), "-resize", "640x360", "-tile", "3x",
                    "-geometry", "+4+4", "-quality", "50", str(sheet)], check=False)
    if sheet.exists():
        print(f"PICTURES {label} BEGIN")
        print(base64.encodebytes(sheet.read_bytes()).decode())
        print(f"PICTURES {label} END", flush=True)


def main(iso, disk, results):
    results = Path(results)
    results.mkdir(parents=True, exist_ok=True)
    tools = Path(tempfile.mkdtemp())
    firmware = Path("/usr/share/OVMF")
    shutil.copy(firmware / "OVMF_CODE_4M.fd", tools / "code.fd")
    shutil.copy(firmware / "OVMF_VARS_4M.fd", tools / "vars.fd")
    for label, script in (("install", "guest-install.sh"), ("installed", "guest-check.sh"), ("gone", "guest-gone.sh")):
        subprocess.run(["genisoimage", "-quiet", "-V", "SKTEST", "-R", "-J", "-o", tools / f"{label}.iso",
                        HERE / script, HERE / "drivers.sh", HERE / "drivers.txt"], check=True)
    subprocess.run(["qemu-img", "create", "-q", "-f", "qcow2", disk, "80G"], check=True)

    windows = Path(disk).with_name("windows.raw")
    subprocess.run(["bash", HERE / "make-windows-drive.sh", windows], check=True)
    before = fingerprint(windows)

    machine = Machine("install", "guest-install.sh", iso, disk, results, tools, windows)
    machine.watch(45 * 60)
    show_pictures(results, "install")
    log = machine.log()
    print(log[-40000:])
    end = re.search(r"TEST install-end status=(\d+) seconds=(\d+)", log)
    if not end or end.group(1) != "0":
        sys.exit("The install did not finish.")
    print(f"\nInstalled in {int(end.group(2)) // 60} min {int(end.group(2)) % 60} s\n")

    if fingerprint(windows) != before:
        sys.exit("The install changed something on the Windows drive.")
    print("The Windows drive is exactly as it was after the install.")

    machine = Machine("installed", "guest-check.sh", None, disk, results, tools, windows)
    machine.watch_start(24)
    machine.watch(20 * 60, on={"TEST login": lambda: machine.type("tester1\n"),
                                "TEST press-lockdown": lambda: machine.press("ctrl", "shift", "f12")})
    show_pictures(results, "startup")
    show_pictures(results, "installed")
    log = machine.log()
    print(log[-60000:])
    if "TEST installed-system-up" not in log:
        sys.exit("The installed system did not start.")
    print("The installed system started.")
    slow = "TEST tpm-measured-startup-file" in log or "TEST tpm-measured-startup-file" in (results / "install.log").read_text(errors="replace")
    print(f"Startup file measured by the TPM: {'YES, so VMware is slow' if slow else 'no'}")
    button = STARTED in log

    machine = Machine("menu", None, None, disk, results, tools, windows)
    menu = start_from_menu(machine)
    show_pictures(results, "menu")
    same = fingerprint(windows) == before
    machine = Machine("gone", "guest-gone.sh", None, disk, results, tools, None)
    machine.watch(10 * 60)
    print(machine.log()[-6000:])
    gone = "TEST windows-line-gone" in machine.log()
    print(f"Windows' line without its drive: {'gone' if gone else 'STILL THERE'}")
    print(f"Windows from the startup menu: {'starts' if menu else 'FAILED'}")
    print(f"Windows from the button: {'starts' if button else 'FAILED'}")
    print(f"Windows drive: {'unchanged' if same else 'CHANGED'}")
    if not (menu and button and same and gone):
        sys.exit("Something about Windows next to it isn't right.")
    if slow:
        sys.exit("The TPM still measures the startup file. That's what kept the black screen up for minutes.")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
