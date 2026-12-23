#!/usr/bin/env python3
"""Points the installer's "deploy" step at our fast copy.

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


def patch(source: str) -> str:
    if source.count(START) != 1 or source.count(END) != 1:
        raise ValueError("The installer's deploy step looks different. Upstream changed.")
    start, end = source.index(START), source.index(END)
    if start > end:
        raise ValueError("The installer's deploy step is in an unexpected order.")
    return source[:start] + START + OURS + source[end:]


if __name__ == "__main__":
    path = Path(sys.argv[1])
    text = patch(path.read_text(encoding="utf-8"))
    compile(text, str(path), "exec")
    path.write_text(text, encoding="utf-8")
