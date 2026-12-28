# Roadmap

Version numbers go up with every test build, so the steps below don't have numbers until they're built. [Every build](docs/builds.md) lists the ones we made.

## Done in 0.2: the foundation

- [x] AMD, Intel and Nvidia drivers in one image
- [x] Windows 11, Windows 10 and Mac desktop styles
- [x] Own wallpaper, start menu logo and accent color
- [x] Privacy mode, VPN, private browsers, virus scanner
- [x] `how`: ask for a command in plain English
- [x] KVM virtual machines
- [ ] Install, update and roll back in a virtual machine
- [ ] Install next to Windows 11 on a real AMD PC
- [ ] Test on a real Nvidia PC

## Now, 0.4: fast install and a new look

People pick one on the welcome page and can switch at any time.

**It doesn't go up for download until all of this is true,** in VMware on the same laptop that needed about an hour and a half for 0.2:

- [x] Installs in 15 minutes or less (about 12 with 0.2.2)
- [ ] First start reaches the login screen in 3 minutes or less, without restarting itself
- [ ] Never more than 10 seconds of a screen that says nothing
- [ ] No Bazzite logo or name where people would think they installed the wrong thing (the credits stay)
- [ ] Installed and used by the owner, not only by the automatic test

### Before the next test ISO

From the owner's test of 0.2.2 on December 23:

- [x] **One clear time left:** "Step 1 of 4" and the time left for the whole install (written and replayed with the times of a real install, not seen on a PC yet). The bar said 6% while the text under it said 1.3 of 13 GB, which is 10%
- [x] **A details box worth opening:** every step with a check mark and how long it took, plus the copy speed (same)
- [x] **The right clock:** the live desktop and installer run on universal time, 5 hours ahead in New York. Now the desktop follows the time zone the installer finds, and the first window has a list for people who only look around (written, not seen yet)
- [x] **A clear finish:** "Done in 14 minutes. Restart when you're ready" (written, not seen on a PC yet)
- [x] **A message on the black "Booting" screen** of an installed system (written, not seen yet)
- [x] **A progress bar while it starts:** green, on the logo screen, with "Starting Framewraith". The black screen before it can't show a moving bar: that part of the startup menu isn't in Fedora's signed file. It gets the message, and a smaller startup file to get through it sooner (written, not seen yet)
- [x] Dark installer bar, so the logo stands out. The first two tries had no effect on the installer version we ship (rewritten, not seen yet)
- [x] "No Copilot" slide, and a clearer one about no online account (written, not seen yet)
- [x] Own icon for the Welcome window on the taskbar (written, not seen yet)
- [x] Fedora's install counter and Firefox's usage reports off (written, not seen yet)

### Everything in it

- [ ] **A first start that explains itself,** from the [first real test](docs/test-log.md)
  - Own loading screen with our logo, a progress bar and a line such as "Starting Framewraith. This can take a few minutes"
  - No silent black screen. After "Booting Framewraith" an installed system shows nothing for a minute or more in a virtual machine. The ISO says "Loading" there now. Installed systems need it too
  - The start menu stays up for 10 seconds, with our colors and plain names such as "Start Framewraith"
  - From the ISO, one window comes first: **Install Framewraith** or **Try it first**, with a clear "not installed yet" note
  - The welcome page and announcements only open after Framewraith is installed
  - Our name in place of Bazzite's in the welcome page, while the credits stay
  - No blank icons on the desktop or taskbar
- [ ] **A faster install,** the top priority. Copying the system took more than 30 minutes in a virtual machine on the first try
  - Time every step on a virtual machine and on a real PC, and write the results in the test log
  - Try putting the system on the ISO ready to copy, instead of unpacking and filing 258 layers one by one. A [Bazzite prototype](https://github.com/ublue-os/bazzite/issues/6460) does this. Its ISO is bigger: 12.58 GiB instead of 8.61 GiB
  - Watch a [change in bootc](https://github.com/bootc-dev/bootc/pull/2763) that stops forcing some files to disk one by one during installs
  - Stop the desktop from using the processor while the install runs
- [ ] **An install screen people can trust**
  - A real progress bar from the number of layers finished: "Copying Framewraith to your disk. Part 88 of 258. About 16 minutes left"
  - A "Show details" box with live messages, closed by default
  - Slides while people wait: what Framewraith is, where the name comes from, free with no accounts, what works and what doesn't, facts about Linux with sources
  - Our dark and green colors in place of the blue and purple, and "Version 0.4 (build 12242026)" on its own line
- [ ] **New logo:** an F shaped like a cross with a green light line through it, for the start menu, loading screen and installer. The ghost stays as the signature in system settings
- [x] **Clock:** seconds, 24-hour time, and dates as 12/24/2026 for people in the US (written, not seen yet)
- [ ] **Command Center:** high tech, with the feel of Kodachi, in our own design
  - Live panels down the right side of the wallpaper, in the headlight green
  - Same layout as the info panel on [Rescue USB](https://github.com/esoheil-afk/rescue-usb): dark see-through box, colored section titles with a line, usage bars. It replaces the plain text list on the live desktop
  - Processor details: model, code name, year, chip process, stepping, cores and threads, from a small list that works offline
  - Measured before it ships: a hard limit on memory and processor use, and nothing hidden behind it when a game runs
  - Network: public and local IP address, location, VPN and Tor status, DNS, hardware (MAC) address, speed
  - PC: processor, graphics card, memory, temperatures
  - A dock with the privacy and security tools, grouped by job. The Windows-style taskbar and start menu stay
  - One click hides the IP address and location, for people who stream or share their screen
  - Public IP and location need an outside lookup, so the welcome page asks first
  - Has to stay light: no effect on frame rates in games
- [ ] **Clean:** a plain wallpaper, taskbar and start menu, with nothing else, ready to customize
- [ ] Both work with the Windows 11, Windows 10 and Mac layouts
- [ ] **Privacy Tools** folder on the desktop
- [ ] **Better car wallpaper:** a clean badge in place of the blur, a much darker building without the orange trim, and the car moved left to make room for the panels
- [ ] A plain dark wallpaper without the car
- [ ] **No AI unless you ask for it**
  - Firefox's own AI features off from the start. People can turn them back on in its settings
  - Claude and ChatGPT: one command each, `ujust install-claude` and `ujust install-chatgpt`. Not installed, running or offered anywhere in the windows
  - An automatic check that stops a build if an AI app gets in by default, including from the systems we build on
- [ ] **Keep Windows too:** a welcome page section with one button that adds Windows to the startup menu, and a plain guide for a second drive or a shared one
- [ ] **Updates with one click,** like Windows Update: a window that shows what's new, an Update button, and a "go back to the last version" button. No commands. Until then, updates install in the background
- [ ] **"Get your Windows apps":** one icon on the desktop that opens the list in the Welcome window
  - Chat and meetings: Discord, Telegram, Zoom, Slack, Signal, with web versions of Teams and WhatsApp
  - Remote help: AnyDesk, TeamViewer and RustDesk
  - Google Chrome, Steam, Spotify and OBS
  - VLC and a 7-Zip style archive tool come preinstalled, so they are ready from the start
- [ ] **First install on real hardware,** next to Windows on a gaming laptop with an Nvidia card: graphics driver, Wi-Fi, sound, sleep, Steam, and one real game
- [ ] **Website: how to try Windows 11 and Framewraith together in VMware,** step by step with pictures. After the test has passed, with the first public version that has dual boot
- [x] **A ready VMware folder with two drives,** to try Windows 11 and Framewraith on one PC. Not tried by a person yet
- [ ] **Ready-made VMware settings file** for testers, so nobody has to go through the setup pages by hand. Written (`tools/make-vmware-folder.sh`), not opened in VMware yet. Goes on the beta page once it works
- [ ] A known issues list, and a plain answer to "why not just use Bazzite?"

## 0.5: harder to break, easy to undo (built December 24)

**The rule for this one: security can't cost you frames.** Nothing here may watch every file or run in the background while you play. Startup time, memory at rest and the frame rate of a real game get measured on 0.4 and again on 0.5, on the same PC. Anything that makes a difference you can notice is changed, turned into a choice, or left out.

Written and tested in parts. Not seen on a real system yet, unless it says so:

- [x] **Firewall made for home and gaming:** closed to the outside unless you open something, with easy choices for playing on your own network
- [x] New slides for Lockdown, privacy mode, backup and Help. Shorter text on all of them
- [x] Explain the blue Secure Boot screen on the installer's last page, before the restart: what to pick, and the password when Secure Boot is on
- [x] Welcome window: both rows on the Appearance page fit without scrolling
- [x] Side panel: a Heat line of its own for the processor and the graphics card, in all three styles. When there's no sensor it says why, like "hidden in a virtual machine", instead of leaving the line out
- [x] Updates easy to find: its own line in the Welcome window's list on the left. It opens the real Updates window, with progress bars and no terminal (that part is in the code, not tested yet)
- [x] Manage page: plain words, like "Remove added system packages" for "Shed system software layers"
- [x] Password managers on the Apps page (written, not seen yet): Bitwarden, KeePassXC and 1Password, one click each, and Proton Pass, which opens Proton's own page because its Flathub version isn't made by Proton. None is installed ahead of time
- [x] A progress bar on the card when an app installs, no terminal (written, not seen on a real system yet). Closing the window doesn't stop it, and a note says when it's done
- [x] Going back has to stick. Updates run by themselves in the background, so a PC that went back would get the same version again at a later restart. Hold updates after going back until there's a newer version than the one that was undone, and say so on the screen
- [x] Going back, in plain words: the button is under "Other Utilities" and says "Rollback". People from Windows look for "Go back to the version before". The Updates page has that button now
- [x] Drive health and drive speed on the Apps page (written, not seen yet). Health is KDE's own page, which also warns when a drive starts to fail. Speed is KDiskMark. To check on a real PC: a virtual machine hides the drive's health, and see how the Flathub version's numbers compare with CrystalDiskMark in Windows
- [x] Update all your apps with one button, at the top of the Apps page (written, not seen on a real system yet). Next, for the 0.7 Update window: a list of what's new, with version numbers, and updating one app at a time, like UniGetUI
- [x] Three more icons on the desktop: This PC, Documents and Settings (written, not seen yet). PCs that update get them too
- [x] Help: more answers, like a wrong time or time zone, printers, Bluetooth and a second screen
- [x] Side panel: plain names for the system's own programs, like "Desktop" for plasmashell

Left out on purpose: our own hardened kernel, because Easy Anti-Cheat only accepts kernels signed with a key Epic knows, and removing `sudo`, because the tools underneath need it.

## Next, 0.6: moved here from 0.5

These need more work, or a look on a real PC first. The same rule about speed counts here. [The checklist](docs/next-build.md) has everything on one page.

**0.6 got smaller on December 25,** so it can be tested the same day: the fixes from the 0.5 test, the pulsing logo and the black screen. Dual boot, copy and paste with VMware, the start menu, the drives page, the app review and the speed work moved to 0.7, which is the one for a real desktop. The exact list is in [the checklist](docs/next-build.md).

**Split again on the evening of December 25,** with Sam's yes: 0.7 is dual boot with Windows ([the guide](docs/dual-boot.md)), the firewall switch and the fixes from the 0.6 test. Everything else below that says 0.7 comes in 0.8 or later. [The checklist](docs/next-build.md) has both lists.

**Moved to 0.7** (agreed with Sam on December 25): the one Update window for everything, motherboard tools, getting files back, USB protection, "Scan this drive?", the fix buttons, the music and video group, and German for our own parts. Their notes stay below until then. New for 0.7: a right-click menu on apps that reads more like the one in Windows, and a main page for Settings that looks like the one in Windows 11 (the rest of Settings stays as it is), and an on/off switch for the firewall, like Windows has. Also asked for on December 25: a side panel with round gauges like in a car, the IP address in the side panel as a choice, and a task manager closer to the one in Windows 11. Later, no version set: a calmer notification area near the clock, with quick switches.

- [ ] **First on the list: the pulsing starting screen.** One Framewraith logo that pulses, with the name and the green bar under it. No spinning circle and no second logo at the bottom. Sam picked this one from two previews. It was promised for 0.5 and didn't make it
- [ ] **The black screen before it:** the name in green and "Loading", drawn with plain characters. A moving logo isn't possible there. Why, and what comes after, is in [the checklist](docs/next-build.md)
- [ ] **A new look for Welcome,** starting with [the Your PC page](docs/design/your-pc.png), a search field and the new name Framewraith Hub. Every page is [designed](docs/design). The look and the name come in the next build together with the dual boot fixes, once Windows' encryption has passed its test. Search, the new Updates page and real numbers on Your PC are planned for the same build (Sam's wish, December 26), and move one later if they aren't solid in time
- [ ] **A page "About this PC",** like System > About in Windows 11: processor, graphics card, memory, storage, the PC's name and model, and what version of Framewraith it has. Also an entry of its own in the start menu (Sam, December 27). In 0.7.4
- [ ] **Network and Recycle Bin on the desktop,** next to This PC and Settings (Sam, December 27). In 0.7.4
- [ ] **Drivers: it should just work** (Sam, December 26), after dual boot and the new look: a check of Wi-Fi, Bluetooth, sound and graphics before installing, older Broadcom Wi-Fi, older Nvidia cards, a "Get drivers" page, Bluetooth mice, keyboards and headsets that work in both systems, and printing over Wi-Fi. Details are in [the checklist](docs/next-build.md)
- [ ] **Framewraith from the Rescue USB** (Sam, December 26): when a PC can't be saved, get the newest ISO, check it, and start our installer from the same stick. Plan in [the checklist](docs/next-build.md)
- [ ] **More testers** (Sam, December 26): a ten-minute test from the stick without installing, and a list of tested PCs
- [ ] **Windows apps in their own windows** (Sam, December 26), like VMware's Unity: make WinBoat one click, start it only when needed, and test it with Outlook and Acrobat. Later than 0.8. What we found is in [the checklist](docs/next-build.md)
- [ ] **A Cancel button in the installer** (Sam, December 26): it warns, stops, cleans the drive and goes back to the live desktop
- [ ] **A faster start on PCs with a TPM.** In VMware with a virtual TPM, the black loading screen of the ISO took more than 5 minutes on December 26. Find the cause and test it with another ISO. Details are in [the checklist](docs/next-build.md)
- [ ] **A startup menu for Framewraith and Windows 11,** in our style, tested in VMware before it goes on Sam's desktop. The parts are in [the checklist](docs/next-build.md)
- [ ] **Uninstall like in Windows:** on the app cards and on an "Installed apps" page
- [ ] **Close a gap in the naming check:** the build stops when a file name was used before, but the same version with a new date still gets through. It should stop when the version was used at all
- [ ] **Motherboard and gaming PC tools, asked for by Sam on December 24.** None of the makers' own programs runs here: Armoury Crate (ASUS), MSI Center, Gigabyte Control Center and ASRock's tools are made for Windows. A "Your motherboard" group in the Welcome window, one click each, nothing installed ahead of time, no terminal:
  - ASUS laptops: ROG Control Center (asusctl). Only show it on ASUS laptops. It isn't made for desktop motherboards
  - MSI laptops: look at MControlCenter. Check that it works with our kernel and Secure Boot before promising it
  - Desktop boards of any brand: OpenRGB for the lights (already on the Games page) and CoolerControl for fans and pumps
  - Bazzite has install recipes for asusctl, CoolerControl and OpenRGB. Use those, and test each one
  - Say on the cards that it depends on the board. Some fan chips, on many Gigabyte and newer MSI boards, need a driver that may not be in our kernel. Without it the fans don't show up, and the BIOS is the place to set them
  - OpenRGB's own notes say it once damaged the light controller on some MSI boards, and that they've guarded against it since. Read the current state before pointing MSI owners to it
  - Bazzite's CoolerControl recipe runs in the background all the time, with full access to the PC. That's how it controls fans, but our rule is that nothing slows a game down. So it's opt-in, the card says it, and it gets measured
  - Add rows for these programs to the website's app page, after testing
  - Needs real PCs: a virtual machine has no motherboard lights or fans
- [x] **The project watches itself** (Sam asked on December 25): a [Tracker](https://github.com/esoheil-afk/framewraith/issues/1), a morning check that everything we build on still exists under the same name, a rehearsal of the weekly build every Sunday, and a test sheet for each test ISO. How it fits together: [docs/quality.md](docs/quality.md)
- [ ] **The weekly build looks after itself.** Done on December 24: a small weekly job switches the build on again, so GitHub's 60 days start over (`stay-on.yml`, the same trick as Rescue USB). Still to do: watch it get past 60 days without a change, start and check each weekly system before PCs get it, and send Sam an alert when a build fails
- [ ] **The steps for moving to Bazzite by hand,** tested in a virtual machine and written down before the final version, because the website promises them
- [ ] **Get your files back:** automatic snapshots of your home folder, and a simple way to restore a deleted or damaged file. The games folder is left out, so snapshots stay small. They're on the same disk, so they don't replace a backup
- [ ] **USB protection:** a new keyboard or network adapter asks before it works, and nothing new works while the screen is locked. What's plugged in when you turn it on keeps working. Only does something at the moment you plug something in
- [ ] **"Scan this drive?"** a button when you plug in a USB drive. It scans when you say so. No always-on scanner, because that costs memory and slows down opening files
- [ ] **"How protected am I?" gets a fix button** next to each item
- [ ] **Quiet while you play:** snapshots, scans and updates wait until the game is closed
- [ ] A real screenshot next to the slides where it helps: the desktop styles, Command Center, the Welcome window, the Updates window
- [ ] A window you can move and minimize. It runs in Firefox and its theme hides the title bar, so turn on the normal KDE one. No close button: closing it halfway through would leave a PC that can't start
- [ ] Open the Welcome window to the left too, so people see the side panel change when they pick a style
- [ ] Open the installer to the left, so the side panel stays readable. On a screen too small for both, hide the panel until the install is done
- [ ] Start menu and the small notes over the taskbar icons (proposed): less see-through, so the window behind it doesn't mix with the text. The terminal stays the way it is
- [ ] Lockdown's question: a lock icon in our colors, in the window and on the taskbar
- [ ] Check on a real system: going back from the Updates window asks for the password in KDE's own window, and there's a clear message when there's no older version to go back to
- [ ] No terminal for the rest either: the privacy check, the Fortnite check, OpenRGB, WinBoat, the security lab, and the pages More apps, Streaming, Manage, Tweaks and Repair. Some of those ask questions or a password, so each needs its own look
- [ ] Copy and paste with VMware: files as well as text, and it has to survive suspending the virtual machine. Dragging files depends on VMware. If it can't be fixed, the beta page should say how to move a file
  - Known problem in VMware's own Linux tools with KDE on Wayland, reported by many people: [issue 792](https://github.com/vmware/open-vm-tools/issues/792). It isn't only us
  - The fix to try first is [ovt-wayland](https://github.com/goproslowyo/ovt-wayland), made for Bazzite and Fedora. The plan is in the checklist
- [x] **One Help, and it's ours** (Sam asked on December 25): KDE has its own Help Center in the start menu, full of KDE manuals. Hide it from the menu so "Help" always means our page, and keep it working when an app opens its own manual. "About KDE" stays as it is, because that's their credit
- [ ] **A start menu organized like Windows** (Sam asked on December 25): opens on a grid of pinned apps with search on top, an "All apps" list from A to Z in place of the groups like Development and Multimedia, and the user name and power button at the bottom. Windows 10 style gets its list on the left. Sam sees a preview first
  - KDE's own menu can't do all of it. Other people's Windows-style menus for KDE exist, but some broke after KDE updates, so whatever we use has to be tested in every build, with KDE's own menu as the way back
  - Choose the pinned apps ourselves. "All Framewraith Tools" is still pinned in 0.4, although it's hidden everywhere else
  - Leave Waydroid out of the first level of the menu
- [ ] **Go through every app that comes installed** (Sam asked on December 25): list them from a fresh 0.5, then decide for each one: keep, hide from the menu, or change its look or name
- [ ] Help: open it in a window of its own. Today it switches the open Welcome window to the Help page, which looks like nothing happened
- [ ] Copy the apps while the system is being put together (first step of "An even faster install", below)

- [ ] **Music and video studio, asked for by someone who makes music:** a "Making music and videos" group on the Apps page. All 17 programs on the list are made for Linux, so nothing needs Wine. Nothing comes installed. Not tested yet
  - Already there: Kdenlive and OBS Studio. To add, one click each: Blender, HandBrake, Audacity, Natron, Ardour, LMMS, Carla and qpwgraph
  - One button for the sound plugins: LSP, x42, Dragonfly Reverb, Surge XT, Dexed and Helm from Flathub. A Flathub music program only sees plugins from Flathub, so they have to come from the same place
  - Calf Studio Gear: found in Fedora's own packages, not on Flathub. Try it in a Distrobox together with Ardour, and see if that is the better home for the whole set
  - To check before it ships: every plugin loads in Ardour, LMMS and Carla, recording works, and the delay with a real audio interface is low enough
  - Say on the cards that Ardour's makers only support the version from their own site, and that Natron's last release is from 2022

- [ ] **Other languages, German first:** the installer already offers German with a German keyboard, and the KDE desktop comes with translations. Our own parts are English only: the Welcome window, Help, the side panel, the install slides, the desktop icons and our messages. To do: check a full German install, then make our texts translatable. Have a native speaker read them

- [ ] **Loose ends from December 24:** a way to get help without a GitHub account (needs a contact address from Sam), measure what a fresh PC sends out before the website claims anything, and check EA and Battle.net before listing them. A forum is undecided

## The way to 1.0

0.8 is safety, speed and the installer, 0.8.1 is everyday use, 0.9 is looks and comfort, and 0.9.1 is the release candidate, which only gets fixes. 1.0 is planned for February 1, 2027. What goes where is in [the checklist](docs/next-build.md).

## Then: ready for other people

- [ ] **One Update window for everything,** like Windows Update and winget together. The system and the apps already update by themselves in the background, but nobody can see it. The window shows the system and every app with its old and new version, has **Check now**, **Update all**, one-by-one updates and **Go back**, and says when it last ran. It looks first and asks before it downloads: "0.7.2 is available, you have 0.7.1", with what's new and the size (Sam, December 26). Apps installed another way get listed too, with a plain note when they can't be updated from here
- [ ] **VMware Workstation and VirtualBox:** both need their own kernel drivers, built again for each new kernel and signed for Secure Boot, on a system whose core files are read-only. See if they can be built and signed with our image without upsetting anti-cheat checks. Until then the Welcome window says plainly that they aren't available
- [ ] **Email that feels like Outlook:** Thunderbird is on the Apps page (written, not seen yet). To do: a short guide for Gmail, Outlook.com and work accounts. Check how much of Exchange works (mail, calendar, contacts) before promising it
- [x] **Music and video apps:** YouTube, YouTube Music and Amazon Music open in the browser, next to Spotify and VLC (written, not seen yet)
- [ ] **Fortnite and Easy Anti-Cheat for Linux v2:** Epic opened a Linux beta in December 2026 and accepts Universal Blue's signing key. Framewraith uses Bazzite's kernel unchanged, signed with that key, and [Epic's list](https://onlineservices.epicgames.com/news/introducing-easy-anti-cheat-linux-v2) names "derived distros" of Bazzite, so it should qualify. Epic asks distribution maintainers to get in touch: do that once it runs. A button that checks the PC is written. Still to do: play it on real hardware, and write the setup steps
- [x] **A Help page in the start menu,** in plain words (written, not seen yet): change how see-through the terminal is, the clock, the wallpaper, the desktop style, and what to do when something breaks
- [ ] **An even faster install.** The parts, one after the other:

  | Part | 0.3, VMware on a laptop | 0.4, same laptop | 0.4, GitHub's test |
  |---|---|---|---|
  | Preparing the disk | 0:12 | 0:10 | about 0:20 |
  | Copying the system, 13 GB in 240,000 files | 3:25 | 3:16 | about 4:00 |
  | Putting it together and setting up | 2:21 | 0:50 | about 1:00 |
  | Apps (6.5 GB) and finishing | 1:32 | 1:34 | about 1:50 |

  In this order, with one change at a time and the same PC before and after:
  1. Copy the apps while the system is being put together. They don't depend on each other. Could save about a minute
  2. Find out what holds the copy back: reading the ISO, or writing many small files. The apps copy about twice as fast, and their files are bigger
  3. See what "Putting it together" does for 1 to 2 minutes, and do some of it while the ISO is built
  4. Only if that isn't enough: write a ready-made disk image instead of files. Likely the fastest, but the ISO can't share files with the live system then, so it gets a lot bigger
- [ ] **Control Center, first version:** one window that opens the tools already in the system: updates, rollback, drivers, apps and hardware info
- [ ] **Check it on a real PC,** once Framewraith is on Sam's desktop: logs, drivers, heat sensors and game problems
- [ ] **One full review before the final version:** bugs, security, and anything that doesn't match these notes. Someone who knows Bazzite well should look too, if we can find one
- [ ] First public release, planned for February 1, 2027, then a new ISO every month
- [ ] Signed system images
- [ ] Runs itself: weekly system builds and a monthly ISO without anyone touching them. GitHub pauses scheduled builds after 60 days without a change to the project, so this needs a safeguard and an alert when a build fails
- [ ] Own boot screen and login screen
- [ ] **Browser page:** pick any of them in one place, with a line on what each is good for. Brave, LibreWolf, Mullvad Browser and Tor Browser are one-click installs today, next to Firefox. To add: Firefox with stricter privacy settings, and a way to set the default
- [ ] **Everyday tools from [Rescue USB](https://github.com/esoheil-afk/rescue-usb):**
  - Notepad Next, the free rebuild of Notepad++, as the default text editor
  - Meld (compare files), GHex, PuTTY and FSearch (instant file search, like Everything)
  - RustDesk and Remmina for remote help, Wireshark and mtr for networks
  - GParted, disk health, TestDisk and PhotoRec for drives and lost files
- [x] One ISO file to download, hosted on Cloudflare R2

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
