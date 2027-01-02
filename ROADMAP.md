# Roadmap

Updated on January 1, 2027. This is the short version. [The checklist](docs/next-build.md) has every open line, [every build](docs/builds.md) says what worked and what didn't, and the [test log](docs/test-log.md) has the results.

| Version | What it's about | When |
|---|---|---|
| 0.9.3 | A new side panel, This PC, games at full speed, and everything since 0.7.4 | **Public beta, from December 31** |
| 0.9.4 | A Security page in the Hub | Passed on January 1, on Sam's PCs |
| 0.9.5 | What Sam found while testing 0.9.3 and 0.9.4 | Built on January 1, Sam tests it |
| 0.9.6 | Undo a mistake, and what Sam found in 0.9.5 | Passed on January 2, on Sam's desktop |
| 0.9.7 | Backup and recovery | Built on January 2, Sam tests it |
| 0.9.8 | The last big gaps: a security score, a maintained antivirus, uninstalling apps, updates for every app | By January 15 |
| 0.9.9 | Stability: what days of testing find, and no terminal in the Hub | By January 20. What isn't ready then moves to after 1.0 |
| The last 0.9 number | Release candidate: only fixes, tested on real PCs with real games | January 21 to 31 |
| 1.0 | The first final version | **February 1, 2027** |
| 1.1 | Looks: start menu, taskbar, the area by the clock | After 1.0 |
| 1.2 | Windows apps, as easy as we can make them | After 1.1 |

The dates before February 1 are a plan, not a promise. What isn't ready in time moves to after 1.0. The date stays.

## January: getting to 1.0

Sam uses Framewraith on his own PC for the whole month, and what he misses goes on the list. What people need comes first, and looks wait for 1.1. Tests for memory leaks, heat and speed run with every version from now on.

**0.9.4**

- [x] **Security as its own place in the Hub** (Sam's idea): protection, antivirus, firewall, VPN, passwords and the security lab together, and not spread over other pages

**0.9.5**

- [x] The buttons on the Security page stay in place and show where you are (Sam's finding)
- [x] The Mac layout: a start menu that looks like a button, and one kind of window buttons
- [x] The ISO: a welcome window you can move, our own name in its terminal, and the Track power mode while it installs
- [x] The Go back question in our own look, and two code editors on the Apps page
- [x] Fortnite without commands: a window that checks the PC and sets what's missing, and Epic's launcher on the Games page

**0.9.6**

- [x] The lights (Sam's findings): OpenRGB installs like every other app, keeps your lights on after closing it and after a restart, never runs twice, and finds newer devices
- [x] Restart into the BIOS from the Hub, without a key to press in time (Sam's idea)
- [x] Epic's launcher installs with a progress bar, and can start with the PC (Sam's ideas)
- [x] The version in the startup menu on every start, and a Fortnite window you can make bigger (Sam's findings)
- [x] **Undo a mistake** (Sam's idea): your files are saved every hour by themselves, and you can bring back an older version with a right-click, like Time Machine on a Mac

**0.9.7: backup and recovery** (Sam's yes to this order on January 1)

- [ ] What Sam finds while testing 0.9.6 comes first
- [x] One Restore page for everything: a file, settings, or the version before
- [x] Restore points (Sam's idea): before an app is installed from the Hub or the store, before an update, and with a button
- [x] Put system settings back, one at a time, with a way to undo it
- [ ] Backup to a USB drive, tested for real, with a file brought back. Proton Drive for one more copy in the cloud, when its Linux app is out for everyone
- [x] The installer and the setup say that earlier versions of files are kept (Sam's decision: on for new installs)
- [x] The Updates page says when this PC updated by itself (Sam's idea)
- [x] Geekbench on the Apps page (Sam's wish)
- [x] ONLYOFFICE with the same window buttons as other apps, for new installs
- [ ] A page about backup and recovery on the website

**0.9.8: the last big gaps** (sorted again on January 2: what someone from Windows would miss comes first, looks and extras later)

- [ ] A security score on the Security page, from the independent tools OpenSCAP and Lynis, next to the same test on plain Fedora (Sam: 0.9.8 or 0.9.9)
- [ ] An antivirus app that's still maintained, in place of ClamTk
- [ ] An Installed apps page with Uninstall, and Uninstall in the start menu's right-click menu
- [ ] The Updates page covers every app, also the ones in a box like Claude (Sam's finding)
- [ ] A test for the promise that an update never changes a setting you picked
- [ ] No second password manager popping up, and why Fortnite's setup asks for your password
- [ ] A reminder for people without a backup

Only if there's time before January 15, and after 1.0 if not:

- [ ] Cloud storage as a group on the Apps page, for people who are used to OneDrive. Never installed by itself
- [ ] Show how far an app's download is, and how long an update took
- [ ] More apps: GIMP, Blender, DaVinci Resolve, Sniffnet, a copy app

**0.9.9: stability**

- [ ] Three days of writing down the memory of every program on Sam's desktop, to find leaks. The tool is ready
- [ ] A burn-in of the processor, graphics card and memory with OCCT
- [ ] Full memory, and many updates and ways back in a row, in a virtual machine on GitHub
- [ ] The same benchmarks for every version in one table, on the website too, with how old the PC is
- [ ] Sleep and wake, and Bluetooth, tried on real PCs (printing works, with a Brother on the network)
- [ ] Nothing in the Hub opens a terminal anymore

**After 1.0**

One topic for each version, in turns: one closes a gap to Windows, the next is for looks and nice extras (Sam's idea).

- [ ] 1.1: a start menu closer to Windows, the taskbar with Task manager on a right-click, the area by the clock, a Performance page, PDF Reader as the name of the PDF app, antivirus on the side panel, Firefox only once on it, what an update is for (security or features), and copy and paste with VMware
- [ ] 1.2: WinBoat with one click, ready-made Windows apps, Notepad++ first, and OneNote, Outlook and Canva in a window of their own
- [ ] Framewraith Shield, the website blocker, as a project of its own

**Before 1.0, outside the builds**

- [ ] "New to this? Start here" on the home page
- [ ] Prices next to each other on the website, and what free means: no license, no key, no subscription
- [ ] A way to write to Sam without a GitHub account
- [ ] One button that publishes a version, and everything keeps running without an AI helper

**Wanted: people with an Nvidia card**

The Nvidia driver is in every download, and nobody has tried it yet. Sam looks for someone with an Nvidia card and a spare drive until the middle of January. If nobody is found, he puts one in his own PC.

**Framewraith Shield,** the website blocker, comes after 1.0 (Sam's decision, January 2). It will be off until you turn it on.

**Being found:** DistroWatch and other places where people look for Linux systems.

## Works today, in 0.7.4

- [x] One download for AMD, Intel and Nvidia
- [x] Installs in 6 to 7 minutes in a virtual machine. 0.2 took an hour and a half
- [x] Windows 11 and Framewraith on one PC, each on its own drive, with one button to restart into Windows
- [x] The same with BitLocker already on in Windows: no recovery key needed, tested twice in a virtual machine on December 28
- [x] Installs and starts with Secure Boot on
- [x] Framewraith Hub: apps, updates, privacy, repair and About this PC in one place, with a search
- [x] Updates that show what's new first, and never restart by themselves
- [x] Firewall closed to other PCs, privacy mode, and Lockdown with one click
- [x] Every version is installed and tested by a machine before a person gets it
- [x] A daily check for serious known vulnerabilities, on the [Security page](https://framewraith.com/security)

## Now: the first real PC

Everything so far ran in virtual machines. This comes next, on Sam's AMD desktop with a Ryzen 9 3900X and a Radeon RX 580:

- [ ] A backup, and a clear look at which drive gets erased
- [ ] Start from a USB stick without installing: screen, sound, Wi-Fi, Bluetooth, sleep
- [ ] Install on a drive of its own, and Windows still starts
- [ ] Heat, and one real game

An Nvidia PC and other people's PCs come after that.

## 0.8: safety, speed and the installer

- [ ] Every weekly build is started and checked before PCs get it
- [ ] The newest security fixes, with a list of what they fix
- [ ] A faster start and less memory, measured before and after
- [ ] A faster install, and the right time left
- [ ] The right numbers everywhere, and plainer words about each drive in the installer
- Moved to 0.8.1: signed system images. Moved to the next version with a new installer: the Cancel button
- [ ] Whatever the first real PC shows

### Install times so far

Each one is a single install, with minutes and seconds for each part. The first four ran in a virtual machine. The last one is 0.7.4 on a real PC, from a USB stick (December 28). 0.2 took about an hour and a half.

| Part | 0.3, laptop | 0.4, laptop | 0.6, laptop | 0.7.4, AMD desktop in VMware | On the real AMD desktop |
|---|---|---|---|---|---|
| Preparing the disk | 0:12 | 0:10 | 0:11 | 0:08 | 0:20 |
| Copying the system, 13 GB in 240,000 files | 3:25 | 3:16 | 3:11 | 3:31 | 1:07 |
| Putting it together and setting up | 2:21 | 0:50 | 1:27 | 0:57 | 0:35 |
| Apps (6.5 GB) and finishing | 1:32 | 1:34 | 2:02 | 1:05 | 0:52 |
| **All of it** | **7:30** | **5:50** | **6:51** | **5:41** | **2:54** |

What comes next, one change at a time:

1. In 0.8, the apps are copied while the system is being set up. Built, and not measured in a real install yet. It could save up to a minute
2. Find out what holds the copy back: reading the ISO, or writing many small files
3. See what "Putting it together" does, and do some of it while the ISO is built
4. Only if that isn't enough: write a ready-made disk image in place of files. Likely the fastest, but the ISO gets a lot bigger

## 0.8.1: from the first day on a real desktop

- [ ] A taskbar on every monitor, and wallpapers for wide and tall ones
- [ ] Full speed while a game runs, and a Power setting in the Hub
- [ ] Screenshots like in Windows: drag a box, and it's copied and saved
- [ ] Holidays in the clock, Num Lock on after startup, plainer names

## 0.8.2: This PC, drives and easy commands

- [ ] This PC with all folders and drives on one page, and drive properties like in Windows ([design](docs/design/drives))
- [ ] Drives with the names people know from Windows, there after signing in
- [ ] `space` and other easy commands, and a list of what they are in Windows and Linux

## 0.9: looks and comfort

- [ ] Okular, the PDF app, is called PDF Reader, also in its print windows (Sam, December 30)
- [ ] Copy and paste with VMware, both ways, for text, pictures and files
- [ ] An Installed apps page with Uninstall
- [ ] Antivirus on the side panel and near the clock
- [ ] More useful apps in the Hub, for photos, video and sound
- [ ] A start menu organized like the one in Windows
- [ ] A calmer area near the clock
- [ ] Streaming services as web apps
- [ ] A Performance page in the task manager, and a side panel with round gauges

## 1.0: February 1, 2027

- [ ] The release candidate with its fixes, and nothing new
- [ ] Tested on at least one real AMD PC and one real Nvidia PC. If the Nvidia test doesn't happen in time, the website says so next to the download
- [ ] One full review: bugs, security, and anything that doesn't match these notes
- [ ] The website says plainly how much it was tested, and to try it in a virtual machine or on an older PC first
- [ ] Then a new download every month

# After 1.0

Ideas and larger projects. They have no date and no order yet.

## The website after 1.0

Sam's ideas from January 1, 2027. Nothing here is decided or built yet.

- **Words for a finished system.** Less "beta" and "on my own PC" on the front page. The tests and numbers stay, one click away
- **Reviews from real people,** with stars, and without names or email addresses. Only once enough people use it. The page has to say how reviews are picked, and the privacy page has to change with it
- **A place for feedback** that doesn't need a GitHub account
- **A shop** with stickers and mugs. Framewraith itself stays free
- **Invite people to help here** instead of starting over with a copy. The license asks everyone who gives out a changed version to share their code too

## Smaller things that are still open

- [ ] **A warning before an unknown program gets full rights** (Sam's idea, January 2, 2027). The password question is there already. New: when the program isn't part of Framewraith, the question says so in plain words, with its name and where it is, and that it could install something harmful or damage the system. Programs of the system live in `/usr`, which can't be changed while the PC runs, so that's how to tell them apart. Still to find out: the same for `sudo` in a terminal, and one that starts a known program to do its work. It can't say if a program is good or bad, and the page has to say that
- [ ] **A website blocker in the Hub** (Sam's idea): block ads, adult sites or any site you type in, for the whole PC. Off until you turn it on
- [ ] **A speed test in the Hub:** one button, about 5 minutes, plain results for the processor, graphics, memory and drive, saved to compare after an update. Built on free tests that exist
- [ ] **VMware Workstation and VirtualBox:** both need their own kernel drivers, built again for each new kernel and signed for Secure Boot, on a system whose core files are read-only. See if they can be built and signed with our image without upsetting anti-cheat checks. Until then the Welcome window says plainly that they aren't available
- [ ] **Email that feels like Outlook:** Thunderbird is on the Apps page (written, not seen yet). To do: a short guide for Gmail, Outlook.com and work accounts. Check how much of Exchange works (mail, calendar, contacts) before promising it
- [ ] **Fortnite and Easy Anti-Cheat for Linux v2:** Epic opened a Linux beta in December 2026 and accepts Universal Blue's signing key. Framewraith uses Bazzite's kernel unchanged, signed with that key, and [Epic's list](https://onlineservices.epicgames.com/news/introducing-easy-anti-cheat-linux-v2) names "derived distros" of Bazzite, so it should qualify. Epic asks distribution maintainers to get in touch: do that once it runs. A button that checks the PC is written. Still to do: play it on real hardware, and write the setup steps
- [ ] Runs itself: weekly system builds and a monthly ISO without anyone touching them. GitHub pauses scheduled builds after 60 days without a change to the project, so this needs a safeguard and an alert when a build fails
- [ ] **Browser page:** pick any of them in one place, with a line on what each is good for. Brave, LibreWolf, Mullvad Browser and Tor Browser are one-click installs today, next to Firefox. To add: Firefox with stricter privacy settings, and a way to set the default
- [ ] **Everyday tools from [Rescue USB](https://github.com/esoheil-afk/rescue-usb):**
  - Notepad Next, the free rebuild of Notepad++, as the default text editor
  - Meld (compare files), GHex, PuTTY and FSearch (instant file search, like Everything)
  - RustDesk and Remmina for remote help, Wireshark and mtr for networks
  - GParted, disk health, TestDisk and PhotoRec for drives and lost files

## Plan B for updates: they never depend on one person

Sam's plan from December 24. No rush, and **the stable system isn't touched while this is tested.** It starts once there's a version good enough for everyone.

Today every system update goes Fedora, Bazzite, our weekly build on GitHub, then the PC. If our build stops for good, updates stop. Plan B is the way around that:

- [ ] **A "Move to Bazzite" button** on the Updates page. After it, system updates come straight from Bazzite. Files, apps and accounts stay. The Welcome window, side panel and our other additions go
- [ ] **The PC notices by itself.** When no new Framewraith system came out for about 30 days, it says so and offers that button. The check is on the PC, so it works even if our GitHub is gone

How it gets tested:

1. A separate test project on GitHub, a copy of Framewraith with its own name and its own system. PCs with the real Framewraith never see it
2. Install that copy in a virtual machine
3. Break it on purpose, one way at a time: the build fails, the build is switched off, and the whole test project is gone
4. Check each time that the PC still starts, notices, and offers the button. To test the 30 days without waiting, set the limit to a day
5. Press the button, restart, and get a real update from Bazzite. Files and apps have to be there. Then move back
6. The same on a real PC. Only then does it go into a Framewraith beta, and into the stable version last

To look into later: updates straight from Bazzite for everyone, with our parts as a separate layer on top. It's a big change, and nobody would have tested our parts with each new Bazzite.

## After that: privacy dashboard

- [ ] **Stealth mode:** one click blocks everything but the VPN, connects it, turns on strict privacy mode and opens Tor Browser. It needs careful leak tests first. It can't promise "invisible"
- [ ] **Full copy of a PC:** clone the whole disk to a USB drive and bring it back, from the Rescue USB. Copying a disk while the system runs from it isn't safe. Backing up personal files is in 0.4
- [x] **Lockdown button** (written, not seen yet; the key is Ctrl + Shift + F12, because Windows takes Windows key + L for itself, even inside a virtual machine)**:** one click or a key combination cuts the network, clears the clipboard and locks the screen. A second choice also turns the PC off, so with disk encryption the files are out of reach. Nothing gets erased, and it can be undone. Idea from Kodachi's panic modes
- [ ] **Strict privacy mode:** site lookups go out encrypted or not at all. Stronger than today's "when possible", but hotel and airport Wi-Fi sign-in pages won't open, so it stays a separate choice
- [ ] One window for VPN, Tor, DNS and firewall status, inspired by Kodachi
- [ ] VPN kill switch
- [ ] **"Am I leaking?"** one click checks your IP address, DNS and browser, and explains the result in plain words
- [ ] **"What's on my Wi-Fi?"** a friendly network scanner built on Nmap: every device by name, with anything unusual pointed out
- [ ] Privacy score, with one fix at a time
- [ ] Ask before an app goes online for the first time, using OpenSnitch
- [ ] Clean hidden details (location, camera, author) from photos and files with a right click
- [ ] Quick lock: one shortcut cuts the network, locks the screen and clears the clipboard. It never deletes files
- [ ] A menu for the security lab, so its tools (Nmap, hashcat and others) open without typing. Also works from the USB stick, for checking a PC that runs Windows
- [ ] Choose which apps go through the VPN, so games stay fast

## After that as well: developer mode

One switch on the welcome page, off by default, for people who know Linux.

- [ ] Docker next to Podman, with a window to manage containers
- [ ] A local Kubernetes cluster in one click (kubelet included), to scale apps up and down and delete when done
- [ ] kubectl, k9s, helm, kubectx, stern, ansible and rclone, the same set as Rescue USB
- [ ] KVM virtual machines ready for labs, with networks between them
- [ ] Stops completely when switched off, so it never slows down games

## Later: moving from Windows

- [ ] **"Can I switch?"** a small Windows program to run before installing anything. It reads your games, programs and hardware, then says what works, what needs a different app and what won't run
- [ ] **Install from Windows without a USB stick,** next to Windows. Work with an existing open source project such as iGloo or hop, instead of starting over
- [ ] Copy files, bookmarks and wallpaper from a Windows drive
- [ ] Recognize hundreds of Windows installers and offer the right app (13 today)
- [ ] Turn a website into an app, for Microsoft 365, Teams and similar
- [ ] OneDrive and Google Drive in the file manager
- [ ] Friendly touches worth learning from Linux Mint: a welcome checklist, a simple update manager, one place for drivers, and sending files between PCs on the same network
- [ ] First week guide: short tips that show where the Windows things went
- [ ] **"Fix it" button** for sound, Wi-Fi, Bluetooth, display and slow games. It says what it will change, and can undo it
- [ ] Windows 11 virtual machine in one click
- [ ] Older Nvidia cards (GTX 10-series and earlier)

## Later: the gamer's control center

- [ ] One window for graphics card tuning, fans and lights, built on LACT, CoolerControl and OpenRGB
- [ ] **Screens on water coolers** (Sam's idea): your own picture or GIF, and live temperatures. For ASUS's Ryujin III there are Linux projects to build on. For the first Ryujin, the one Sam has, we'd have to find out how it works ourselves
- [ ] **A Lights page** (Sam's idea): a few big buttons for colors and effects, and one that saves them
- [ ] A switch for a sharper picture in games, like FidelityFX CAS in Shadow of the Tomb Raider (Sam, December 30: "There's more details right now than it was before"). vkBasalt can do it for games without that setting, and it's already in the system. On the Tweaks page of the Hub, off at first (Sam), with a line in Help. Picked per game if that's possible: twice sharpened looks bad, and some anti-cheat may not like it. Measure what it costs
- [ ] A label on each game: runs, needs a tweak, or blocked by anti-cheat, using ProtonDB and Are We Anti-Cheat Yet
- [ ] Game mode: pauses updates and background work while you play
- [ ] Benchmark before and after a change, with the results saved side by side
- [ ] Swap an AMD card for an Nvidia one, or back, tested on real PCs

## 1.0 and later

- [ ] **Make it yours, a build of its own** (Sam's idea, December 28): theme packs, icons, smaller icons, side panels you can change, a gamer tag, and icons in groups on the desktop. The list is in `docs/next-build.md`

- [ ] **Hardware monitor with an HWiNFO-style layout**, written from scratch on top of Linux's own sensor drivers. Every sensor in one list, with minimum, maximum and logging.
- [ ] More of the small Windows tools people miss, rebuilt as native apps
- [ ] **A manager for Linux PCs, as its own project:** the parts people use in Active Directory (accounts, groups, group policy, one web page to run it) for any Linux distribution, installed as a normal package. Built on what exists, such as Samba and FreeIPA, instead of a new login protocol
- [ ] **Join a Windows domain** and follow its group policies, using Samba and SSSD
- [ ] **A light edition for older PCs** (Sam's idea, not decided): the web, email, video and documents, not games. Check first: starting without UEFI, memory use, and older graphics cards
- [ ] **A small-office server edition** that hosts the domain itself, using Samba

## Ideas we learned from

We build on other people's work and say so. Licenses get checked before any code is reused.

| Project | What it does well |
|---|---|
| [Linux Kodachi](https://www.kodachi.cloud) | Live status on the desktop, one place for privacy tools |
| [Zorin OS](https://zorin.com/os/) | Suggesting the right app when you open a Windows installer |
| [iGloo](https://github.com/gillesduif/igloo), [hop](https://github.com/Arjun-Ingole/hop) | Installing Linux from inside Windows, without a USB stick |
| [Operese](https://codeberg.org/faketri/operese) | Moving files, settings and programs from Windows |
| [LACT](https://github.com/ilya-zlobintsev/LACT) | Graphics card tuning for AMD, Nvidia and Intel |

Something missing? [Tell us what keeps you on Windows](https://github.com/esoheil-afk/framewraith/issues).

## Ideas from people

- **Video creators.** Someone asked for a version for content creators and video editors. First step, done for the next test build: Kdenlive in the Welcome window, next to OBS. Then see if people use it. A separate version only makes sense if that isn't enough.
