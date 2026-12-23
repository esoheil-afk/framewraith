#!/usr/bin/env bash
# Fast checks that need no image build.
set -euo pipefail
cd "$(dirname "$0")/.."
shellcheck build_files/*.sh installer/*.sh tests/run.sh system_files/usr/libexec/switchkit/* \
    installer/live/*.sh installer/live/libexec/{copy-apps,deploy,phase} tests/vm/*.sh
python3 -m py_compile tests/vm/try.py installer/live/patch-anaconda.py installer/live/libexec/welcome
python3 -m unittest discover -s tests -v
gcc -O2 -Wall -Wextra -Werror -pthread installer/live/fastcopy.c -o "${TMPDIR:-/tmp}/fastcopy-test"
