#!/usr/bin/env bash
# The loading screen after the black "Booting" one: our green progress bar and a
# line of text. The bar fills by how long the last start took on this PC.
# It can't start earlier. The startup menu's own loading meter (GRUB's "progress"
# module) isn't in Fedora's signed file, and Secure Boot refuses anything added.
set -euo pipefail
# shellcheck source=/dev/null
source "${ENV_FILE:-/ctx/distro.env}"
themes="${ROOT:-}/usr/share/plymouth/themes"
for name in spinner bgrt; do
    theme="$themes/$name/$name.plymouth"
    for part in '^\[boot-up\]$' '^\[two-step\]$'; do
        [[ "$(grep -c "$part" "$theme")" == 1 ]] || { echo "$theme looks different. Upstream changed." >&2; exit 1; }
    done
    sed -i -e '/^ProgressBar\(Background\|Foreground\)Color=/d' -e '/^TitleVerticalAlignment=/d' -e '/^VerticalAlignment=/d' \
        -e '/^\[two-step\]$/a ProgressBarBackgroundColor=0x1c262c\nProgressBarForegroundColor=0x2fe39b\nProgressBarHorizontalAlignment=.5\nProgressBarVerticalAlignment=.75\nProgressBarHeight=6\nTitleVerticalAlignment=.6\nVerticalAlignment=.68' \
        -e "/^\[boot-up\]\$/a UseProgressBar=true\nUseAnimation=true\nSubTitle=Starting $DISTRO_NAME" "$theme"
done
