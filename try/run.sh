#!/bin/bash
set -euo pipefail
dnf -y install shim-x64 grub2-efi-x64 edk2-ovmf qemu-system-x86-core mtools dosfstools ImageMagick socat grub2-tools-extra grub2-tools >/dev/null 2>&1
rpm -q shim-x64 grub2-efi-x64 edk2-ovmf; grub2-script-check try/custom.cfg try/look/look.cfg && echo "scripts fine"
make() {   # make NAME LOOK_FOLDER
    rm -f "$1.img"; truncate -s 200M "$1.img"; mkfs.vfat -n TRY "$1.img" >/dev/null
    mmd -i "$1.img" ::/EFI ::/EFI/BOOT ::/EFI/fedora ::/loader ::/loader/entries ::/grub2 ::/grub2/switchkit-look
    for d in BOOT fedora; do mcopy -i "$1.img" /boot/efi/EFI/fedora/grubx64.efi ::/EFI/$d/; mcopy -i "$1.img" try/grub.cfg ::/EFI/$d/grub.cfg; done
    mcopy -i "$1.img" /boot/efi/EFI/fedora/shimx64.efi ::/EFI/BOOT/BOOTX64.EFI
    mcopy -i "$1.img" try/custom.cfg ::/grub2/; mcopy -i "$1.img" "$2"/* ::/grub2/switchkit-look/
    printf 'title Framewraith\nversion 2\noptions x\nlinux /vmlinuz\n' > a.conf
    printf 'title Framewraith, the version before\nversion 1\noptions x\nlinux /vmlinuz\n' > b.conf
    mcopy -i "$1.img" a.conf ::/loader/entries/ostree-2.conf; mcopy -i "$1.img" b.conf ::/loader/entries/ostree-1.conf
}
key() { echo "$1" | socat - unix-connect:mon >/dev/null; sleep "${2:-.4}"; }
shoot() {  # shoot IMAGE secure|open WIDTH HEIGHT
    local more=(-machine q35)
    local code=/usr/share/edk2/ovmf/OVMF_CODE.fd vars=/usr/share/edk2/ovmf/OVMF_VARS.fd
    if [[ "$2" == secure ]]; then code=/usr/share/edk2/ovmf/OVMF_CODE.secboot.fd vars=/usr/share/edk2/ovmf/OVMF_VARS.secboot.fd
        more=(-machine q35,smm=on -global driver=cfi.pflash01,property=secure,value=on); fi
    cp "$vars" vars.fd
    qemu-system-x86_64 -enable-kvm -cpu host -m 1024 "${more[@]}" \
        -drive if=pflash,format=raw,readonly=on,file=$code -drive if=pflash,format=raw,file=vars.fd \
        -drive file="$1.img",format=raw,if=virtio -device VGA,edid=on,xres=$3,yres=$4 -display none -net none -monitor unix:mon,server,nowait -daemonize
    sleep 9; key "screendump /w/$1-$2-$3-1.ppm"
    for _ in 1 2 3 4; do key "sendkey down" .3; done; key "sendkey ret" 3; key "screendump /w/$1-$2-$3-2.ppm"; key "sendkey esc" 3; key "screendump /w/$1-$2-$3-3.ppm"
    key quit 1 || true
}
make good try/look
cp -r try/look try/half; rm try/half/logo.png; make missing try/half
cp -r try/look try/bad; head -c 9000 try/look/bg.png > try/bad/bg.png; make broken try/bad
cp -r try/look try/nothing; rm try/nothing/*; echo > try/nothing/x; make nothing try/nothing
shoot good secure 1920 1080; shoot good open 1920 1080; shoot good secure 1024 768; shoot missing secure 1280 800; shoot broken secure 1280 800; shoot nothing secure 1280 800
for p in *.ppm; do echo "$p $(identify -format %wx%h "$p")"; convert "$p" -resize 900x "${p%.ppm}.jpg"; done
montage -label '%t' *.jpg -tile 3x -geometry 640x+4+4 all.jpg
echo "PICTURES BEGIN"; base64 -w 200 all.jpg; echo "PICTURES END"
