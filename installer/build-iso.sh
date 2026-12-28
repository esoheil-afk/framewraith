#!/usr/bin/env bash
# Builds the ISO file. Runs in a Fedora container, with:
#   /rootfs    the live system     /payload  the prepared system to install
#   /output    where the ISO goes
# Follows Titanoboa's build_iso.sh (https://github.com/ublue-os/titanoboa), plus
# the payload, our menu colors and no unused boot files.
set -euxo pipefail
dnf install -y squashfs-tools xorriso yq mtools dosfstools

config=/rootfs/usr/lib/bootc-image-builder/iso.yaml
label="$(yq '.label' "$config")"
live=/rootfs/usr/libexec/switchkit-live
# shellcheck source=/dev/null
source "$live/names"   # DISTRO_NAME
mkdir -p /work/iso/{boot/grub2,images/pxeboot,LiveOS}
cd /work

# Two passes. The live system's files all belong to root, but the payload has to
# keep its real owners and security labels. The second pass also reuses files
# that are already in there, which keeps the ISO small.
squash=/work/iso/LiveOS/squashfs.img
mksquashfs /rootfs "$squash" -all-root -noappend -no-progress -comp zstd -Xcompression-level "${LEVEL:-19}" -e sysroot -e ostree
stat -c 'Live system: %s bytes' "$squash"
mksquashfs /payload "$squash" -no-progress
stat -c 'With the system to install: %s bytes' "$squash"
unsquashfs -ll "$squash" switchkit-payload/info

cp /rootfs/usr/lib/modules/*/initramfs.img iso/images/pxeboot/initrd.img
cp /rootfs/usr/lib/modules/*/vmlinuz iso/images/pxeboot/vmlinuz
cp -aT /rootfs/boot/efi/EFI EFI

{
    cat <<CFG
set timeout=$(yq '.grub2.timeout // 10' "$config")
set default=0
function load_video { insmod all_video; }
load_video
set gfxpayload=keep
# The TPM measures every file that loads here. That took 5 minutes in VMware.
if [ "\$grub_platform" = "efi" ]; then rmmod tpm; fi
insmod gzio
insmod part_gpt
insmod chain
search --no-floppy --set=root -l '$label'
set color_normal=light-gray/black
set menu_color_normal=light-gray/black
set menu_color_highlight=black/light-green
set look=(\$root)/boot/grub2/switchkit-look
if [ -f \$look/look.cfg ]; then source \$look/look.cfg; fi
CFG
    for i in $(yq '.grub2.entries | keys | .[]' "$config"); do
        echo "menuentry '$(yq ".grub2.entries[$i].name" "$config")' {"
        # Loading takes a while and GRUB shows nothing by itself. It looks broken.
        /rootfs/usr/libexec/switchkit/boot-text "$DISTRO_NAME" \
            "Black screen after this one? Restart and pick basic graphics."
        echo "  linux $(yq ".grub2.entries[$i].linux" "$config")"
        initrd="$(yq ".grub2.entries[$i].initrd" "$config")"
        if [[ "$initrd" != null ]]; then echo "  initrd $initrd"; fi
        echo "}"
    done
} | tee grub.cfg
for dir in EFI/* iso/boot/grub2; do cp grub.cfg "$dir/grub.cfg"; done
cp -aT EFI iso/EFI
mkdir -p iso/boot/grub2/switchkit-look
cp /rootfs/usr/share/switchkit/startup-menu/* iso/boot/grub2/switchkit-look/

truncate -s 100M uefi.img
mkfs.fat -F32 uefi.img
mcopy -i uefi.img -s EFI ::
xorriso -as mkisofs -R -V "$label" -partition_offset 16 -appended_part_as_gpt \
    -append_partition 2 C12A7328-F81F-11D2-BA4B-00A0C93EC93B ./uefi.img \
    -iso_mbr_part_type EBD0A0A2-B9E5-4433-87C0-68B6B72699C7 \
    -e --interval:appended_partition_2:all:: -no-emul-boot -iso-level 3 \
    -o /output/live.iso iso
