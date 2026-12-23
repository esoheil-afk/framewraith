#!/usr/bin/env bash
# Puts our logo where Bazzite's shows on an installed system: the picture after
# logging in, system settings, menus and the terminal. Credits, licenses and
# links to Bazzite's documentation stay.
set -euo pipefail
: "${DISTRO_NAME:?}"
ROOT="${ROOT:-}"
BRAND="$(cd "$(dirname "$0")" && pwd)/brand"
ART="$ROOT/usr/share/switchkit/art"

replaced=0
swap() { # new picture, files...
    local new="$1" old; shift
    for old in "$@"; do
        [[ -e "$old" && ! -L "$old" ]] || continue
        cat "$new" > "$old"
        replaced=$((replaced + 1))
    done
}

# The picture between the login screen and the desktop.
splash="$(mktemp)"
gzip -nc "$ART/logo-f.svg" > "$splash"
swap "$splash" "$ROOT"/usr/share/plasma/look-and-feel/*/contents/splash/images/bazzite_logo.svgz
rm "$splash"
if (( replaced == 0 )); then
    echo "Bazzite's login picture wasn't found. Upstream changed." >&2
    exit 1
fi

icons="$ROOT/usr/share/icons/hicolor"
swap "$ART/logo-f.svg" "$icons"/scalable/places/{bazzite,distributor}-logo*.svg \
    "$ROOT/usr/share/ublue-os/bazzite/logo.svg" "$ROOT"/usr/share/pixmaps/fedora{-logo-sprite,_whitelogo}.svg
for size in 16 22 24 32 36 48 96 256; do
    swap "$BRAND/icon-$size.png" "$icons/${size}x${size}/bazzite-logo-icon.png" "$icons/${size}x${size}"/*/bazzite-logo*.png
done
swap "$BRAND/icon-256.png" "$ROOT"/usr/share/pixmaps/{system-logo-white,fedora-logo-sprite}.png
swap "$BRAND/wide.png" "$ROOT"/usr/share/pixmaps/{fedora-gdm-logo,fedora-logo-small,fedora-logo,fedora_logo_med,fedora_whitelogo_med}.png
swap "$BRAND/logo.txt" "$ROOT/usr/share/ublue-os/bazzite/logo.txt"
echo "Replaced $replaced pictures"

# The ghost is the signature: it signs the "About this system" page.
about="$ROOT/etc/xdg/kcm-about-distrorc"
if [[ -f "$about" ]]; then
    sed -i 's|^LogoPath=.*|LogoPath=/usr/share/switchkit/art/logo.svg|' "$about"
fi
find "$ROOT/usr/share/ublue-os/motd" -name '*.md' -exec sed -i \
    -e "s/Welcome to Bazzite/Welcome to $DISTRO_NAME/" \
    -e "s|https://issues.bazzite.gg/|${PROJECT_URL:-https://github.com/esoheil-afk/framewraith}/issues|" {} + 2> /dev/null || true

# Steam opened by itself at the first login, before people had seen anything.
rm -f "$ROOT/etc/skel/.config/autostart/steam.desktop"
