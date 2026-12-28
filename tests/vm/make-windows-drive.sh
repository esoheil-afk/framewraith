#!/usr/bin/env bash
# Makes a second drive with a pretend Windows for the automatic test: the same
# parts and file names as a real one, and a tiny program where Windows would start.
# Usage: make-windows-drive.sh FILE   (needs root for the files on it)
set -euo pipefail
file="$1"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
truncate -s 3G "$file"
sfdisk --quiet "$file" <<'PARTS'
label: gpt
size=200M, type=C12A7328-F81F-11D2-BA4B-00A0C93EC93B, name="EFI system partition"
size=16M, type=E3C9E316-0B5C-4DB8-817D-F92DF00215AE, name="Microsoft reserved partition"
size=2G, type=EBD0A0A2-B9E5-4433-87C0-68B6B72699C7, name="Basic data partition"
PARTS
cat > "$work/grub.cfg" <<'CFG'
serial --unit=0 --speed=115200
terminal_output serial console
echo "TEST pretend-windows-started"
sleep 4
halt
CFG
grub-mkstandalone --format=x86_64-efi --output="$work/bootmgfw.efi" --modules="serial sleep halt echo" "boot/grub/grub.cfg=$work/grub.cfg"
# Each part gets its own loop device, so nothing waits for the partition names.
part() { # number
    read -r start size < <(sfdisk --json "$file" | jq -r ".partitiontable.partitions[$1 - 1] | \"\(.start) \(.size)\"")
    sudo losetup --offset $((start * 512)) --sizelimit $((size * 512)) --find --show "$file"
}
mkdir "$work/mnt"
esp="$(part 1)"
sudo mkfs.vfat -F 32 "$esp" > /dev/null
sudo mount -t vfat "$esp" "$work/mnt"
sudo mkdir -p "$work/mnt/EFI/Microsoft/Boot"
sudo cp "$work/bootmgfw.efi" "$work/mnt/EFI/Microsoft/Boot/bootmgfw.efi"
sudo umount "$work/mnt"
sudo losetup --detach "$esp"
main="$(part 3)"
sudo mkntfs --quick --label Windows "$main" > /dev/null
sudo ntfs-3g "$main" "$work/mnt"
sudo mkdir -p "$work/mnt/Windows/System32" "$work/mnt/Users/Sam"
echo pretend | sudo tee "$work/mnt/Windows/System32/ntoskrnl.exe" > /dev/null
echo "Don't lose me" | sudo tee "$work/mnt/Users/Sam/letter.txt" > /dev/null
sudo umount "$work/mnt"
sync
sudo losetup --detach "$main"
