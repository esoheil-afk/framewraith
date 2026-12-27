#!/bin/bash
# In a Fedora container: does Fedora's own signed startup file show our menu with Secure Boot on?
set -euo pipefail
dnf -y -q install shim-x64 grub2-efi-x64 grub2-efi-x64-modules edk2-ovmf qemu-system-x86-core qemu-ui-curses mtools dosfstools ImageMagick socat python3 >/dev/null 2>&1 || dnf -y install shim-x64 grub2-efi-x64 edk2-ovmf qemu-system-x86-core mtools dosfstools ImageMagick socat python3 | tail -5
rpm -q shim-x64 grub2-efi-x64 edk2-ovmf
ls /usr/share/edk2/ovmf | tr '\n' ' '; echo
strings -a /boot/efi/EFI/fedora/grubx64.efi 2>/dev/null | grep -ciE 'unifont' || true
make() {   # make NAME CFG
    rm -f "$1.img"; truncate -s 200M "$1.img"; mkfs.vfat -n TRY "$1.img" >/dev/null
    mmd -i "$1.img" ::/EFI ::/EFI/BOOT ::/EFI/fedora ::/EFI/fedora/look ::/EFI/fedora/look/icons ::/loader ::/loader/entries
    for d in BOOT fedora; do mcopy -i "$1.img" /boot/efi/EFI/fedora/grubx64.efi ::/EFI/$d/; mcopy -i "$1.img" "$2" ::/EFI/$d/grub.cfg; done
    mcopy -i "$1.img" /boot/efi/EFI/fedora/shimx64.efi ::/EFI/BOOT/BOOTX64.EFI
    mcopy -i "$1.img" "$3"/*.p* "$3"/theme.txt ::/EFI/fedora/look/; mcopy -i "$1.img" "$3"/icons/*.png ::/EFI/fedora/look/icons/
    printf 'title Framewraith 0.7.3 (ostree:0)\nversion 2\noptions x\nlinux /vmlinuz\ninitrd /initrd\n' > a.conf
    printf 'title Framewraith 0.7.2 (ostree:1)\nversion 1\noptions x\nlinux /vmlinuz\ninitrd /initrd\n' > b.conf
    mcopy -i "$1.img" a.conf ::/loader/entries/ostree-2.conf; mcopy -i "$1.img" b.conf ::/loader/entries/ostree-1.conf
}
shoot() {  # shoot NAME WIDTH HEIGHT secure|open
    local code=/usr/share/edk2/ovmf/OVMF_CODE.secboot.fd vars=/usr/share/edk2/ovmf/OVMF_VARS.secboot.fd
    [[ "$4" == secure ]] || { code=/usr/share/edk2/ovmf/OVMF_CODE.fd; vars=/usr/share/edk2/ovmf/OVMF_VARS.fd; }
    cp "$vars" vars.fd
    qemu-system-x86_64 -enable-kvm -cpu host -m 1024 -machine q35,smm=on -global driver=cfi.pflash01,property=secure,value=on \
        -drive if=pflash,format=raw,readonly=on,file=$code -drive if=pflash,format=raw,file=vars.fd \
        -drive file="$1.img",format=raw,if=virtio -device VGA,edid=on,xres=$2,yres=$3 -display none -net none \
        -monitor unix:mon,server,nowait -daemonize
    for t in 6 9 16; do sleep $(( t == 6 ? 6 : t == 9 ? 3 : 7 )); echo "screendump /w/$1-$4-$2-$t.ppm" | socat - unix-connect:mon >/dev/null; sleep .5; done
    echo quit | socat - unix-connect:mon >/dev/null || true; sleep 1
}
make outside try/outside.cfg docs/design/startup-menu
make bundled try/bundled.cfg try/bundled
shoot outside 1920 1080 secure
shoot outside 1920 1080 open
shoot bundled 1920 1080 secure
shoot bundled 1280 800 secure
for p in *.ppm; do convert "$p" -resize 960x "${p%.ppm}.jpg"; done
montage -label '%t' *.jpg -tile 3x -geometry 640x+4+4 all.jpg
echo "PICTURES BEGIN"; base64 -w 200 all.jpg; echo "PICTURES END"
