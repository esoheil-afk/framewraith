# Changelog

## 0.9.3 (beta)

Everything since 0.7.4. The test builds 0.8 to 0.9.2 were never published. See [every build](docs/builds.md).

- This PC: a window with your folders and all your drives. Drives inside the PC open when you sign in
- A new side panel with gauges, on the main monitor, with the speed of your drives
- Full speed by itself while a game runs, and a Power button by the clock
- A taskbar on every monitor
- Window buttons like in Windows, a line, a square and an X
- Word, Excel and PowerPoint files open in ONLYOFFICE, and a PDF file has an icon that says PDF
- An easier terminal: `space`, `memory`, `specs`, and Windows commands like `ipconfig`
- The Updates page says when your PC is already updating by itself
- Homebrew's statistics are off
- Every weekly update is installed, started and checked in a virtual machine before PCs get it
- About this PC, Framewraith Hub and the side panel agree on your memory and free space, and show your graphics card's own name
- The side panel shows the processor's speed, and says which heat is the processor and which the graphics card
- The installer says what's on each drive in plain words, and starts with "Use entire disk" when Windows is on another drive
- Windows is in the startup menu from the first start
- Less to do on the first start
- The logo on the wallpapers and the sign-in screen isn't cut off on a wide monitor
- This PC is the first icon on the desktop of a new account

Known: one update from 0.7.4 can take up to an hour. Starting is slow in VMware, and sometimes shows lines of text instead of the logo.

## 0.7.4 (beta)

Everything since 0.5. The test builds 0.6 to 0.7.3 were never published. See [every build](docs/builds.md).

- Windows and Framewraith on one PC, each on its own drive: the installer says which drive has Windows, Windows is in the startup menu, and one button restarts into it. It also works when Windows is locked with BitLocker. Only tested in a virtual machine so far
- Framewraith Hub: the Welcome window has a new name and a new look, with a search and a welcome page when you sign in
- Updates shows what's new and how much it downloads before you start, and never restarts by itself. You can pause it for a week and look at the history
- About this PC: your processor and its speed, graphics, memory, storage and version, on one page
- A startup menu with our logo, also with Secure Boot on
- Installing works with Secure Boot on
- A much shorter black screen at startup in virtual machines with a TPM
- "Restarting" on the whole screen after an install, where there was an empty desktop for half a minute
- The installer's window can be moved and minimized, and leaves room for the side panel
- Network and Recycle Bin on the desktop, a terminal that's called Terminal, and our own icon for the app store
- Firewall as a switch, with its own icon near the clock when it's open

## 0.5 (beta)

- Firewall closed to other PCs on your network. Fedora's desktop setting leaves most ports open. One button opens it when you host a game at home
- Going back to the version before now sticks: the PC waits for a newer version instead of installing the same one again
- One Updates page: update everything, go back, or update only your apps
- Apps install with a progress bar on their card, without a terminal, and one button updates them all
- This PC, Documents and Settings on the desktop, next to Welcome and Get your Windows apps
- Drive health and a drive speed test on the Apps page
- Password managers on the Apps page: Bitwarden, Proton Pass, KeePassXC and 1Password. None comes installed
- The side panel shows heat on a line of its own, says why when there's no sensor, and uses plain names for the system's own programs
- Lockdown's shortcut is Ctrl + Shift + F12, because the old one also locked the Windows PC around a virtual machine
- Copying a file from Windows into a VMware virtual machine no longer turns it into a text file with an address in it (still to be checked in VMware)
- PCs that update keep their wallpaper and get new desktop icons
- The privacy shield near the clock has its picture back
- More answers in Help, and plain words on the Manage page
- Installer: shorter slides, and the blue Secure Boot screen explained before the restart
- Bazzite's name is gone from the Updates window and the search. The credits stay

## 0.4 (test build, not published)

Never published. Everything since 0.2. The test builds 0.2.1, 0.2.2 and 0.3 were never published. See [every build](docs/builds.md).

- Install rebuilt: the ISO carries the system ready to copy, instead of unpacking 258 layers one by one
- Install screen with a real progress bar, time left, a details box and slides
- First window says Framewraith isn't installed yet and offers to install it. The welcome page waits until after the install
- New F logo, our colors in the installer, our loading screen
- Two desktops: Command Center with a live info panel, and Clean
- New Welcome window, with "How will you use this PC?": all gaming, light gaming or work
- New wallpapers and info panel, with a world map desktop
- Lockdown: cut the network, clear the clipboard and lock the screen in one click
- Help in the start menu: type a word like clock or internet and get a short answer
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
