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
    freerdp

# Socket activation: libvirt uses no resources until someone opens a VM.
systemctl enable libvirtd.socket

# --- Our files -------------------------------------------------------------
cp -a /ctx/system_files/. /
chmod 0755 /usr/bin/switchkit /usr/bin/switchkit-open-exe /usr/libexec/switchkit/*

# ujust commands
JUSTFILE=/usr/share/ublue-os/justfile
JUST_IMPORT='import "/usr/share/ublue-os/just/70-switchkit.just"'
grep -qxF "$JUST_IMPORT" "$JUSTFILE" || echo "$JUST_IMPORT" >> "$JUSTFILE"

# New accounts start on the Windows-style layout. Plasma builds the first
# desktop from this template.
cp /usr/share/switchkit/layouts/windows.js \
    /usr/share/plasma/layout-templates/org.kde.plasma.desktop.defaultPanel/contents/layout.js

# Put our "coming from Windows or Mac" page first in the welcome portal.
python3 /ctx/build_files/patch-portal.py \
    /usr/share/yafti/yafti.yml /usr/share/switchkit/portal/switching.yml "$DISTRO_NAME"

# --- Name and identity -----------------------------------------------------
bash /ctx/build_files/branding.sh

update-desktop-database /usr/share/applications || true
