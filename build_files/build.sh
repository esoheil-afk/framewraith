#!/usr/bin/env bash
# Runs inside the image build. Everything we add on top of Bazzite starts here.
set -xeuo pipefail

# shellcheck source=/dev/null
source /ctx/distro.env

# --- Virtualization, installed out of the box ------------------------------
# Packages the base already has are skipped by dnf.
dnf5 install -y \
    libvirt \
    libvirt-daemon-kvm \
    qemu-kvm \
    virt-manager \
    virt-viewer \
    edk2-ovmf \
    swtpm \
    swtpm-tools \
    virtiofsd \
    podman-compose \
    freerdp \
    openssh-clients \
    inxi \
    lm_sensors \
    smartmontools

# Socket activation: libvirt uses no resources until someone opens a VM.
systemctl enable libvirtd.socket

# --- Our files -------------------------------------------------------------
cp -a /ctx/system_files/. /
chmod 0755 /usr/bin/how /usr/bin/switchkit /usr/bin/switchkit-open-exe /usr/libexec/switchkit/*

# ujust commands
JUSTFILE=/usr/share/ublue-os/justfile
JUST_IMPORT='import "/usr/share/ublue-os/just/70-switchkit.just"'
grep -qxF "$JUST_IMPORT" "$JUSTFILE" || echo "$JUST_IMPORT" >> "$JUSTFILE"

# New accounts start on the Windows-style layout. Plasma builds the first
# desktop from this template.
cp /usr/share/switchkit/layouts/windows.js \
    /usr/share/plasma/layout-templates/org.kde.plasma.desktop.defaultPanel/contents/layout.js

# The first desktop also gets our wallpaper. Kept out of the layout files so that
# switching styles later never replaces a wallpaper someone picked.
WALLPAPER=/usr/share/switchkit/art/wallpaper-night.jpg
cat >> /usr/share/plasma/layout-templates/org.kde.plasma.desktop.defaultPanel/contents/layout.js <<JS

desktops().forEach(function (d) {
    d.wallpaperPlugin = "org.kde.image"
    d.currentConfigGroup = ["Wallpaper", "org.kde.image", "General"]
    d.writeConfig("Image", "file://$WALLPAPER")
})
JS
kwriteconfig6 --file /etc/xdg/kscreenlockerrc --group Greeter --group Wallpaper \
    --group org.kde.image --group General --key Image "file://$WALLPAPER"
kwriteconfig6 --file /etc/xdg/kdeglobals --group General --key AccentColor 47,227,155

# Put our "coming from Windows or Mac" page first in the welcome portal.
python3 /ctx/build_files/patch-portal.py \
    /usr/share/yafti/yafti.yml /usr/share/switchkit/portal/switching.yml "$DISTRO_NAME"

# --- Name and identity -----------------------------------------------------
bash /ctx/build_files/branding.sh

update-desktop-database /usr/share/applications || true

# --- Checks: fail the build here, not on someone's PC -----------------------
for cmd in scp virt-manager distrobox flatpak kdialog konsole busctl inxi brh; do
    command -v "$cmd" > /dev/null || { echo "Missing command: $cmd" >&2; exit 1; }
done
if [[ "$BOTH_DRIVERS" == yes ]]; then
    # AMD and Intel: Mesa's Vulkan drivers. Nvidia: the kernel module and tools.
    ls /usr/share/vulkan/icd.d/radeon_icd.*.json /usr/share/vulkan/icd.d/intel_icd.*.json
    rpm -q nvidia-driver || rpm -qa | grep -i '^nvidia'
    find /usr/lib/modules -name 'nvidia.ko*' | grep .
    find /usr/lib/modules -name 'amdgpu.ko*' | grep .
fi
ujust --list > /dev/null
