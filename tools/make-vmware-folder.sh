#!/usr/bin/env bash
# Makes a zip with a ready VMware Workstation virtual machine, without the ISO.
# People unzip it, put the ISO next to it and double-click Framewraith.vmx.
# Usage: make-vmware-folder.sh ISO_FILE_NAME OUTPUT.zip [windows]    Needs qemu-img and zip.
# With "windows" it has two drives, to try Windows 11 and our system on one PC.
# The folder, and the name VMware shows, match the ISO: framewraith-0.4-12242026.
#
# A folder and not an OVA: importing an OVA can drop settings, and it can't find
# the ISO by itself. The settings are the same as the steps on /download.
set -euo pipefail
iso="${1:?ISO file name}" out="$(realpath -m "${2:?output zip}")"
# shellcheck source=/dev/null
source "$(dirname "$0")/../distro.env"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
kind="${3:-}"
[[ -z "$kind" || "$kind" == windows ]] || { echo "The third word can only be: windows" >&2; exit 2; }
folder="${iso%.iso}${kind:+-with-windows}"
dir="$work/$folder"
mkdir "$dir"
# 80 GB for the virtual machine, a few MB on the PC until something is in it.
qemu-img create -q -f vmdk -o subformat=monolithicSparse,adapter_type=lsilogic,hwversion=20 "$dir/$DISTRO_NAME.vmdk" "$([[ "$kind" ]] && echo 100G || echo 80G)"
cat > "$dir/$DISTRO_NAME.vmx" <<VMX
.encoding = "UTF-8"
config.version = "8"
virtualHW.version = "20"
displayName = "$folder"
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
3. Double-click $DISTRO_NAME.vmx. It opens in VMware. Then click "Power on this
   virtual machine".
4. If VMware asks whether you moved or copied it, choose "I copied it".

It uses 4 processor cores and 12 GB of memory. If your PC has 16 GB or less,
lower it to 8 GB first: VM > Settings > Memory.

If you see "Network boot", VMware didn't find the ISO. Go to
VM > Settings > CD/DVD, pick the ISO, and tick "Connect at power on".
TXT
if [[ "$kind" ]]; then
    # Two drives of different sizes, so nobody mixes them up in an installer. Each on
    # its own controller, like two NVMe drives in a real PC.
    qemu-img create -q -f vmdk -o subformat=monolithicSparse,adapter_type=lsilogic,hwversion=20 "$dir/Windows.vmdk" 80G
    vmx="$dir/$DISTRO_NAME.vmx"
    # Windows 11 wants Secure Boot and a TPM, and has no driver for vmxnet3. A TPM can't
    # come ready in the folder: VMware makes it on each PC. Its "managedVM.autoAddVTPM"
    # line didn't add one on the owner's PC (0.7.1, December 26), so the steps do.
    sed -i -e 's/^guestOS = .*/guestOS = "windows11-64"/' \
        -e 's/^uefi.secureBoot.enabled = .*/uefi.secureBoot.enabled = "TRUE"/' \
        -e 's/^ethernet0.virtualDev = .*/ethernet0.virtualDev = "e1000e"/' \
        -e 's/^nvme0:0.fileName = .*/nvme0:0.fileName = "Windows.vmdk"/' \
        -e 's/^sata0:1.fileName = .*/sata0:1.fileName = "Windows11.iso"/' "$vmx"
    cat >> "$vmx" <<VMX
nvme1.present = "TRUE"
nvme1:0.present = "TRUE"
nvme1:0.fileName = "$DISTRO_NAME.vmdk"
sata0:2.present = "TRUE"
sata0:2.deviceType = "cdrom-image"
sata0:2.fileName = "$iso"
sata0:2.startConnected = "FALSE"
VMX
    cat > "$dir/READ ME FIRST.txt" <<TXT
Windows 11 and $DISTRO_NAME on one virtual PC

It has two empty drives: 80 GB for Windows, 100 GB for $DISTRO_NAME.
Both start small and grow. Have about 80 GB free on your PC.

The same steps with pictures: framewraith.com/dual-boot#practice

GET READY
1. Move this folder somewhere outside OneDrive, like C:\\VMs.
2. Put the Windows 11 ISO in this folder and rename it to:
   Windows11.iso
3. Put the $DISTRO_NAME ISO in this folder too. Keep its name:
   $iso
4. Double-click $DISTRO_NAME.vmx. It opens in VMware. Don't power it on yet.
5. Windows 11 needs a TPM, so add a virtual one:
   VM > Settings > Options > Encryption (Access Control in older versions) >
   Encrypt. Pick "Only the files needed to support a virtual TPM" and write the
   password down. Then Hardware > Add > Trusted Platform Module > Finish.

INSTALL WINDOWS
6. Power it on. When it says "Press any key to boot from CD or DVD", click in the
   window and press a key right away.
7. Install Windows on the 80 GB drive. Leave the 100 GB drive empty.
8. In Windows, hold Shift and click Shut down. Take a snapshot, so you can come
   back to this point.

INSTALL $DISTRO_NAME
9. VM > Settings > Hardware. On CD/DVD (Windows11.iso), untick "Connect at power
   on". On CD/DVD 2 (the $DISTRO_NAME ISO), tick it.
10. VM > Power > Power On to Firmware. Pick the CD drive that ends in (2.0).
11. Install on the 100 GB drive. The installer says Windows is on the other one.
12. Restart. When the blue screen comes up, press a key within 10 seconds, then:
    Enroll MOK, Continue, Yes. The password is universalblue. Then Reboot.

GOOD TO KNOW
- Leave the guest system on Windows 11 (VM > Settings > Options > General). Set to
  Linux, Windows sometimes stops on its logo.
- Windows can turn on its own encryption. If it did, save the recovery key at
  aka.ms/myrecoverykey before step 8.
- If Windows Setup says this PC can't run Windows 11, the TPM is missing. Turn the
  virtual PC off and do step 5.
- If the installer comes up again, untick "Connect at power on" for CD/DVD 2.

It uses 4 processor cores and 12 GB of memory. If your PC has 16 GB or less,
lower it to 8 GB first: VM > Settings > Memory.
TXT
fi
sed -i 's/$/\r/' "$dir/$DISTRO_NAME.vmx" "$dir/READ ME FIRST.txt"
rm -f "$out"
(cd "$work" && zip -qr "$out" "$folder")
