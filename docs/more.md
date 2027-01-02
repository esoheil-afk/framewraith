# More about Framewraith

The longer parts of the front page: every tool, all the settings for VMware, and how Framewraith compares. [Back to the front page](../README.md).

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

## Try the beta without changing your PC

Run it in a virtual machine on Windows. Your files and your Windows stay as they are, and you delete it when you're done.

VMware Workstation Pro does this, and **it's free now**. It used to need a paid license, until [Broadcom made it free](https://techdocs.broadcom.com/us/en/vmware-cis/desktop-hypervisors/workstation-pro/26H2/release-notes/vmware-workstation-pro-26h2-release-notes.html) for personal, school and business use, with no license key. **[Download it from Broadcom](https://support.broadcom.com/group/ecx/productdownloads?subfamily=VMware%20Workstation%20Pro&freeDownloads=true)** (needs a free Broadcom account).

Two ways to set it up:

1. **[Use the ready folder](https://framewraith.com/download#easy):** unzip it, put the ISO in it, double-click `Framewraith.vmx`. The same settings ran version 0.4 on Sam's laptop. [Say so](https://github.com/esoheil-afk/framewraith/issues) if it gives you an error. [This script](https://github.com/esoheil-afk/framewraith/blob/next/tools/make-vmware-folder.sh) makes it, so you can see what's in it.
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

## Screenshots

### The desktop

| Windows 11 style | Windows 10 style |
|---|---|
| ![Windows 11 style](../site/img/windows-095.webp) | ![Windows 10 style](../site/img/classic-095.webp) |

| Mac style | World map wallpaper |
|---|---|
| ![Mac style](../site/img/mac-095.webp) | ![World map wallpaper](../site/img/map-095.webp) |

And the clean desktop, without the side panel:

![Clean desktop, with the Appearance page open](../site/img/clean-095.webp)

### Framewraith Hub

| Welcome | Updates |
|---|---|
| ![Welcome](../site/img/hub074-welcome.webp) | ![Updates](../site/img/hub095-updates.webp) |

| Apps | Security |
|---|---|
| ![Apps](../site/img/hub095-apps-media.webp) | ![Security](../site/img/hub095-security.webp) |

| About this PC | Your PC |
|---|---|
| ![About this PC](../site/img/hub095-about.webp) | ![Your PC](../site/img/hub095-pc.webp) |

| Games | Streaming |
|---|---|
| ![Games](../site/img/hub095-games.webp) | ![Streaming](../site/img/hub095-streaming.webp) |

| Repair |
|---|
| ![Repair](../site/img/hub095-repair.webp) |

### The startup menu

<img src="../site/img/startup-074.webp" alt="Startup menu with the Framewraith logo, the version before, and Windows" width="520">

Sam took these on his own PC on January 1, 2027, with the test version 0.9.5. Some things in them come with the next beta. The welcome page and the startup menu are older, from 0.7.4 in VMware. They're the same pictures as on [framewraith.com](https://framewraith.com).

**New in the 0.9.3 beta:** a This PC window with all your drives, full speed by itself while a game runs, a Power button by the clock, a new side panel, and Word, Excel and PowerPoint files that open. [Everything that changed](https://framewraith.com/history).
