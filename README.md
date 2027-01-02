<div align="center">

<a href="https://framewraith.com"><img src="docs/banner.webp" alt="Familiar desktop. Your rules. A silver car with a green light running through its headlights" width="100%"></a>

# <img src="docs/logo.svg" alt="" width="34"> Framewraith

**A free, open source gaming desktop for people leaving Windows.**<br>
It looks the way you're used to, runs many Windows games through Steam, and needs no online account.

[![Build image](https://github.com/esoheil-afk/framewraith/actions/workflows/build.yml/badge.svg)](https://github.com/esoheil-afk/framewraith/actions/workflows/build.yml)
[![Latest build](https://img.shields.io/github/v/release/esoheil-afk/framewraith?include_prereleases&label=beta)](https://github.com/esoheil-afk/framewraith/releases)
[![License: GPL 3.0 or later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue)](LICENSE)

[Website](https://framewraith.com) · [Try the beta](https://framewraith.com/download) · [Roadmap](ROADMAP.md) · [Ask a question](https://github.com/esoheil-afk/framewraith/issues/new/choose)

</div>

> [!IMPORTANT]
> **Under development.** The final version is planned for **February 1, 2027**. The current version is a **beta, for testing only**. Don't put it on a PC you rely on.

## Start here

| What you want | Where to go |
|---|---|
| **Try it without changing your PC** | [Run it in a window on Windows](https://framewraith.com/download#easy). VMware Workstation Pro does this, and it's free |
| **Keep Windows and add Framewraith** | [Windows on one drive, Framewraith on another](https://framewraith.com/dual-boot). Works on [my real desktop](https://framewraith.com/real-pc). That's one PC, so back up first |
| **Watch it start and run** | [28 seconds, filmed on my own PC](https://framewraith.com/see-it-run) |
| **See a game running on it** | [Tomb Raider and DOOM](https://framewraith.com/gaming), on my older card |
| **Bring your files and games** | [What works with Windows drives](docs/windows-drives.md), and what doesn't |
| **Use it for more than games** | [Work and school](https://framewraith.com/work), or [virtual machines and other tools](https://framewraith.com/power) |
| **Find out if your apps work** | [Look them up](https://framewraith.com/apps), and [check your games](https://areweanticheatyet.com) |
| **Know what's wrong with it first** | [Known problems in the beta](https://framewraith.com/download#known) |

**It needs** a 64-bit Intel or AMD PC with UEFI, 8 GB of memory (16 GB for games) and 64 GB of disk space.

## Pick the desktop you already know

| Windows 11 style | Windows 10 style | Mac style |
|---|---|---|
| ![Windows 11 style](site/img/windows-095.webp) | ![Windows 10 style](site/img/classic-095.webp) | ![Mac style](site/img/mac-095.webp) |

<div align="center"><sub>Real screenshots from my own PC, January 1, 2027, with the test version 0.9.5. Switch any time, your files and apps stay put.</sub></div>

## Check it yourself

This is a beta from one person, so you shouldn't have to take my word for it.

| | |
|---|---|
| [Test log](docs/test-log.md) | What worked and what didn't, with times |
| [Every build](docs/builds.md) | Also the ones that failed, and why |
| [Security](https://framewraith.com/security) | Serious known vulnerabilities, checked every morning |
| [How it gets made and checked](docs/quality.md) | Who does what, and what isn't covered yet |

## What you get

- **AMD, Intel and Nvidia drivers in one download.** Swap your graphics card and the right driver is already there.
- **Ready for games.** Steam and Proton are built in, with a frame rate and temperature overlay.
- **Help with Windows programs.** Double-click an `.exe` and it offers the Linux version, or runs the program with Wine.
- **One window for everything.** Framewraith Hub installs apps, updates and repairs the system, with no commands.
- **Privacy tools one click away.** Encrypted DNS, a free VPN, private browsers and a virus scanner.
- **Updates you can undo.** The version before stays on your disk, one restart away.
- **No ads, no bloatware, and no AI unless you add it.** You sign in with a name and password that stay on your PC.

| Framewraith Hub | Updates |
|---|---|
| ![Framewraith Hub, the Apps page](site/img/hub095-apps-media.webp) | ![The Updates page](site/img/hub095-updates.webp) |

**[More details](docs/more.md):** every tool inside, the settings for VMware, how it compares with Bazzite, Zorin OS, Nobara and Kodachi, and all the screenshots.

## What it can't do

- **Some online games.** Valorant, Call of Duty and Battlefield 6 block Linux. No Linux system can fix that. Fortnite [opened a Linux beta](https://www.omgubuntu.co.uk/2026/12/fortnite-for-linux-is-now-in-beta) in December 2026, not tested on Framewraith yet. [Check your games here](https://areweanticheatyet.com).
- **Older Nvidia cards.** You need an RTX or GTX 16-series card or newer.
- **Windows-only drivers**, such as some RGB and fan control programs.

## Who makes this

I'm Sam. I've worked in IT infrastructure since 2003, mostly servers, storage and virtualization, and I started Framewraith because I want people to have a real way off Windows.

I decide what goes in, how it looks and what gets released. That's my own car on the wallpaper, too.

I didn't reinvent the hard parts. The kernel, drivers and desktop come from Bazzite, Fedora and KDE, built and tested by people over many years. Framewraith is the layer on top: the desktop styles, the switching help, the privacy tools and the setup. I use AI tools to help write that layer, and [this is how](CONTRIBUTING.md#using-ai). The aurora, map, arcade and city pictures were made with ChatGPT. The car in them is my own, from my own photo.

All of it is public, and nothing gets called final until I've run it on real hardware.

The code is under the [GNU GPL 3.0 or later](LICENSE). Use it and change it. If you give out your own version, share its code under the same terms. Up to 0.9.6 it was Apache 2.0. The name and logo have [their own page](TRADEMARKS.md).

## Have an idea, or found a problem?

**[Tell me here](https://github.com/esoheil-afk/framewraith/issues/new/choose).** Ask for a feature or report something that broke. You don't need to know Linux or write code.

## Credits

Built on [Bazzite](https://bazzite.gg), [Universal Blue](https://universal-blue.org), [Fedora](https://fedoraproject.org) and [KDE Plasma](https://kde.org). Framewraith is an independent project and isn't connected to them, or to Microsoft, Apple, AMD or Nvidia.

The name: **frame** as in frame rate, **wraith** as in a ghost. Fast, and hard to track.

Also by Sam: [Rescue USB](https://github.com/esoheil-afk/rescue-usb), a free Linux stick that scans and repairs PCs that won't start.
