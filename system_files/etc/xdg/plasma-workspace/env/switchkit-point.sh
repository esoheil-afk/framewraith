#!/bin/sh
# Going back to a restore point: the desktop's settings are put in place before it starts.
if [ -e "${XDG_DATA_HOME:-$HOME/.local/share}/switchkit-points/next" ]; then
    /usr/libexec/switchkit/points apply || true
fi
