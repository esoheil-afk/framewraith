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
# The Updates window's own icon. The app itself is credited on its About page.
swap "$ART/logo-f.svg" "$icons"/scalable/apps/io.github.rfrench3.bazzite-updater.svg
swap "$BRAND/icon-256.png" "$ROOT"/usr/share/pixmaps/{system-logo-white,fedora-logo-sprite}.png
swap "$BRAND/wide.png" "$ROOT"/usr/share/pixmaps/{fedora-gdm-logo,fedora-logo-small,fedora-logo,fedora_logo_med,fedora_whitelogo_med}.png
swap "$BRAND/logo.txt" "$ROOT/usr/share/ublue-os/bazzite/logo.txt"
echo "Replaced $replaced pictures"

# The "About this system" page in KDE's own Info Center (More details on About this PC).
# Our logo, our version in place of Fedora's, and no "NVIDIA Edition": every PC gets the same one.
about="$ROOT/etc/xdg/kcm-about-distrorc"
if [[ -f "$about" ]]; then
    sed -i -e '/^LogoPath=/d' -e '/^Variant=/d' -e '/^UseOSReleaseVersion=/d' \
        -e 's|^Name=.*|&\nLogoPath=/usr/share/switchkit/art/logo-mark.svg\nUseOSReleaseVersion=true|' "$about"
fi
# Bazzite's portal isn't in our menu anymore, but "ujust" can still open it. Nothing depends on this, so a change upstream doesn't stop the build.
if [[ -z "$ROOT" ]]; then
    { grep -rlZ --include='*.yml' --include='*.py' --include='*.xml' "Bazzite Portal" \
        /usr/bin /usr/share/yafti /usr/share/metainfo /usr/lib/python3*/site-packages 2> /dev/null || true; } |
        xargs -0r sed -i "s/Bazzite Portal/All $DISTRO_NAME Tools/g"
    while IFS= read -r -d '' old; do
        case "$old" in
            *.svg) swap "$ART/logo-f.svg" "$old" ;;
            *.png) swap "$BRAND/icon-256.png" "$old" ;;
        esac
    done < <(find /usr/share/icons /usr/share/pixmaps -name 'io.github.ublue_os.yafti_gtk*' -print0)
fi

# What a new terminal says: two lines of ours, see libexec/switchkit/greeting. Upstream's
# program is asked by every kind of terminal, so ours takes its place.
if [[ -f "$ROOT/usr/libexec/ublue-motd" ]]; then
    ln -sf switchkit/greeting "$ROOT/usr/libexec/ublue-motd"
fi
# Upstream looks at every new terminal if its own image is a signed one. Ours isn't theirs,
# and asking takes a moment each time.
rm -f "$ROOT/etc/profile.d/verify_motd.sh"

# Steam opened by itself at the first login, before people had seen anything.
rm -f "$ROOT/etc/skel/.config/autostart/steam.desktop"
