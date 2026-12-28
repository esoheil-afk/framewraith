<img src="docs/logo.svg" alt="Framewraith logo" width="96">

# Framewraith: a gaming Linux desktop for people leaving Windows

[![Build image](https://github.com/esoheil-afk/framewraith/actions/workflows/build.yml/badge.svg)](https://github.com/esoheil-afk/framewraith/actions/workflows/build.yml)
[![License: Apache 2.0](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)
[![Latest build](https://img.shields.io/github/v/release/esoheil-afk/framewraith?include_prereleases&label=beta)](https://github.com/esoheil-afk/framewraith/releases)

![The Framewraith 0.7.4 desktop, with a silver car under the Framewraith name and the live info panel](site/img/windows-074.webp)

<sub>A real screenshot of version 0.7.4, running in VMware.</sub>

> **Under development.** The final version is planned for **February 1, 2027**. The current version is a **beta, for testing only**, and isn't finished. Items marked *planned* below don't exist yet.

**Framewraith is a free Linux system for gaming and everyday use that feels familiar from the first minute.** Pick a Windows or Mac style desktop, install your games, and keep your privacy, without having to learn Linux first.

The name: **frame** as in frame rate, **wraith** as in a ghost. Fast, and hard to track.

No ads, no bloatware, no online account, and no paid version. You sign in with a name and password that stay on your PC.

**Also by Sam:** [Rescue USB](https://github.com/esoheil-afk/rescue-usb), a free stick that scans and repairs PCs that won't start.

- **AMD, Intel and Nvidia drivers built in.** Swap your graphics card and the right driver is already there.
- **Looks the way you're used to.** Windows 11, Windows 10 or Mac style, and you can switch any time.
- **Ready for games.** Steam and Proton are built in, along with a frame rate and temperature overlay.
- **Helps with Windows programs.** Double-click an `.exe` and it offers the Linux version, or runs the program with Wine.
- **Privacy tools one click away.** Encrypted DNS, a free VPN, private browsers and a virus scanner.
- **No AI pushed on you.** No Copilot, no built-in assistant, and nothing nags you to try one.
- **Lockdown.** One click, or Ctrl + Shift + F12, cuts the network, clears the clipboard and locks the screen. It never deletes your files.
- **Updates itself.** If an update breaks something, click Go back. Your PC then waits for a newer version.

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
| Hardware and benchmarks | Mission Center, CPU-X, sensors, FurMark |
| Privacy | Privacy mode, Proton VPN, Tor Browser, Mullvad Browser, LibreWolf, Brave, KeePassXC, Signal, OnionShare |
| Security | A firewall closed to other PCs on your network, Lockdown, ClamAV scanner, Kali Linux tools in a separate container |
| Passwords | Bitwarden, Proton Pass, KeePassXC or 1Password |
| Backup | Pika Backup, to a USB drive |
| File transfer | `scp`, `ssh` and FileZilla |

The bigger apps aren't preinstalled. Framewraith Hub installs the ones you pick, which keeps the system small.

### Familiar jobs, free tools

| On Windows you used | Here you use |
|---|---|
| Task Manager | **Mission Center** or System Monitor (Ctrl+Shift+Esc) |
| HWiNFO, HWMonitor | **Mission Center**, `sensors` |
| CPU-Z | **CPU-X** |
| CrystalDiskInfo, CrystalDiskMark | The drive health page, **KDiskMark** |
| MSI Afterburner overlay | **MangoHud** |
| Microsoft Office | **ONLYOFFICE** or **LibreOffice** |
| Epic Games Launcher, GOG Galaxy | **Heroic** |
| WinSCP | **FileZilla**, `scp` |
| Hyper-V, VMware Workstation | **Virtual Machine Manager** |
| Snipping Tool (Win+Shift+S) | **Spectacle** (Win+Shift+S) |
| Event Viewer | `journalctl` (ask `how`) |

## No AI unless you ask for it

Windows 11 comes with Copilot, and AI tools are built into apps like Notepad and Paint. Framewraith has no Copilot. It doesn't come with any AI assistant, and it won't suggest one. The `how` command isn't AI either: it's a plain list of commands that works offline.

If you do want one, it's your choice to install it:

```
ujust install-claude
ujust install-chatgpt
```

Both are in Framewraith Hub too, switched off until you pick them. Firefox's own AI features are turned off from the start.

## Privacy mode

Turn it on in Framewraith Hub or with `ujust privacy on`. It:

- encrypts the lookups that show which sites you visit, using Quad9, which also blocks known malware sites
- uses a different made-up hardware address on each Wi-Fi network
- stops sending your PC's name to the router

It doesn't hide your IP address. For that, use the VPN or Tor Browser.

## Screenshots

### The desktop

| Windows 11 style | Windows 10 style |
|---|---|
| ![Windows 11 style](site/img/windows-074.webp) | ![Windows 10 style](site/img/classic-074.webp) |

| Mac style | World map wallpaper |
|---|---|
| ![Mac style](site/img/mac-074.webp) | ![World map wallpaper](site/img/map-074.webp) |

### Framewraith Hub

| Welcome | Updates |
|---|---|
| ![Welcome](site/img/hub074-welcome.webp) | ![Updates](site/img/hub074-updates.webp) |

| Apps | Privacy & Security |
|---|---|
| ![Apps](site/img/hub074-apps.webp) | ![Privacy & Security](site/img/hub074-privacy.webp) |

| About this PC | Your PC |
|---|---|
| ![About this PC](site/img/hub074-about.webp) | ![Your PC](site/img/hub074-pc.webp) |

| Streaming | Repair |
|---|---|
| ![Streaming](site/img/hub074-streaming.webp) | ![Repair](site/img/hub074-repair.webp) |

### The startup menu

<img src="site/img/startup-074.webp" alt="Startup menu with the Framewraith logo, the version before, and Windows" width="520">

Sam took these on December 27, 2026, on an installed system in VMware. They're the same pictures as on [framewraith.com](https://framewraith.com).

**New in the 0.7.4 beta:** [keep Windows on its own drive](https://framewraith.com/dual-boot) and switch with one click, Framewraith Hub in its new look, and updates that show what's new and wait for you.

## Status

| | |
|---|---|
| Final version | Planned for February 1, 2027 |
| Current version | Beta, for testing only. Don't put it on a PC you rely on |
| Beta files | [Releases](https://github.com/esoheil-afk/framewraith/releases) |

### Try the beta without changing your PC

Run it in a virtual machine on Windows. Your files and your Windows stay as they are, and you delete it when you're done.

VMware Workstation Pro does this, and **it's free now**. It used to need a paid license, until [Broadcom made it free](https://techdocs.broadcom.com/us/en/vmware-cis/desktop-hypervisors/workstation-pro/26H2/release-notes/vmware-workstation-pro-26h2-release-notes.html) for personal, school and business use, with no license key. **[Download it from Broadcom](https://support.broadcom.com/group/ecx/productdownloads?subfamily=VMware%20Workstation%20Pro&freeDownloads=true)** (needs a free Broadcom account).

Two ways to set it up:

1. **[Use the ready folder](https://framewraith.com/download#easy):** unzip it, put the ISO in it, double-click `Framewraith.vmx`. The same settings ran version 0.4 on the owner's laptop. [Say so](https://github.com/esoheil-afk/framewraith/issues) if it gives you an error. [This script](https://github.com/esoheil-afk/framewraith/blob/next/tools/make-vmware-folder.sh) makes it, so you can see what's in it.
2. **[Set it up yourself](https://framewraith.com/download#manual),** page by page.

Want Windows 11 and Framewraith together? There's [a folder with two drives](https://framewraith.com/dual-boot#practice), with the steps in pictures.

VirtualBox isn't tested. If you try it, build the virtual machine yourself and turn EFI on.

The checksums for all files are [on the same page](https://framewraith.com/download).

The settings are the same either way: Custom; Linux, Fedora 64-bit; UEFI with Secure Boot off; 4 processors with 1 core each; 12 GB (12288 MB) of memory; NAT networking; an 80 GB NVMe disk stored as a single file; side channel mitigations off; and 3D acceleration off, because a Linux driver bug makes it slow. It shows the desktop and the apps, not how games perform, because it can't use your real graphics card.

**A blue screen called "Perform MOK management"** after installing is normal. In a virtual machine, press Enter on **Continue boot**. On a PC with Secure Boot on, [follow these steps](https://framewraith.com/download#blue).

**Like it?** When the final version is out, a second drive lets you keep Windows and use both.

## How updates work

- GitHub rebuilds the system every week with the newest kernel, drivers and security fixes.
- Your PC downloads the new version in the background and switches to it the next time you restart.
- The previous version stays on the disk. Pick it in the boot menu, or run `brh rollback`.
- *Planned:* after the final version, a fresh installer ISO on the 1st of every month.

## Compared with other systems

| | Windows 11 | Bazzite | Linux Kodachi | Framewraith |
|---|---|---|---|---|
| Made for | Everything | Gaming | Privacy | Gaming and privacy, for people new to Linux |
| AMD and Nvidia | Install the driver yourself | Separate downloads | Not its focus | One download |
| Desktop styles | One | KDE or GNOME | Its own | Windows 11, Windows 10 or Mac |
| Privacy tools | Few | Install them yourself | VPN and Tor for all traffic | Optional, one click each |
| Undo an update | Limited | Yes | Yes, [since version 10](https://github.com/WMAL/kodachios) | Yes |

## Similar projects

These are all good. Pick the one that fits you:

| Project | Best at | Pick it when |
|---|---|---|
| [Bazzite](https://bazzite.gg) | Gaming on PCs and handhelds | You already know Linux, or you have a handheld. It's the base Framewraith is built on and does most of the hard work |
| [Zorin OS](https://zorin.com/os/) | A polished, Windows-like desktop | You mostly need a simple everyday PC |
| [Linux Kodachi](https://www.kodachi.cloud) | Staying anonymous | Privacy matters more to you than games |
| [Nobara](https://nobaraproject.org) | Fedora tuned for gaming | You want a traditional system you can change freely |

## What it can't do

- **Some online games.** Valorant, Call of Duty and Battlefield 6 block Linux. No Linux system can fix that. Fortnite [opened a Linux beta](https://www.omgubuntu.co.uk/2026/12/fortnite-for-linux-is-now-in-beta) in December 2026, not tested on Framewraith yet. [Check your games here](https://areweanticheatyet.com).
- **Older Nvidia cards.** You need an RTX or GTX 16-series card or newer.
- **Windows-only drivers**, such as some RGB and fan control programs.

## Requirements

A 64-bit Intel or AMD PC with UEFI, 8 GB of RAM (16 GB for games) and 64 GB of disk space.

## Who makes this

I'm Sam. I've worked in IT infrastructure since 2003, mostly servers, storage and virtualization, and I started Framewraith because I want people to have a real way off Windows.

I decide what goes in, how it looks and what gets released. That's my own car on the wallpaper, too.

I didn't reinvent the hard parts. The kernel, drivers and desktop come from Bazzite, Fedora and KDE, built and tested by people over many years. Framewraith is the layer on top: the desktop styles, the switching help, the privacy tools and the setup. I use AI tools to help write that layer, and [this is how](CONTRIBUTING.md#using-ai). The aurora, map, arcade and city pictures were made with ChatGPT. The car in them is my own, from my own photo.

All of it is public, and nothing gets called final until I've run it on real hardware.

How a version gets planned, built and tested, and what isn't covered yet, is in [How Framewraith gets made and checked](docs/quality.md).

The code is free to use under the [Apache License 2.0](LICENSE). The name and logo have [their own page](TRADEMARKS.md).

## Have an idea, or found a problem?

**[Tell me here](https://github.com/esoheil-afk/framewraith/issues/new/choose).** Ask for a feature, ask to remove one, or report something that broke. I can't test every PC and every game myself, so this is how it gets better. You need a free GitHub account, but you don't need to know Linux or write code.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for what's coming and in which version.

## Help and credits

Found a problem or have an idea? [Open an issue](https://github.com/esoheil-afk/framewraith/issues).

Built on [Bazzite](https://bazzite.gg), [Universal Blue](https://universal-blue.org), [Fedora](https://fedoraproject.org) and [KDE Plasma](https://kde.org). Framewraith is an independent project and isn't connected to them, or to Microsoft, Apple, AMD or Nvidia.

From the same author: [Rescue USB](https://github.com/esoheil-afk/rescue-usb), a Linux stick that repairs Windows and Linux PCs.
