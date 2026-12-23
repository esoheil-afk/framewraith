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
# The welcome page's window title and icon are inside the program itself.
page="$(command -v yafti_gtk.py || true)"
if [[ -z "$ROOT" ]]; then
    grep -q "Bazzite Portal" "$page" || echo "The welcome page's title moved. Check it in the test pictures." >&2
    sed -i "s/Bazzite Portal/All $DISTRO_NAME Tools/g" "$page"
    find /usr/share/yafti /usr/share/metainfo /usr/lib/python3*/site-packages -type f \( -name '*.yml' -o -name '*.py' -o -name '*.xml' \) \
        -exec grep -lZ "Bazzite Portal" {} + 2> /dev/null | xargs -0r sed -i "s/Bazzite Portal/All $DISTRO_NAME Tools/g"
    while IFS= read -r -d '' old; do
        case "$old" in
            *.svg) swap "$ART/logo-f.svg" "$old" ;;
            *.png) swap "$BRAND/icon-256.png" "$old" ;;
        esac
    done < <(find /usr/share/icons /usr/share/pixmaps -name 'io.github.ublue_os.yafti_gtk*' -print0)
fi

# The message in a new terminal window: our commands and links.
url="${PROJECT_URL:-https://github.com/esoheil-afk/framewraith}"
motd="$ROOT/usr/share/ublue-os/motd"
if [[ -d "$motd" ]]; then
    sed -e "s/@DISTRO@/$DISTRO_NAME/g" -e "s|@URL@|$url|g" "$BRAND/motd.md" |
        tee "$motd/template.md" > "$motd/template.sv.md"
    # shellcheck disable=SC2016
    echo 'export MOTD_FORCE_THEME="${MOTD_FORCE_THEME:-green}"' >> "$motd/env.sh"
fi

# Steam opened by itself at the first login, before people had seen anything.
rm -f "$ROOT/etc/skel/.config/autostart/steam.desktop"
