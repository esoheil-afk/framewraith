#!/usr/bin/env bash
# Fast checks that need no image build.
set -euo pipefail
cd "$(dirname "$0")/.."
mapfile -t ours < <(grep -l '^#!/usr/bin/env bash' system_files/usr/libexec/switchkit/*)
shellcheck build_files/*.sh tools/*.sh installer/*.sh tests/run.sh "${ours[@]}" \
    installer/live/*.sh installer/live/libexec/{boot-message,copy-apps,deploy,phase,set-zone} tests/vm/*.sh tests/weekly/*.sh
python3 -m py_compile system_files/usr/libexec/switchkit/{about,ask-window,cleanup,desk,drives,fortnite,not-found,open-lights,points,settings,tray-icon,update-wanted,updates,windows} system_files/usr/bin/{space,switchkit-pc,switchkit-welcome} tests/vm/try.py tests/weekly/try-system.py installer/live/patch-anaconda.py installer/live/libexec/{guess-zone,restarting,watch-installer,welcome}
node --check installer/live/webui/switchkit.js
node --check site/search.js
python3 -m py_compile build_files/names.py tests/weekly/try-system.py
python3 tools/site-search.py --check
python3 -m unittest discover -s tests -v
gcc -O2 -Wall -Wextra -Werror -pthread installer/live/fastcopy.c -o "${TMPDIR:-/tmp}/fastcopy-test"
