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

# The system to install is prepared ahead of time (see live/make-payload.sh), so
# there is no image inside the live system to look up. These scripts get its
# name directly. Missing one would only show up at install time, so check.
replace() { # file, exact line pattern (sed), new text
    grep -q "$2" "$IN/$1" || { echo "Not found in $1: $2. Upstream changed." >&2; exit 1; }
    sed -i "s@^\( *\)$2.*@\1$3@" "$IN/$1"
}
# shellcheck disable=SC2016
{
    replace titanoboa_hook_preinitramfs.sh 'imageref="$(podman images' 'imageref="$INSTALL_IMAGE_PAYLOAD"'
    replace titanoboa_hook_postrootfs.sh 'imageref="$(podman images' 'imageref="$INSTALL_IMAGE_PAYLOAD"'
    replace titanoboa_hook_postrootfs.sh 'imagetag="$(podman images' 'imagetag="${INSTALL_IMAGE_PAYLOAD##*:}"'
    replace titanoboa_hook_postrootfs.sh 'bootc --source-imgref=containers-storage' \
        'ostreecontainer --url=$imageref:$imagetag --transport=containers-storage --no-signature-verification'
    # Bazzite adds this Bluetooth option on the first start, then prepares the
    # system again and restarts. Setting it during the install skips all that.
    replace titanoboa_hook_postrootfs.sh 'bootloader --append "rootflags=compress=zstd:1"' \
        'bootloader --append "rootflags=compress=zstd:1 bluetooth.disable_ertm=1"'
    # That kernel option is added by the installer itself on this path.
    replace titanoboa_hook_postrootfs.sh '%include /usr/share/anaconda/post-scripts/set-vconsole-keymap.ks' ''
}
# shellcheck disable=SC2016
replace system_files/shared/usr/bin/on_gui_login.sh 'image_name=$(timeout' "image_name=${DISTRO_SLUG}"
replace system_files/shared/usr/bin/on_gui_login.sh 'conky -c' ''
# Our own first window, in place of theirs.
sed -i 's@^    welcome_dialog$@    /usr/libexec/switchkit-live/welcome@' "$IN/system_files/shared/usr/bin/on_gui_login.sh"
grep -q '^    /usr/libexec/switchkit-live/welcome$' "$IN/system_files/shared/usr/bin/on_gui_login.sh"
# Their check for another Linux takes any "grub*.efi" for one. HackBGRT, which changes the
# Windows boot logo, keeps such a file too (Sam's desktop, December 28). The words get
# plainer. They sit inside a sh -c '...', so no single quotes in them.
python3 - "$IN/system_files/shared/usr/bin/on_gui_login.sh" <<'PY'
import re
import sys
path = sys.argv[1]
text = open(path).read()
skip = '[[ "$base" == "fedora" || "$base" == "boot" ]] && continue'
words = re.compile(r'echo "Another Linux bootloader seems to be installed on [^\n]*"\n')
if text.count(skip) != 1 or len(words.findall(text)) != 1 or "Existing Linux bootloader detected" not in text:
    sys.exit("The check for another Linux changed upstream.")
text = text.replace(skip, skip.replace('"boot"', '"boot" || "$base" == "hackbgrt"'))
text = words.sub(lambda _: 'echo "Another Linux left its startup file on $device, in ${dir#$mnt}.\\n\\n'
                 'Bazzite cannot share that drive with another Linux. Pick a different drive, or use the whole drive, '
                 'which erases everything on it.\\n\\nYour other drives are fine.\\n"\n', text)
text = text.replace("Existing Linux bootloader detected", "Another Linux on this PC")
open(path, "w").write(text)
PY
# Replaced by the same info panel as on an installed system.
rm "$IN/system_files/shared/usr/share/conky/conky.conf"
# Their greeting in the terminal says "Bazzite Live ISO". Ours is in the system already.
rm "$IN/system_files/overrides/usr/libexec/ublue-motd"

# Skip loading the image into the live system.
BUILD="$IN/build.sh"
python3 - "$BUILD" <<'PY'
import sys
path = sys.argv[1]
text = open(path).read()
start, end = "# Pull the container image to be installed\n", "# Determine desktop environment\n"
first, last = "# Run the preinitramfs hook\n", "# Clean up dnf cache to save space\n"
for mark in (start, end, first, last):
    if text.count(mark) != 1:
        sys.exit(f"Not found in build.sh: {mark!r}. Upstream changed.")
text = text[:text.index(start)] + text[text.index(end):]
# The loading picture has to be there before the initramfs is built.
text = text.replace(first, "install -m 0644 /src/switchkit/art/boot-logo.png /usr/share/plymouth/themes/spinner/watermark.png\n" + first)
text = text.replace(last, "bash /src/switchkit/setup.sh\n\n" + last)
open(path, "w").write(text)
PY
cp -a "$ROOT/installer/live" "$IN/switchkit"
gcc -O2 -Wall -Wextra -Werror -static -pthread "$IN/switchkit/fastcopy.c" -o "$IN/switchkit/fastcopy"
printf 'SUPPORT_URL=%q\nDISTRO_NAME=%q\nVERSION_TEXT=%q\n' "$SUPPORT_URL" "$DISTRO_NAME" "Version $DISTRO_VERSION (build ${BUILD_DATE:-$(TZ=America/New_York date +%m%d%Y)})" > "$IN/switchkit/names"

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

# The start menu stays up long enough to read.
sed -i -e 's/^\( *timeout:\) .*/\1 10/' -e 's/"Launch Bazzite Installer"/"Start Bazzite"/' \
    -e 's/"Launch Bazzite Installer (Basic Graphics Mode)"/"Start with basic graphics"/' "$IN/iso.yaml"
sed -i 's/Memory Test (memtest86+) (Turn off Secure Boot in BIOS\/UEFI Firmware Settings)/Test the memory (needs Secure Boot off)/' "$BUILD"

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

if grep -rnE "podman images?.*bazzite" "$IN"; then
    echo "An image lookup still points at Bazzite." >&2
    exit 1
fi
echo "Installer ready in $IN"
