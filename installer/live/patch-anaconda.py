#!/usr/bin/env python3
"""Points the installer's "deploy" step at our fast copy, and keeps it from
setting the clock wrong.

Only changes the installer on the live ISO. The idea of preparing the system
while the ISO is built comes from Jiajun Leng's Bazzite prototype:
https://github.com/ublue-os/bazzite/issues/6460

Stops the build if the installer changed shape, instead of shipping an ISO that
fails halfway through an install.
"""
import sys
from pathlib import Path

START = '''\
        if self._data.is_container():
            log.info("ostree image deploy starting")
'''
END = '''\
        else:
            log.info("ostree admin deploy starting")
'''
OURS = '''\
            safe_exec_program(
                "/usr/libexec/switchkit-live/deploy",
                [self._physroot, stateroot]
            )
'''
CLOCK = '''\
    cmd = "hwclock"
    args = ["--hctosys"]
'''
# Fedora's fix from anaconda's main branch, not in a release yet. Without it, the
# installer replaces the exact time with the PC's own clock, which Windows and
# VMware keep in local time. In New York that puts it 5 hours back.
KEEP_CLOCK = '''\
    from subprocess import run
    if run(["chronyc", "-n", "waitsync", "1"], check=False).returncode == 0:
        log.debug("The clock already has the exact time.")
        return

'''


def patch(source: str) -> str:
    if source.count(START) != 1 or source.count(END) != 1:
        raise ValueError("The installer's deploy step looks different. Upstream changed.")
    start, end = source.index(START), source.index(END)
    if start > end:
        raise ValueError("The installer's deploy step is in an unexpected order.")
    return source[:start] + START + OURS + source[end:]


def patch_clock(source: str) -> str:
    if "is_system_clock_synchronized" in source:
        return source   # Fedora's own fix has arrived
    if source.count(CLOCK) != 1:
        raise ValueError("The installer sets the clock differently now. Upstream changed.")
    return source.replace(CLOCK, KEEP_CLOCK + CLOCK)


if __name__ == "__main__":
    for file, change in zip(sys.argv[1:3], (patch, patch_clock), strict=True):
        path = Path(file)
        text = change(path.read_text(encoding="utf-8"))
        compile(text, str(path), "exec")
        path.write_text(text, encoding="utf-8")
