#!/usr/bin/env bash
# Makes a zip with a ready VMware Workstation virtual machine, without the ISO.
# People unzip it, put the ISO next to it and double-click Framewraith.vmx.
# Usage: make-vmware-folder.sh ISO_FILE_NAME OUTPUT.zip [LABEL]    Needs qemu-img and zip.
# LABEL, like "build05", goes in the folder name and the name VMware shows.
#
# A folder and not an OVA: importing an OVA can drop settings, and it can't find
# the ISO by itself. The settings are the same as the steps on /download.
set -euo pipefail
iso="${1:?ISO file name}" out="$(realpath -m "${2:?output zip}")"
# shellcheck source=/dev/null
source "$(dirname "$0")/../distro.env"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
label="${3:-}"
folder="$DISTRO_NAME-${label:-VM}"
dir="$work/$folder"
mkdir "$dir"
# 80 GB for the virtual machine, a few MB on the PC until something is in it.
qemu-img create -q -f vmdk -o subformat=monolithicSparse,adapter_type=lsilogic,hwversion=20 "$dir/$DISTRO_NAME.vmdk" 80G
cat > "$dir/$DISTRO_NAME.vmx" <<VMX
.encoding = "UTF-8"
config.version = "8"
virtualHW.version = "20"
displayName = "$DISTRO_NAME${label:+ $label}"
guestOS = "fedora-64"
firmware = "efi"
uefi.secureBoot.enabled = "FALSE"
numvcpus = "4"
cpuid.coresPerSocket = "4"
memsize = "12288"
ulm.disableMitigations = "TRUE"
mks.enable3d = "FALSE"
svga.present = "TRUE"
pciBridge0.present = "TRUE"
pciBridge4.present = "TRUE"
pciBridge4.virtualDev = "pcieRootPort"
pciBridge4.functions = "8"
pciBridge5.present = "TRUE"
pciBridge5.virtualDev = "pcieRootPort"
pciBridge5.functions = "8"
pciBridge6.present = "TRUE"
pciBridge6.virtualDev = "pcieRootPort"
pciBridge6.functions = "8"
pciBridge7.present = "TRUE"
pciBridge7.virtualDev = "pcieRootPort"
pciBridge7.functions = "8"
vmci0.present = "TRUE"
hpet0.present = "TRUE"
nvme0.present = "TRUE"
nvme0:0.present = "TRUE"
nvme0:0.fileName = "$DISTRO_NAME.vmdk"
sata0.present = "TRUE"
sata0:1.present = "TRUE"
sata0:1.deviceType = "cdrom-image"
sata0:1.fileName = "$iso"
sata0:1.startConnected = "TRUE"
ethernet0.present = "TRUE"
ethernet0.connectionType = "nat"
ethernet0.virtualDev = "vmxnet3"
ethernet0.addressType = "generated"
usb.present = "TRUE"
ehci.present = "TRUE"
usb_xhci.present = "TRUE"
sound.present = "TRUE"
sound.virtualDev = "hdaudio"
sound.fileName = "-1"
sound.autodetect = "TRUE"
floppy0.present = "FALSE"
VMX
cat > "$dir/READ ME FIRST.txt" <<TXT
$DISTRO_NAME in VMware Workstation

1. Move this folder somewhere outside OneDrive, like C:\\VMs.
2. Put the ISO in this folder. Keep its name:
   $iso
3. Double-click $DISTRO_NAME.vmx and press "Power on this virtual machine".
4. If VMware asks whether you moved or copied it, choose "I copied it".

It uses 4 processor cores and 12 GB of memory. If your PC has 16 GB or less,
lower it to 8 GB first: VM > Settings > Memory.

If you see "Network boot", VMware didn't find the ISO. Go to
VM > Settings > CD/DVD, pick the ISO, and tick "Connect at power on".
TXT
sed -i 's/$/\r/' "$dir/$DISTRO_NAME.vmx" "$dir/READ ME FIRST.txt"
rm -f "$out"
(cd "$work" && zip -qr "$out" "$folder")
