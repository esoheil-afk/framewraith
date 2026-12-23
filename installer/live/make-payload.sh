#!/usr/bin/env bash
# Runs in a container while the ISO is built. Unpacks the system image into the
# exact form it has on an installed PC, so the installer only has to copy it.
# Usage: make-payload.sh IMAGE OUTPUT_DIR FASTCOPY
set -euxo pipefail
image="$1" out="$2" fastcopy="$3"
repo="$out/switchkit-payload/repo"
mkdir -p "$repo"
ostree --repo="$repo" init --mode=bare
ostree container image pull "$repo" "ostree-unverified-registry:$image"
ref="$(ostree --repo="$repo" refs | grep '^ostree/container/image/')"
[[ "$(wc -l <<< "$ref")" == 1 ]]
commit="$(ostree --repo="$repo" rev-parse "$ref")"

# A program without its security label can stop the installed system from starting.
ostree --repo="$repo" ls -X "$commit" /usr/lib/systemd/systemd | tee /dev/stderr |
    grep 'system_u:object_r:init_exec_t:s0' > /dev/null

{
    echo "IMAGE=$image"
    echo "COMMIT=$commit"
    echo "SYSTEM_BYTES=$("$fastcopy" --count "$repo/objects")"
    echo "APPS_BYTES=$("$fastcopy" --count /var/lib/flatpak)"
} | tee "$out/switchkit-payload/info"
find "$repo/objects" -type f | wc -l
