#!/usr/bin/env bash
# Renames the user-visible parts of the OS.
#
# ID stays "bazzite" on purpose: third-party repos and scripts key off it.
# "image-name" gets an -nvidia ending because Bazzite's scripts look for it to
# turn on Nvidia fixes. The ones that matter also check for a real Nvidia card.
# image-info.json is what the update tools and hardware setup scripts read, so
# only the name, vendor and ref change there.
set -xeuo pipefail

ENV_FILE="${ENV_FILE:-/ctx/distro.env}"
ROOT="${ROOT:-}"
# shellcheck source=/dev/null
source "$ENV_FILE"
IMAGE_TAG="${IMAGE_TAG:-latest}"
: "${IMAGE_NAME:?}" "${IMAGE_VENDOR:?}"

OS_RELEASE="$ROOT/usr/lib/os-release"
INFO="$ROOT/usr/share/ublue-os/image-info.json"
HOME_URL="${PROJECT_URL:-https://github.com/${IMAGE_VENDOR}/${DISTRO_SLUG}}"

set_field() {
    local key="$1" value="$2"
    if grep -q "^${key}=" "$OS_RELEASE"; then
        sed -i "s|^${key}=.*|${key}=\"${value}\"|" "$OS_RELEASE"
    else
        echo "${key}=\"${value}\"" >> "$OS_RELEASE"
    fi
}

set_field NAME "$DISTRO_NAME"
set_field PRETTY_NAME "$DISTRO_NAME $DISTRO_VERSION"
# The Updates window reads the date of the last update from here. Upstream's own
# text has the date of the Bazzite version underneath.
set_field VERSION "$DISTRO_VERSION ($(TZ=America/New_York date +%Y%m%d))"
set_field BOOTLOADER_NAME "$DISTRO_NAME $DISTRO_VERSION"
set_field DEFAULT_HOSTNAME "$DISTRO_SLUG"
set_field HOME_URL "$HOME_URL"
set_field DOCUMENTATION_URL "$HOME_URL"
set_field SUPPORT_URL "$HOME_URL/issues"
set_field BUG_REPORT_URL "$HOME_URL/issues"
set_field VARIANT_ID "$IMAGE_NAME"

tmp="$(mktemp)"
jq --arg name "$IMAGE_NAME" --arg vendor "$IMAGE_VENDOR" --arg tag "$IMAGE_TAG" \
    '."image-name" = $name + "-nvidia"
     | ."image-vendor" = $vendor
     | ."image-ref" = "ostree-unverified-registry:ghcr.io/\($vendor)/\($name)"
     | ."image-tag" = $tag' "$INFO" > "$tmp"
cat "$tmp" > "$INFO"
rm -f "$tmp"

# The PC's own startup list (the F12 menu) takes its name from this file.
RELEASE="$ROOT/etc/system-release"
if [[ -f "$RELEASE" ]]; then
    text="$(sed "s/^.* release /$DISTRO_NAME release /" "$RELEASE")"
    rm -f "$RELEASE"
    echo "$text" > "$RELEASE"
fi

ABOUT="$ROOT/etc/xdg/kcm-about-distrorc"
if [[ -f "$ABOUT" ]]; then
    sed -i -e "s|^Name=.*|Name=${DISTRO_NAME}|" -e "s|^Website=.*|Website=https://framewraith.com|" "$ABOUT"
fi
