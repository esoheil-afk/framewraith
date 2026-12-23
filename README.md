<img src="system_files/usr/share/switchkit/art/logo.svg" alt="Framewraith logo" width="96">

# Framewraith: a gaming Linux desktop for people leaving Windows

[![Build image](https://github.com/esoheil-afk/framewraith/actions/workflows/build.yml/badge.svg)](https://github.com/esoheil-afk/framewraith/actions/workflows/build.yml)
[![License: Apache 2.0](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)
[![Latest build](https://img.shields.io/github/v/release/esoheil-afk/framewraith?include_prereleases&label=download)](https://github.com/esoheil-afk/framewraith/releases)

![Framewraith desktop](docs/screenshots/windows.jpg)

> **Under construction.** The system builds, but it hasn't been tested on real hardware yet. Early test builds are on the [Releases page](https://github.com/esoheil-afk/framewraith/releases). Items marked *planned* below don't exist yet.

**Framewraith is a free Linux system for gaming and everyday use that feels familiar from the first minute.** Pick a Windows or Mac style desktop, install your games, and keep your privacy, without having to learn Linux first.

The name: **frame** as in frame rate, **wraith** as in a ghost. Fast, and hard to track.

No ads, no account needed, and no paid version.

- **AMD, Intel and Nvidia in one download.** Swap your graphics card and the right driver is already there.
- **Looks the way you're used to.** Windows 11, Windows 10 or Mac style, and you can switch any time.
- **Ready for games.** Steam and Proton are built in, along with a frame rate and temperature overlay.
- **Helps with Windows programs.** Double-click an `.exe` and it offers the Linux version, or runs the program with Wine.
- **Privacy tools one click away.** Encrypted DNS, a free VPN, private browsers and a virus scanner.
- **Updates itself.** If an update breaks something, go back to the previous version.

## Why this one

There are good gaming systems and good privacy systems. This one brings both together for people who have never used Linux.

1. **One image for every modern graphics card.** Many gaming systems make you choose an AMD or Nvidia download. Here both drivers are inside, and the system uses the one that fits your card.
2. **Ask for a command in plain English.** Type `how` and say what you want to do. It works offline and never runs anything by itself.
3. **Honest about Windows programs.** If something has a good Linux version, you get that. If it needs real Windows, there are built-in virtual machines.
4. **Privacy without giving up speed.** You choose what to turn on. Your games aren't pushed through a slow network.
5. **Hard to break.** The core system is read-only and updated as a whole, so a half-finished update can't leave it broken.

```
$ how do I copy a file to another computer

  scp FILE USER@COMPUTER:/path/
  Copies FILE over an encrypted connection. Swap the two sides to download.
```

## What's inside

| Job | What you get |
|---|---|
| Games | Steam, Proton, Lutris, MangoHud overlay; Heroic for Epic and GOG games |
| Graphics | AMD, Intel and Nvidia drivers together |
| Windows programs | Bottles (Wine), an `.exe` helper, WinBoat for apps that need real Windows |
| Virtual machines | KVM with Virtual Machine Manager, UEFI and TPM, so Windows 11 can run in a window |
| Office | ONLYOFFICE or LibreOffice, both open Word, Excel and PowerPoint files |
| AI | Claude and ChatGPT desktop apps, set up in one click |
| Hardware and benchmarks | Mission Center, CPU-X, sensors, FurMark |
| Privacy | Privacy mode, Proton VPN, Tor Browser, Mullvad Browser, LibreWolf, Brave, KeePassXC, Signal, OnionShare |
| Security | ClamAV scanner, Kali Linux tools in a separate container |
| File transfer | `scp`, `ssh` and FileZilla |

The bigger apps aren't preinstalled. The welcome page installs the ones you pick, which keeps the system small.

### Familiar jobs, free tools

| On Windows you used | Here you use |
|---|---|
| Task Manager | **Mission Center** or System Monitor (Ctrl+Shift+Esc) |
| HWiNFO, HWMonitor | **Mission Center**, `sensors` |
| CPU-Z | **CPU-X** |
| MSI Afterburner overlay | **MangoHud** |
| Microsoft Office | **ONLYOFFICE** or **LibreOffice** |
| Epic Games Launcher, GOG Galaxy | **Heroic** |
| WinSCP | **FileZilla**, `scp` |
| Hyper-V, VMware Workstation | **Virtual Machine Manager** |
| Snipping Tool (Win+Shift+S) | **Spectacle** (Win+Shift+S) |
| Event Viewer | `journalctl` (ask `how`) |

## Privacy mode

Turn it on from the welcome page or with `ujust privacy on`. It:

- encrypts the lookups that show which sites you visit, using Quad9, which also blocks known malware sites
- uses a different made-up hardware address on each Wi-Fi network
- stops sending your PC's name to the router

It doesn't hide your IP address. For that, use the VPN or Tor Browser.

## Screenshots

| Windows 11 style | Windows 10 style | Mac style |
|---|---|---|
| ![Windows 11 style](docs/screenshots/windows.jpg) | ![Windows 10 style](docs/screenshots/classic.jpg) | ![Mac style](docs/screenshots/mac.jpg) |

These were taken in a test setup, not on an installed system.

## Quick start

1. **Download** the ISO from [framewraith.com/download](https://framewraith.com/download). It's one file.
2. **Check it** against the [checksum](https://dl.framewraith.com/framewraith.iso.sha256) if you want to be sure it arrived complete. The same ISO is on [Releases](https://github.com/esoheil-afk/framewraith/releases) in parts, as a backup.
3. **Put it on a USB stick** (16 GB or more) with [Fedora Media Writer](https://fedoraproject.org/workstation/download) or [Ventoy](https://www.ventoy.net). Or open the ISO in a virtual machine with UEFI, 4 cores, 12 GB of RAM and an 80 GB disk.
4. **Start the PC from the stick** (usually F12, F11, F8 or Esc at power-on). You get a live desktop, so you can look around before installing.
5. **Install** from the icon on the desktop. With Secure Boot on, the first restart shows a blue screen: choose **Enroll MOK** and type `universalblue`.
6. The **welcome page** opens on the first login. Pick your desktop style and apps there.

**Keeping Windows next to it?** Back up first and save your BitLocker recovery key. A second drive is the safest place for Framewraith. *Dual boot hasn't been tested yet.*

## How updates work

- GitHub rebuilds the system every week with the newest kernel, drivers and security fixes.
- Your PC downloads the new version in the background and switches to it the next time you restart.
- The previous version stays on the disk. Pick it in the boot menu, or run `brh rollback`.
- *Planned:* a fresh installer ISO on the 1st of every month, on the Releases page.

## Compared with other systems

| | Windows 11 | Bazzite | Linux Kodachi | Framewraith |
|---|---|---|---|---|
| Made for | Everything | Gaming | Privacy | Gaming and privacy, for people new to Linux |
| AMD and Nvidia | Install the driver yourself | Separate downloads | Not its focus | One download |
| Desktop styles | One | KDE or GNOME | Its own | Windows 11, Windows 10 or Mac |
| Privacy tools | Few | Install them yourself | VPN and Tor for all traffic | Optional, one click each |
| Undo an update | Limited | Yes | No | Yes |

## Similar projects

These are all good. Pick the one that fits you:

| Project | Best at | Pick it when |
|---|---|---|
| [Bazzite](https://bazzite.gg) | Gaming on PCs and handhelds | You already know Linux, or you have a handheld. It's the base Framewraith is built on and does most of the hard work |
| [Zorin OS](https://zorin.com/os/) | A polished, Windows-like desktop | You mostly need a simple everyday PC |
| [Linux Kodachi](https://www.kodachi.cloud) | Staying anonymous | Privacy matters more to you than games |
| [Nobara](https://nobaraproject.org) | Fedora tuned for gaming | You want a traditional system you can change freely |

## What it can't do

- **Some online games.** Valorant, Fortnite, Call of Duty and Battlefield 6 block Linux. No Linux system can fix that. [Check your games here](https://areweanticheatyet.com).
- **Older Nvidia cards.** You need an RTX or GTX 16-series card or newer.
- **Windows-only drivers**, such as some RGB and fan control programs.

## Requirements

A 64-bit Intel or AMD PC with UEFI, 8 GB of RAM (16 GB for games) and 64 GB of disk space.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for what's coming and in which version.

## Help and credits

Found a problem or have an idea? [Open an issue](https://github.com/esoheil-afk/framewraith/issues).

Built on [Bazzite](https://bazzite.gg), [Universal Blue](https://universal-blue.org), [Fedora](https://fedoraproject.org) and [KDE Plasma](https://kde.org). Framewraith is an independent project and isn't connected to them, or to Microsoft, Apple, AMD or Nvidia.

From the same author: [Rescue USB](https://github.com/esoheil-afk/rescue-usb), a Linux stick that repairs Windows and Linux PCs.
