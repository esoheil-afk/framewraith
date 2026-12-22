# Paddock OS

A gaming desktop for people leaving Windows or macOS. Built on [Bazzite](https://bazzite.gg), which is Fedora with KDE Plasma, Steam and graphics drivers already set up.

**Status: 0.1, never booted.** The desktop layouts and helper scripts were tested on their own. The full image and the ISO have not been built yet.

## What it adds to Bazzite

- **Three desktop styles**, switchable any time: Windows 11, Windows 10 and Mac (`switchkit layout windows|classic|mac|undo`)
- **Double-click an .exe** and it offers the Linux version if there is one, or opens it in Bottles (`system_files/usr/share/switchkit/apps.json`)
- **KVM built in**, with Virtual Machine Manager, UEFI and TPM support for Windows 11 VMs
- **A welcome page** to set up office apps, hardware monitoring, Claude, ChatGPT and VMs
- **Windows shortcuts**: Win+Shift+S, Win+I, Ctrl+Shift+Esc

## What it can't do

- Run games whose anti-cheat blocks Linux, such as Valorant, Fortnite, Call of Duty and Battlefield 6
- Run HWiNFO against real hardware, because it needs a Windows driver
- Use Windows-only hardware drivers or RGB and fan software

## Build it

1. Put these files on the `main` branch of a GitHub repo. **Build image** starts by itself.
2. On GitHub, open the finished package (Packages, on your profile) and make it public. Installed PCs need that to get updates.
3. Run **Build installer ISO** from the Actions tab and pick your graphics card.
4. Download the ISO from the finished run.

## Try it in VMware Workstation

Guest type Fedora 64-bit, UEFI firmware, Secure Boot off, 4 or more cores, 8 GB of RAM, 80 GB of disk, 3D acceleration on. To test KVM inside it, also turn on "Virtualize Intel VT-x/EPT or AMD-V/RVI".

A VM shows whether it installs, boots and looks right. It tells you nothing useful about game performance.

## Dual boot with Windows 11

Do this only after it has worked in a VM.

1. Back up Windows and save your BitLocker recovery key. Changing Secure Boot or the boot order can make Windows ask for it.
2. Use a second drive if you can. It keeps the two systems' boot files apart.
3. Turn off Fast Startup in Windows.
4. Install with Secure Boot off, or enroll the Universal Blue key first: https://docs.bazzite.gg/sb

## Rename it

Change `distro.env`. Check the new name for trademark conflicts before publishing, and don't use "Windows" or "Mac" in it.

## Tests

`bash tests/run.sh`
