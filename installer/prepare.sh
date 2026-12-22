#!/usr/bin/env bash
# Fetches Bazzite's live-ISO installer at a pinned commit and renames it for us.
# Usage: installer/prepare.sh OUTPUT_DIR
#
# We reuse theirs because it already handles Secure Boot keys, BitLocker
# warnings and wrong-graphics-card warnings. To update, change BAZZITE_COMMIT.
set -euo pipefail

BAZZITE_COMMIT=7f9bea07279444adb1d084a949a4a88a8711dbc2
OUT="${1:?Usage: prepare.sh OUTPUT_DIR}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
# shellcheck source=/dev/null
source "$ROOT/distro.env"
SUPPORT_URL="https://github.com/${GITHUB_REPOSITORY:-esoheil-afk/${DISTRO_SLUG}}/issues"

git init -q "$OUT/src"
git -C "$OUT/src" fetch -q --depth 1 https://github.com/ublue-os/bazzite.git "$BAZZITE_COMMIT"
git -C "$OUT/src" checkout -q FETCH_HEAD
IN="$OUT/src/installer"

# These find the image to install by name. Missing one would break the
# installer in a way that only shows up at install time.
lookups=(
    titanoboa_hook_preinitramfs.sh
    titanoboa_hook_postrootfs.sh
    system_files/shared/usr/bin/on_gui_login.sh
    system_files/shared/usr/share/conky/conky.conf
    system_files/overrides/usr/libexec/ublue-motd
)
for f in "${lookups[@]}"; do
    grep -q "'bazzite\*'" "$IN/$f" || { echo "No image lookup in $f. Upstream changed." >&2; exit 1; }
    sed -i -e "s/'bazzite\*'/'${DISTRO_SLUG}*'/g" -e "s/\"\*bazzite\*\"/\"*${DISTRO_SLUG}*\"/g" "$IN/$f"
done

# Our image carries every driver, but its name doesn't say "nvidia", which is
# how these scripts decide. Turn on their Nvidia handling for every ISO.
HOOK="$IN/titanoboa_hook_postrootfs.sh"
LOGIN="$IN/system_files/shared/usr/bin/on_gui_login.sh"
if ! grep -q 'imageref == \*-nvidia\*' "$HOOK" || ! grep -q '\*-nvidia-open\*' "$LOGIN"; then
    echo "Nvidia checks not found. Upstream changed." >&2
    exit 1
fi
# shellcheck disable=SC2016
sed -i 's/\[\[ $imageref == \*-nvidia\* \]\]/true/' "$HOOK"
sed -i -e "s/\*-nvidia-open\*/*${DISTRO_SLUG}*/" \
    -e "s/^\( *recommend_wrong_image\)=\"Pick .*/\1=\"GTX 10-series and older cards need an Nvidia driver that isn't included yet. Games won't run properly.\"/" "$LOGIN"

# The disc label can't have spaces. The kernel finds the live system by it.
sed -i "s/Bazzite-Live/${DISTRO_SLUG}-live/g" "$IN/iso.yaml"

# Names and support links people see. Our users shouldn't be sent to Bazzite's
# Discord for problems we caused.
sed -i -e "s|https://discord.bazzite.gg|${SUPPORT_URL}|g" \
    -e "s|Discord Server|support page|g" -e "s|Please join our|Please visit our|g" \
    "$IN/system_files/shared/usr/bin/on_gui_login.sh"
sed -i "s/Bazzite/${DISTRO_NAME}/g" \
    "$IN/iso.yaml" \
    "$IN/system_files/shared/usr/bin/on_gui_login.sh" \
    "$IN/system_files/shared/usr/bin/bootloader_restore"
sed -i "s/^echo \"Bazzite release/echo \"${DISTRO_NAME} release/" "$IN/titanoboa_hook_postrootfs.sh"

if grep -rn "'bazzite\*'" "$IN"; then
    echo "An image lookup still points at Bazzite." >&2
    exit 1
fi
echo "Installer ready in $IN"
