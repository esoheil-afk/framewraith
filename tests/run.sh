#!/usr/bin/env bash
# Fast checks that need no image build.
set -euo pipefail
cd "$(dirname "$0")/.."
shellcheck build_files/*.sh tools/*.sh installer/*.sh tests/run.sh system_files/usr/libexec/switchkit/* \
    installer/live/*.sh installer/live/libexec/{boot-message,copy-apps,deploy,phase,set-zone} tests/vm/*.sh
python3 -m py_compile tests/vm/try.py installer/live/patch-anaconda.py installer/live/libexec/{guess-zone,watch-installer,welcome}
node --check installer/live/webui/switchkit.js
python3 -m unittest discover -s tests -v
gcc -O2 -Wall -Wextra -Werror -pthread installer/live/fastcopy.c -o "${TMPDIR:-/tmp}/fastcopy-test"
