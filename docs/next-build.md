# Checklist for 0.6 and 0.7

What Sam asked for, in one place. The details are in the [roadmap](../ROADMAP.md).

**Before a build starts,** every line for it is either checked off or moved to a later version, and Sam has seen the list. A check mark means it's written. Whether it works goes in the [test log](test-log.md). A test build stops by itself when a line here is still open.

Sam's plan from December 25: 0.6 gets the small fixes that belong together, so he can test it the same day. 0.7 gets the big ones, dual boot first, and that's the one for his desktop.

## Suggested split for 0.7 and 0.8 (December 25, waiting for Sam's yes)

**0.7, the one for his desktop:** dual boot with its rehearsal in VMware first, and an installer that shows clearly which drive has Windows. From the 0.6 test: the firewall switch, its messages and its icon, the gray shield, Lockdown's own window, "Show my addresses", logos for the website cards, the small part of the drives work (hide the line with the red bar, and call our disk "This PC (Framewraith)"), "Opening..." that moves, and a better guess of the minutes left.

**0.8, the look and the larger pieces:** the panel with round gauges, the Performance page, the start menu, the notification area, the one Update window, the "This PC" page with all drives, the Installed apps page, and copy and paste with VMware.

## In 0.6

Starting up:

- [x] One logo that pulses, no spinning circle, on the ISO and on the installed system. The PC maker's own logo is off, so there's only one
- [x] The black screen before it: our name big and in green, with "Loading" under it, on both. PCs that update keep the old line, because the installer writes it

Installer:

- [x] "About 87 minutes left" when about 2 were left. A replay of that install now stays within a minute
- [x] The blue Secure Boot screen explained as numbered steps, with "Don't pick Continue boot"
- [x] Slide "Stuck? Type a word" is now "Need help later?"
- [x] The Welcome window on the ISO no longer gets wider when it says "Opening..."

Welcome window:

- [x] Fits a small screen when it opens by itself after signing in
- [x] "How protected am I?" is a window in our look, not a terminal. No VPN is information, not a warning. Has "Check again"
- [x] The firewall like Windows 11: "Firewall is on", then Public network (recommended) or Private network, with the one that's on marked. The side panel says "Private network" in yellow. Someone without administrator rights is asked for a password
- [x] Uninstall on each installed app's card. It asks first, keeps the app's data unless you say otherwise, and a double click can't hit something behind it
- [x] The apps' own icons on the cards, put in while the system is built. Proton Pass has a key like its neighbors
- [x] Tools out of Apps: "Is my drive failing?" is in Repair, "How fast is my drive?" and "Hardware monitor" in Your PC

Desktop:

- [x] Desktop icons in columns down the left side. They go by name, not in the order Sam picked: that takes more than a setting, so the order moved to 0.7
- [x] The file manager is "Files" in the start menu
- [x] The Desktop folder is green like the others
- [x] "bazzite_xboot" is out of the list of drives
- [x] KDE's Help Center is out of the start menu. Ours is the only Help
- [x] Shortcuts: Ctrl + Shift + F12 for Lockdown and Ctrl + Shift + Esc for the task manager, put where KDE looks for them. Windows + Shift + S and Windows + I are KDE's own already. The automatic test presses Lockdown's
- [x] A lock on Lockdown's questions
- [x] A gap in the side panel, so it's clear which heat is which
- [x] Login screen: the name is at the top right, not behind the buttons
- [x] The Updates window has our icon in place of the purple one

The build itself:

- [x] Stops when a version was used before, on any date
- [x] Stops when a line for this version is still open

**Not tested on 0.5, so test on 0.6:** drive speed, Help, Gaming and Work on the Start page, the theme cards in Settings, the time of the black screen on a second start, the install time with nothing else running (0.5 took 7:43, 0.4 took 5:50), and updating the old virtual machine with Go back. Also if the mouse wakes a dark, locked screen: on 0.5 only a key did.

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


Added on December 25, when 0.6 was made smaller:

- [ ] **Start and check each weekly system before PCs get it** (Sam asked on December 25 for everything that keeps the project alive by itself). Save the weekly build under a waiting name, start it in a virtual machine, sign in, and only then give it to PCs. If it doesn't start, PCs keep the one they have, and the Tracker says so. Try it on the test branch first: a mistake in this one could stop all updates
- [ ] Start menu organized like Windows: pinned apps, search, All apps from A to Z, and less see-through. Preview picture first
- [ ] Go through every installed app: keep, hide or change
- [ ] No terminal for the rest: Fortnite check, RGB lights, WinBoat, security lab, More apps, Streaming, Manage, Tweaks, Repair
- [ ] An "Installed apps" page like the one in Windows: every app with its icon and size, a search box, and Uninstall. A Help answer for "uninstall" and "remove"
- [ ] Uninstall from the start menu's right-click menu. Today it opens Bazaar, after up to 30 seconds of "Refreshing"
- [ ] **Minutes left: too high at the start.** 0.6 said 13 minutes with 6 to go. The copy runs at 43 MB a second at first and gets to 68 on average. Start from the usual time and move to this PC's own speed as more is copied. Replay the 0.6 install in the test: 1.6 GB after 37 seconds, 2.9 GB after 59, all 13.0 saved after 191, then 87 and 122 seconds
- [ ] **Logos for the cards that open a website** (Sam, December 25): Teams, WhatsApp, YouTube, YouTube Music, Amazon Music, TeamViewer and Proton Pass. They aren't in the app store, so 0.6 has no picture for them. Put each site's own icon in while the system is built, with a small globe in the corner that says it opens in the browser. The PC itself never fetches them. If one is missing, show what it's for, like a speech bubble or a play sign
- [ ] **Installing an app feels long** (Sam, December 25: VLC took more than 2 minutes). Find out how much of it is the download, the shared parts that come with the first app, and saving it to the disk. Show it on the card, like "Downloading, 120 of 300 MB"
- [ ] **An on/off switch for the firewall, like Windows** (Sam decided on December 25). The switch sits at the top of the card, with Public and Private under it. Turning it off asks one question: "Until I restart" (already picked) or "Until I turn it back on". While it's off, the card and the side panel say so in yellow, "How protected am I?" lists it, and one click turns it back on with the same network as before
- [ ] **Say it when a setting changed** (Sam, December 25: switching the firewall to Private showed nothing). The same message privacy mode already shows at the bottom right (he pointed to it: "This one looks great"), with the shield, both ways: "Private network is on. Others on your home network can connect" and "Public network is on. Other PCs can't connect". The same for every switch on the Welcome pages. The side panel should change right away too, not up to half a minute later
- [ ] **A firewall icon** (Sam's idea, December 25, like the one in Windows). Our own drawing of a brick wall, on the firewall card and in its messages, in place of the plain shield. Near the clock it shows in yellow only while the network is Private or the firewall is off. Suggested to Sam, he can still choose to have it there all the time
- [ ] "Privacy mode is off" comes with a gray shield, not the green one with a check
- [ ] **Lockdown's questions in our own window,** like "Uninstall VLC?", with a big lock. In 0.6 the lock is only in the title bar, next to KDE's purple question mark, and the taskbar shows a plain window
- [ ] **The area behind the arrow near the clock** (Sam, December 25, for a future version, not promised for 0.7): "Status and Notifications" with Notifications, Vaults, Input Method, Weather, KDE Connect and more. Make it calmer and closer to the one in Windows 11: notifications and quick switches first (Wi-Fi, Bluetooth, privacy mode, firewall, brightness), and hide what most people never use
- [ ] The task manager shows a red "missing some sensors" bar in a virtual machine, most likely because there's no graphics card to read. See if it's there on a real PC, and leave out what can't be read
- [ ] The Welcome window uses about 300 MB while it's open. See what can be loaded later, and make sure closing it gives all of it back
- [ ] **A side panel with round gauges, like a car's instrument cluster** (Sam, December 25), as a choice next to the one with bars: processor, graphics, memory and heat, with a needle. Our own design. First check that the panel program in the image can draw it, and measure that it costs no more than the bars
- [ ] **IP and MAC address in the side panel again** (Sam, December 25: to see the address change when a VPN connects). They were left out on purpose, so a screenshot never shows them. A switch, "Show my addresses": the local address, the VPN's address and MAC. The address websites see needs a question to an outside server, so that's a choice of its own, and it says who is asked
- [ ] **The task manager, closer to the one in Windows 11** (Sam sent pictures of both on December 25). **Keep the Overview page with its round gauges as it is: he loves it.** Add a Performance page next to it: processor, memory, each disk, each network and each graphics card, with a graph of the last 60 seconds. For a disk: how busy it is, read and write speed, size and model. For a graphics card: how busy and how hot. Also a way to startup apps, which KDE keeps in Settings. Check first what its pages allow without changing KDE's program
- [ ] A picture of the task manager for the website (Sam's idea). Taken on a PC where the red bar is gone, and added with the next published version
- [ ] **The Repair page in plain words** (seen on December 25). "Rollback to the prior Framewraith deployment" does nearly the same as Go back on the Updates page: keep one. "Terminate all Wine/Proton processes" becomes something like "Close a stuck Windows game". "Restart PipeWire service" becomes "Fix the sound". Tools for experts, like saving kernel panics, go below the rest
- [ ] The side panel comes up a little after the desktop on the first start. Measure how long, and see if it can be there sooner without slowing anything else down
- [ ] Setup and apps still take longer than in 0.4 (1:27 and 2:02, against 0:50 and 1:34). Find out why before changing anything
- [ ] **"Opening..." looks frozen** (Sam, December 25): nothing moves for up to 48 seconds, and the whole window turns gray. Something has to move the whole time, like the pulsing logo or a bar, and the text should stay bright. Also find out what takes so long, and start loading it earlier
- [ ] An installer window that can be moved and minimized, with our icon on the taskbar in place of Firefox's
- [ ] Look at the size of the pulsing logo on a real screen (Sam asked on December 25 if it should be smaller or more square). It has a fixed size, so it looks larger in a small VMware window. Decide on his desktop
- [ ] The name on the black screen in solid blocks in place of # signs, so the letters look smooth. Only if it also works on a plain text screen and with Secure Boot on
- [ ] Desktop icons in Sam's order: This PC, Documents, Settings, Get your Windows apps, Welcome
- [ ] A 24-hour clock on the login screen, like on the desktop. Also see if our name can stay sharp there: it's part of the picture, so it gets blurred with it when the password box shows
- [ ] Find out why the blue Secure Boot screen came up after installing 0.5 but not after 0.6, with the same settings. Test the steps with Secure Boot on
- [ ] When Secure Boot is on and its key was skipped, say so in the Welcome window with a button to ask for it again. Matters for dual boot and Fortnite
- [ ] **No second password manager popping up.** The first time 1Password opened, another window came with it that looked like a password manager, most likely KDE's own password store (KWallet). Set it up quietly with the sign-in password, so nobody has to answer that. Check that Wi-Fi passwords and browsers still work
- [ ] **Theme cards in Settings, Quick Settings:** they show KDE's own Breeze, Breeze Dark and Automatic, with KDE's pictures. Not tested: does clicking one lose Framewraith's green, wallpaper or taskbar? If it does, add our own dark and light themes there
- [ ] **A dark, locked screen should wake from the mouse,** like in Windows. On 0.5 in VMware only a key did it. Look for a known KDE or VMware bug, try it again on 0.6 with the new VMware tools, and on a real PC. If it's only VMware, say so in the VMware guide
- [ ] **The Updates window** (seen on December 25):
  - Use the wide logo with the name Framewraith in place of the square one (Sam's idea). The app has a square space for it, so the wide one would be tiny there. It goes in our own Update window
  - One clear button, "Check for updates", like Windows. Now there are two for the same thing: "Start update" and "Click to update System Image and Software"
  - "Brew" and "Flatpak" mean nothing to someone from Windows: "Command-line tools" and "Apps"
  - When nothing was new, say "You're up to date" and don't offer a restart. "System Updated!" sounds like something changed
  - "Toggle Console" becomes "Show details", and "Reboot System" becomes "Restart". If the app can't be changed safely, do this in our own one Update window instead

### Windows and Framewraith on one PC

Today "Keep Windows too" makes the startup menu again and hopes it finds Windows. Nobody has tested it, and it opens a terminal.

- [ ] The menu: a plain framed box like Linux Mint's, in green, with our name on top. Clear names: "Start Framewraith", "Start Windows 11", "Framewraith, the version before". It uses nothing once the PC has started
- [ ] No picture behind it for now, for the same reason as the black screen
- [ ] Windows is found and added by itself after the first start, and stays there after updates
- [ ] **A "Restart into Windows" button.** Bazzite already has the tool for it (`boot-windows`), and people use it. It asks the PC's own firmware to start Windows once, so a drive locked with BitLocker opens normally. We add the button and a normal password window
- [ ] **When the Windows drive is locked with BitLocker, leave Windows out of the startup menu** and say why, with the button in its place. Starting it from that menu makes Windows ask for the recovery key ([Fedora's bug](https://bugzilla.redhat.com/show_bug.cgi?id=2049849), no accepted fix yet). Using both ways in turn makes it ask too ([Bazzite's issue](https://github.com/ublue-os/bazzite/issues/3591)), so each PC gets one way
- [ ] Later, to look at: [efibootnext](https://github.com/graingert/efibootnext) puts a BitLocker-safe Windows line in the menu itself. It's made for Ubuntu, and it loads Linux first to do it, so it's slow
- [ ] Two drives: Bazzite's guide says the menu may not find Windows on another drive, and recommends the motherboard's own startup menu. Sam's desktop has two drives, so the rehearsal has to cover that
- [ ] The installer shows clearly which drive has Windows on it before anything is erased. The review page of 0.6 lists `nvme0n1` and its parts, and the button to erase is a friendly green. It should say in one plain sentence what is erased and what stays, like "Everything on the 1 TB Samsung is erased. Windows on the 2 TB WD stays", with the button in a warning color
- [ ] A rehearsal in VMware with Windows 11 on one disk and Framewraith on another, before a real PC
- [ ] A short guide: save the BitLocker key, back up, and which drive to pick

### Drives, the way Windows people expect them

Sam asked on December 25, after opening Files on 0.5. A known problem of Fedora's read-only desktops ([Fedora KDE](https://pagure.io/fedora-kde/SIG/issue/624)).

- [ ] "Files" in the window's title too, not "Dolphin", if it can be done without changing KDE's program
- [ ] One line for the disk: "This PC (Framewraith)", with the space that's really free. It opens your own files, not system folders
- [ ] Hide the line without a name and its red "full" bar. It's the read-only system, 45 MB, and always 100% full
- [ ] Windows drives show as "Windows (C:)", and other drives by their name and size. USB sticks stay under "Removable"
- [ ] "This PC" on the desktop opens a page with your folders and all drives, like in Windows
- [ ] No "C:" for our own disk: on a PC with both systems, the Windows drive is the real C:, and there would be two. Guides that say C:\Users wouldn't work here either. A line in Help explains where C: went
- [ ] Hiding is only in Files. The drives still work, and tools for experts still see them

### Copy and paste with VMware

The plan: [ovt-wayland](https://github.com/goproslowyo/ovt-wayland), a rebuilt open-vm-tools with builds for Fedora 45 and Bazzite. It says text, pictures, files and dragging work both ways on KDE.

- **Why it moved out of 0.6 (December 25):** its newest releases have no files for Fedora 45, which is what we use. Its December 7, 15 and 21 releases have files for older Fedoras only. For 0.7, build it ourselves from its source with Fedora's own package, on GitHub
- No cost on a real PC: the VMware service only starts inside VMware
- One person keeps it up, and the changes are large. Use one fixed version, check its checksum, and never download "latest"
- If it doesn't fit a newer Fedora, the build uses Fedora's own version again instead of stopping
- Our own clipboard helper goes away when this works, so two things don't fight over the clipboard

**The full test, on the version that has it** (Sam's decision on December 25: test the new version, not the one it replaces). Every line gets a result in the test log. Use new text each time, so an old copy can't pass for a new one:

- [ ] Text from Windows to Framewraith, in Kate and in the terminal. No stray character at the end, as in 0.5
- [ ] Text pasted on the desktop makes a normal text file. In 0.5 its type was unknown
- [ ] Text from Framewraith to Windows
- [ ] A picture, both ways
- [ ] A file and a folder, both ways. A file from Windows already works in 0.5, so this can't get worse
- [ ] Dragging a file, both ways
- [ ] All of it again after suspending and resuming, and after a restart
- [ ] A password copied from 1Password: see if it reaches Windows, and decide if it should. Today our helper keeps it inside
- [ ] A real PC, or a virtual machine without VMware: the service isn't running

### Faster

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

### The black screen at startup

It belongs to the startup menu (GRUB), before Linux runs. Nothing can move there: it does one thing at a time, and that's loading the system. So the pulsing logo starts on the next screen.

1. **Done in 0.6:** the name drawn with plain characters in green, and "Loading" under it. Needs nothing extra, and works with Secure Boot
2. **Make it shorter:** 23 seconds in VMware on Sam's laptop, 46 on the first start. The startup file (153 MB) is what loads. How long it takes on a real PC isn't measured
3. **Real picture of the logo:** only after a test with Secure Boot on. People report that pictures and themes there were ignored, and some that the PC hung after an update. A PC that doesn't start is worse than a plain screen
