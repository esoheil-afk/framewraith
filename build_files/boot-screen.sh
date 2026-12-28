#!/usr/bin/env bash
# The loading screen after the black one: our logo, pulsing, with a line of text
# and a green bar under it. The bar fills by how long the last start took on this PC.
# It can't start earlier. The startup menu (GRUB) can't draw anything that moves,
# and Secure Boot refuses anything added to it.
# The PC maker's own picture is off, so there is only one logo on the screen.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
# shellcheck source=/dev/null
source "${ENV_FILE:-/ctx/distro.env}"
themes="${ROOT:-}/usr/share/plymouth/themes"
for name in spinner bgrt; do
    theme="$themes/$name/$name.plymouth"
    for part in '^\[boot-up\]$' '^\[two-step\]$'; do
        [[ "$(grep -c "$part" "$theme")" == 1 ]] || { echo "$theme looks different. Upstream changed." >&2; exit 1; }
    done
    sed -i -e '/^ProgressBar\(Background\|Foreground\)Color=/d' -e '/^TitleVerticalAlignment=/d' -e '/^VerticalAlignment=/d' \
        -e 's/^UseFirmwareBackground=.*/UseFirmwareBackground=false/' \
        -e '/^\[two-step\]$/a ProgressBarBackgroundColor=0x1c262c\nProgressBarForegroundColor=0x2fe39b\nProgressBarHorizontalAlignment=.5\nProgressBarVerticalAlignment=.68\nProgressBarHeight=6\nTitleVerticalAlignment=.6\nVerticalAlignment=.4' \
        -e "/^\[boot-up\]\$/a UseProgressBar=true\nUseAnimation=true\nSubTitle=Starting $DISTRO_NAME" "$theme"
    # On the way down there was only the logo, so nobody could tell what it was doing.
    for part in "reboot Restarting" "shutdown Shutting down"; do
        grep -q "^\[${part%% *}\]\$" "$theme" || printf '\n[%s]\nUseAnimation=true\n' "${part%% *}" >> "$theme"
        sed -i "/^\[${part%% *}\]\$/a SubTitle=${part#* }" "$theme"
    done
done
# The turning circle is a row of pictures. Ours take their place, so nothing in
# the program itself changes. Both looks read them from the first one's folder.
grep -q '^ImageDir=.*/spinner$' "$themes/bgrt/bgrt.plymouth" || { echo "The pictures are somewhere else. Upstream changed." >&2; exit 1; }
ls "$themes/spinner"/throbber-*.png > /dev/null || { echo "The circle's pictures moved. Upstream changed." >&2; exit 1; }
rm -f "$themes/spinner"/throbber-*.png "$themes/spinner/watermark.png"
install -m 0644 "$here"/brand/pulse/throbber-*.png "$themes/spinner/"
