# Checklist for 0.6

What Sam asked for, in one place. The details are in the [roadmap](../ROADMAP.md).

**Before the build starts,** every line here is either checked off, or marked "moved" with the version it moved to, and Sam has seen the list. New findings from the 0.5 test get added at the bottom.

## A smaller 0.6 (proposed on December 25, waiting for Sam's yes)

Testing 0.5 stops here, because the list got too long for one safe build. Sam's rule: small and easy fixes can come along, big ones only if there's room. Nothing is dropped. The lines below say where each part goes.

**The three big ones that stay in 0.6:**

1. The pulsing logo, and the black screen with our name
2. Starting Windows or Framewraith on one PC, with the rehearsal in VMware
3. Copy and paste with VMware

**Small or medium, also in 0.6:** the "minutes left" bug, Welcome too tall for a small screen, the Secure Boot steps, the login screen, desktop icons in a column, "Files" for Dolphin, the pink Desktop folder, the shortcuts, the firewall card like Windows, "How protected am I?" as a real window, Uninstall on the app cards, app icons on the cards, no second password manager, KDE's Help Center out of the menu, the confusing drive lines, the lock icon, the gap in the side panel, the slide title, the icon and logo of the Updates window, tools moved out of Apps, the help index made during the build, and the two checks on the build itself.

**Moves to 0.7, on top of what's there:** the new start menu (together with the right-click menu and the Settings main page, so the Windows feel is one job), no terminal for the other tools, the "Installed apps" page, the "This PC" page with all drives, going through every installed app, an installer window that moves, the words inside the Updates window, and the rest of the speed work.

**Not tested on 0.5, so test on 0.6:** drive speed, Help, Gaming and Work on the Start page, the theme cards, the time of the black screen on a second start, a second install for the time, and updating the old virtual machine with Go back.

## Asked for

- [ ] Starting screen: one logo that pulses, no spinning circle, on the ISO and on the installed system. Was meant for 0.5, so it comes first
- [ ] The black screen before it: our name big and in green, with "Loading" under it, in place of the small white line. **On the ISO and on the installed system** (Sam asked on December 25). See below
- [ ] A startup menu with "Start Framewraith" and "Start Windows 11", in our style (Sam asked on December 25). He wants to dual boot his desktop with 0.6. See below
- [ ] Copy and paste with VMware, both ways, files too
- [ ] Start menu organized like Windows: pinned apps, search, All apps from A to Z. Preview picture first
- [ ] One Help: ours. KDE's Help Center leaves the menu
- [ ] Go through every installed app: keep, hide or change
- [ ] **"How protected am I?" as a real window, first of these** (Sam asked again on December 25: a terminal looks like hacking):
  - It opens inside Welcome, in our own look. One line at the top that sums it up, then a row for each item with a green check or a yellow mark, and the plain words we have now
  - Things that are fine for most people (no VPN) aren't shown as a warning, only as information
  - A "Check again" button. The fix buttons stay in 0.7
  - "Turn it on: sudo systemctl..." is a terminal command: say it in plain words instead
- [ ] No terminal for the rest: privacy check, Fortnite check, RGB lights, WinBoat, security lab, More apps, Streaming, Manage, Tweaks, Repair
- [ ] An installer window that can be moved and minimized
- [ ] A lock icon on Lockdown's question
- [ ] A start menu that's less see-through
- [ ] Faster: startup, memory and install (below)

## Moved to 0.7

Sam agreed to this split on December 25, so his desktop gets a build with fewer new things in it.

- Motherboard tools: ASUS and MSI laptops, lights, fans
- Get deleted files back
- USB protection, and "Scan this drive?"
- Music and video studio group
- German for our own parts
- A fix button next to each item in "How protected am I?"
- **One Update window for everything:** each app with its old and new version, updating one at a time. It was promised for 0.6. Sam agreed on December 25 to move it here. 0.6 cleans up the window we have
- **Right click on an app, more like Windows** (Sam asked on December 25). KDE's menu for Thunderbird today: Write New Message, Open the Address Book, Add to Favorites, Add to Desktop, Pin to Task Manager, Add to Steam, Edit Application, Uninstall or Manage Add-Ons. Ideas to check with him first:
  - Windows words: Pin to Start, Pin to taskbar, Uninstall
  - Add to Steam only on games, Edit Application out of the way
  - Check what KDE lets us change without patching it, so an update can't break it
- **Settings that looks like the one in Windows 11** (Sam asked on December 25, with a screenshot of the Windows one):
  - The same order on the left: Home, System, Bluetooth & devices, Network & internet, Personalization, Apps, Accounts, Time & language, Gaming, Accessibility, Privacy & security, Updates. A search box above it
  - A Home page with the PC's name and model, network, updates, Bluetooth devices with their battery, and wallpapers
  - No cloud storage box, no account to sign in to, no ads
  - Likely way: our own window in front, like Welcome, that opens KDE's pages behind each item. Changing KDE's own Settings app would mean patching it, and every update could break that. Check this before promising more
  - Our own icons and colors, not Microsoft's. KDE's full Settings stays reachable for everything else
  - "Installed apps" (on the 0.6 list) goes under Apps here
  - **Sam narrowed it the same day:** KDE's Settings looks great and has a lot of good settings, so it stays as it is. Only the main page should look like Windows 11, matching its style. Everything behind it is KDE's own pages

## The black screen at startup

It belongs to the startup menu (GRUB), before Linux runs. Nothing can move there: it does one thing at a time, and that's loading the system. So the pulsing logo starts on the next screen.

1. **Safe, for 0.6:** the name drawn with plain characters in green, and "Loading" under it. Needs nothing extra, and works with Secure Boot
2. **Make it shorter:** 23 seconds in VMware on Sam's laptop, 46 on the first start. The startup file (153 MB) is what loads. How long it takes on a real PC isn't measured
3. **Real picture of the logo:** only after a test with Secure Boot on. People report that pictures and themes there were ignored, and some that the PC hung after an update. A PC that doesn't start is worse than a plain screen

## Windows and Framewraith on one PC

Today "Keep Windows too" makes the startup menu again and hopes it finds Windows. Nobody has tested it, and it opens a terminal.

- [ ] The menu: a plain framed box like Linux Mint's, in green, with our name on top. Clear names: "Start Framewraith", "Start Windows 11", "Framewraith, the version before". It uses nothing once the PC has started
- [ ] No picture behind it for now, for the same reason as the black screen
- [ ] Windows is found and added by itself after the first start, and stays there after updates
- [ ] **A "Restart into Windows" button.** Bazzite already has the tool for it (`boot-windows`), and people use it. It asks the PC's own firmware to start Windows once, so a drive locked with BitLocker opens normally. We add the button and a normal password window
- [ ] **When the Windows drive is locked with BitLocker, leave Windows out of the startup menu** and say why, with the button in its place. Starting it from that menu makes Windows ask for the recovery key ([Fedora's bug](https://bugzilla.redhat.com/show_bug.cgi?id=2049849), no accepted fix yet). Using both ways in turn makes it ask too ([Bazzite's issue](https://github.com/ublue-os/bazzite/issues/3591)), so each PC gets one way
- [ ] Later, to look at: [efibootnext](https://github.com/graingert/efibootnext) puts a BitLocker-safe Windows line in the menu itself. It's made for Ubuntu, and it loads Linux first to do it, so it's slow
- [ ] Two drives: Bazzite's guide says the menu may not find Windows on another drive, and recommends the motherboard's own startup menu. Sam's desktop has two drives, so the rehearsal has to cover that
- [ ] The installer shows clearly which drive has Windows on it before anything is erased
- [ ] A rehearsal in VMware with Windows 11 on one disk and Framewraith on another, before a real PC
- [ ] A short guide: save the BitLocker key, back up, and which drive to pick

## Drives, the way Windows people expect them

Sam asked on December 25, after opening Files on 0.5. A known problem of Fedora's read-only desktops ([Fedora KDE](https://pagure.io/fedora-kde/SIG/issue/624)).

- [ ] One line for the disk: "This PC (Framewraith)", with the space that's really free. It opens your own files, not system folders
- [ ] Hide the line without a name and its red "full" bar. It's the read-only system, 45 MB, and always 100% full
- [ ] Hide "bazzite_xboot". Only startup files are in it, and the name confuses people
- [ ] Windows drives show as "Windows (C:)", and other drives by their name and size. USB sticks stay under "Removable"
- [ ] "This PC" on the desktop opens a page with your folders and all drives, like in Windows
- [ ] No "C:" for our own disk: on a PC with both systems, the Windows drive is the real C:, and there would be two. Guides that say C:\Users wouldn't work here either. A line in Help explains where C: went
- [ ] Hiding is only in Files. The drives still work, and tools for experts still see them

## Copy and paste with VMware

The plan: [ovt-wayland](https://github.com/goproslowyo/ovt-wayland), a rebuilt open-vm-tools with builds for Fedora 45 and Bazzite. It says text, pictures, files and dragging work both ways on KDE.

- No cost on a real PC: the VMware service only starts inside VMware
- One person keeps it up, and the changes are large. Use one fixed version, check its checksum, and never download "latest"
- If it doesn't fit a newer Fedora, the build uses Fedora's own version again instead of stopping
- Our own clipboard helper goes away when this works, so two things don't fight over the clipboard

**The full test, on 0.6** (Sam's decision on December 25: test the new version, not the one it replaces). Every line gets a result in the test log. Use new text each time, so an old copy can't pass for a new one:

- [ ] Text from Windows to Framewraith, in Kate and in the terminal. No stray character at the end, as in 0.5
- [ ] Text pasted on the desktop makes a normal text file. In 0.5 its type was unknown
- [ ] Text from Framewraith to Windows
- [ ] A picture, both ways
- [ ] A file and a folder, both ways. A file from Windows already works in 0.5, so this can't get worse
- [ ] Dragging a file, both ways
- [ ] All of it again after suspending and resuming, and after a restart
- [ ] A password copied from 1Password: see if it reaches Windows, and decide if it should. Today our helper keeps it inside
- [ ] A real PC, or a virtual machine without VMware: the service isn't running

## Faster

**The rule:** measure first, change one thing, measure again on the same PC. What makes no difference gets left out. The kernel stays as it is, because anti-cheat depends on it.

Measured on 0.5 in GitHub's virtual machine: startup 23 seconds, 1.8 GB of memory in use, install 4 minutes 12.

Startup:

- [ ] The index of help pages took 11 seconds on the first start. Make it while the system is built, or later when the PC is idle
- [ ] The step that sets up apps took 4.6 seconds. See what it does on later starts
- [ ] A smaller startup file (153 MB today). It's what loads during the black screen
- [ ] List everything that starts by itself, and turn off what most people never use until they need it

Memory:

- [ ] The desktop itself (plasmashell) used about 550 MB. Find out what takes it: the wallpaper, a widget, or the virtual machine having no graphics card

Install:

- [ ] Copy the apps while the system is being put together. Could save about a minute
- [ ] The installed apps bring two or more versions of the same shared parts (GNOME, Freedesktop, graphics). Dropping or replacing the apps that need the older ones makes the ISO smaller and the install faster. Goes together with the app list
- [ ] Find out if reading the ISO or writing small files holds the copy back

Games:

- [ ] Measure one real game on a real PC before changing anything

## Checks on the build itself

- [ ] The build stops when a version was used before, on any date
- [ ] The build stops when a line on this page is neither checked off nor marked "moved"

## Found while testing 0.5

- [ ] **"About 87 minutes left" when about 2 were left.** After the last file, the PC spends a while saving everything to the disk. The copied amount stands still, so the installer thinks the copy got extremely slow and stretches the rest by that much. Keep the last real speed while it's saving, never let one slow moment change the estimate that much, and use the step times from 0.4 and 0.5 instead of the ones from 0.3. Add a test that replays this install
- [ ] The Welcome window on the ISO still gets a little wider when it says "Opening..."
- [ ] Side panel: a small gap between the processor's Heat line and "Graphics", so it's clear which heat is which
- [ ] **0.5 installed slower than 0.4** on the same laptop: 7:43 against 5:50, and the setup step took twice as long. Do a second run with nothing else going on, then compare what changed
- [ ] Slide "Stuck? Type a word": change the title to "Need help later?"
- [ ] **The blue Secure Boot screen:** its first line, "Continue boot", skips the key, and people pick it. Show the steps on the last install page as a numbered list, with "Don't pick Continue boot". And when Secure Boot is on and the key is missing, or was skipped, say so in the Welcome window with a button to ask for it again. Matters for dual boot and Fortnite
- [ ] Login screen: take the name out from behind the buttons, and a 24-hour clock like the desktop
- [ ] **The Welcome window is too tall for a small screen** (1280 x 800): only when it opens by itself after signing in, most likely before the taskbar is there. Opened by hand, it fits. its bottom row, with the Next button, is behind the taskbar. Make it fit the screen it opens on. Many laptops are 1366 x 768
- [ ] Desktop icons in one column down the left side, like Windows, in place of a row across the top. In this order: This PC, Documents, Settings, Get your Windows apps, Welcome. New files go below them, and with more files they ran into the side panel (seen with eight icons on December 25). PCs that update keep the order people chose themselves
- [ ] The file manager is called Dolphin. Show it as "Files" in the start menu and on the taskbar. The window's own title keeps saying Dolphin, because that's the program's name and its makers' credit
- [ ] The Desktop folder in Files has KDE's pink and blue picture. All the others are our green
- [ ] **Icons on the app cards** (Sam asked on December 25). Today a plus means "installs", a globe means "opens a page", and a key means passwords, so Proton Pass has a globe while its neighbours have keys. Show each app's own icon from Flathub's catalog, the way app stores do. If there isn't one, show what it's for: a speech bubble for chat, a key for passwords, a play sign for video. Web versions get the same kind of icon with a small globe on it
  - Why they don't show today: the Welcome window looks for them in Flathub's catalog on the PC, and a new install doesn't have that catalog yet. Put the few pictures we need into the system while it's built, so they're there from the first minute, without internet
- [ ] **No second password manager popping up.** The first time 1Password opened, another window came with it that looked like a password manager, most likely KDE's own password store (KWallet). Set it up quietly with the sign-in password, so nobody has to answer that. Check that Wi-Fi passwords and browsers still work
- [ ] **Theme cards in Settings, Quick Settings:** they show KDE's own Breeze, Breeze Dark and Automatic, with KDE's pictures. Not tested: does clicking one lose Framewraith's green, wallpaper or taskbar? If it does, add our own dark and light themes there
- [ ] **Firewall: match Windows, because Open and Close are confusing** (Sam asked on December 25). This replaces the buttons in the line below:
  - "Firewall is on" with a green check, the way Windows Security says it
  - Then the two choices Windows 11 has for a network, one of them picked: "Public network (recommended)", other PCs can't connect to this one, and "Private network", for home, so others can join a game you host
  - Our own words and icons, and check the exact Windows wording before writing it
  - The side panel and "How protected am I?" use the same two names
- [ ] **Firewall: show whether it's open.** After "Open to my network" and OK, nothing changes on the screen. The card should say "Closed to other PCs" or "Open to your network", with one button that fits (Open or Close), like Privacy mode's switch. The side panel should say "Open" in yellow instead of a green On while it's open. The message window also has a generic icon in the taskbar: use ours. Sam read the "Open to my network" button as the state it was in, right after closing it, so never show both buttons at once. No password for the PC's owner, decided by Sam on December 25: nobody should be bothered with it each time. The comment in `libexec/switchkit/firewall` says it asks, so correct it
- [ ] **A dark, locked screen should wake from the mouse,** like in Windows. On 0.5 in VMware only a key did it. Look for a known KDE or VMware bug, try it again on 0.6 with the new VMware tools, and on a real PC. If it's only VMware, say so in the VMware guide
- [ ] **The Updates window** (seen on December 25):
  - Use the wide logo with the name Framewraith in place of the square one (Sam's idea). Check it's still sharp at that size and reads well on the dark background
  - The purple round icon at the top left is from the app it's based on: put ours there
  - One clear button, "Check for updates", like Windows. Now there are two for the same thing: "Start update" and "Click to update System Image and Software"
  - "Brew" and "Flatpak" mean nothing to someone from Windows: "Command-line tools" and "Apps"
  - When nothing was new, say "You're up to date" and don't offer a restart. "System Updated!" sounds like something changed
  - "Toggle Console" becomes "Show details", and "Reboot System" becomes "Restart". If the app can't be changed safely, do this in our own one Update window instead
- [ ] **Tools don't belong in Apps** (Sam, December 25). Apps is only for apps people use. "Is my drive failing?" goes to Repair. "How fast is my drive?" and "Hardware monitor" go to Your PC, which has only two cards today. "Run a Windows program" and "Copy files to a server" stay in Apps
- [ ] **Uninstall, where Windows people look for it** (Sam asked on December 25):
  - On each installed app's card: Open, and a small Uninstall next to it. It asks first, and says what happens to the app's own data. Sam liked how Bazaar asks: keep your data (already picked) or delete it all. Do the same, and make sure a double click on the button can't land on something behind it
  - An "Installed apps" page like the one in Windows: every app with its icon and size, a search box, and Uninstall. Apps that belong to the system aren't in the list
  - A right click on an app in the start menu. KDE has that already: check that it works, and that no terminal opens. Tested on December 25: it opens the app's page in Bazaar, after up to 30 seconds of "Refreshing", and the button is a trash can with no word. Too slow and too hidden for someone from Windows, so ours should ask and remove it right there
  - A Help answer for "uninstall" and "remove"
- [ ] **Shortcuts:** Ctrl + Shift + F12 for Lockdown doesn't work. Put the shortcut in the app's own file and link it into `/usr/share/kglobalaccel`, the way KDE's own apps do. The Windows-style ones are set the same wrong way, so check them too: Ctrl + Shift + Esc (task manager), Windows + Shift + S (screenshot), Windows + I (settings). The automatic test should press Lockdown's
- [ ] Small: the installer shows up as Firefox on the taskbar. Our logo would be clearer
