# Changelog

## 0.4 (in testing, not for download yet)

Everything since 0.2. The test builds 0.2.1, 0.2.2 and 0.3 were never published. See [every build](docs/builds.md).

- Install rebuilt: the ISO carries the system ready to copy, instead of unpacking 258 layers one by one
- Install screen with a real progress bar, time left, a details box and slides
- First window says Framewraith isn't installed yet and offers to install it. The welcome page waits until after the install
- New F logo, our colors in the installer, our loading screen
- Two desktops: Command Center with a live info panel, and Clean
- New Welcome window, with "How will you use this PC?": all gaming, light gaming or work
- New wallpapers and info panel, with a world map desktop
- Lockdown: cut the network, clear the clipboard and lock the screen in one click, or with Ctrl + Shift + F12
- Help in the start menu: type a word like clock or internet and get a short answer
- Apps install with a progress bar on their card, without a terminal, and one button updates them all
- This PC, Documents and Settings on the desktop, next to Welcome and Get your Windows apps
- Drive health and a drive speed test on the Apps page
- Password managers on the Apps page: Bitwarden, Proton Pass, KeePassXC and 1Password. None comes installed
- Back up your files to a USB drive with Pika Backup
- "Get your Windows apps" on the desktop: one click each for Discord, Zoom, Spotify and more, with Kdenlive for editing videos
- No AI unless you ask: Firefox's AI features are off, Claude and ChatGPT sit in their own folder, and a build stops if an AI app gets in
- Updates opens a real window with progress bars and a way to go back, made by Robert French as Bazzite Updater. Also a button that adds Windows to the startup menu
- Clock with seconds, 24-hour time and month-first dates in the US
- Live desktop follows your time zone during the install
- One clear time left for the whole install, a step list, and "Done in 12 minutes" at the end
- A message on the black "Booting" screen and a progress bar on the loading screen
- Own Welcome window, login screen and settings, without Bazzite's name in the way
- Nothing reports in: Fedora's weekly install counter and Firefox's usage reports are off
- Every ISO now gets installed and started in a virtual machine automatically before anyone downloads it

## Unreleased

- First real test of 0.2: it starts and reaches the desktop in VMware. See the [test log](docs/test-log.md) and [every build](docs/builds.md)
- Website: every VMware setup page explained, a clear UEFI step, and what VMware's messages mean

## 0.2 (December 2026)

- New name: **Framewraith**
- AMD, Intel and Nvidia drivers in one image
- Privacy mode, free VPN, private browsers, virus scanner, Kali tools in a container
- `how`: ask for a command in plain English
- Own wallpaper, logo and accent color
- First public test build

## 0.1 (December 2026)

- First build: three desktop styles, `.exe` helper, KVM, live installer ISO
