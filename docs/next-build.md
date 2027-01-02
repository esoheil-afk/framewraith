# Checklist for 0.7 and 0.8

What Sam asked for, in one place. The details are in the [roadmap](../ROADMAP.md), and his ideas and decisions by date are in [Sam's notes](sams-notes.md).

**Before a build starts,** every line for it is either checked off or moved to a later version, and Sam has seen the list. A check mark means it's written. Whether it works goes in the [test log](test-log.md). A test build stops by itself when a line here is still open.

Sam said yes to this split on the evening of December 25. 0.7 is the one for his desktop: dual boot, and the fixes from the 0.6 test. 0.8 gets the look and the larger pieces.

## In 0.7

Windows and Framewraith on one PC:

- [x] Windows is found by itself at every start, on any drive in the PC, and gets its own line in the startup menu. When Windows is gone, so is the line. It stays there after updates
- [x] The startup menu shows for 10 seconds when there's a Windows to pick, in our green. Framewraith starts when nobody picks. Without Windows it stays hidden, as before
- [x] A "Restart into Windows" button on the Your PC page. It asks the PC's own firmware to start Windows once, so a drive locked with BitLocker opens normally
- [x] When a drive is locked with BitLocker, Windows stays out of the startup menu, because starting it from there makes it ask for the recovery key ([Fedora's bug](https://bugzilla.redhat.com/show_bug.cgi?id=2049849), [Bazzite's issue](https://github.com/ublue-os/bazzite/issues/3591)). The card says why, and has the button in its place
- [x] The clock in Windows stays right after using Framewraith. Windows keeps local time in the PC's clock and Linux doesn't, so without this it's 5 hours off in New York
- [x] The installer says which drive has Windows on it, in the list of drives and before anything is erased, in one sentence: what is erased and what stays. The button that erases is orange, not green
- [x] A short guide: save the BitLocker key, back up, and which drive to pick. It's in [dual-boot.md](dual-boot.md), and in Help in a few words

Protection:

- [x] An on/off switch for the firewall at the top of its card, with Public and Private under it. Turning it off asks "Until I restart" (already picked) or "Until I turn it back on". While it's off, the card and the side panel say so in yellow, "How protected am I?" lists it, and one click turns it back on with the same network as before. Turning it off asks for the password, so no program can do it unseen
- [x] A message when a setting changed: the firewall both ways, privacy mode, Steam and the addresses. The side panel changes right away too
- [x] A firewall icon, our own brick wall, on the card and in its messages. Near the clock it shows in yellow only while the network is Private or the firewall is off
- [x] "Privacy mode is off" comes with a gray shield
- [x] Lockdown's questions in our own window with a big lock, also on the taskbar

Desktop:

- [x] "Show my addresses" for the side panel, off by default: the local address, the VPN's address and the MAC. The address websites see is a second switch, because it asks a server, and it says which one
- [x] The websites' own logos on their cards, with a small globe in the corner. When one is missing, the card shows what it's for. In 0.7.1 that's WhatsApp
- [x] Files: the line with the red bar is gone, and our disk is called "This PC (Framewraith)"

Installer:

- [x] "Opening..." moves the whole time, and the text stays bright
- [x] Minutes left starts from the usual time and moves to this PC's own speed as more is copied. The 0.6 install replayed: it said 13 with 6 to go

The build itself:

- [x] The automatic test has a second drive with a pretend Windows. The install has to leave it unchanged to the last byte, and it has to start from the menu and from the button
- [x] The Tracker puts lines nobody has checked on the last test sheet on the next one, for every version (Sam asked on December 25)

- [x] A second ready VMware folder with two drives, one for Windows and one for Framewraith (Sam asked on December 26). Made by hand for 0.7.1, by the ISO build after that. The one with one drive stays, for people who only want to try Framewraith

**Found while writing it:** many PCs, and VMware, only wake the drive they start from, so the startup menu can't see Windows on another one ([Red Hat's bug](https://bugzilla.redhat.com/show_bug.cgi?id=2189087)). Our line wakes the other drives first. 0.7 did that and still failed, because the menu remembered the old drive numbers. 0.7.1 waits until it has forgotten them.

**Sam tests in 0.7, next to the usual list:** Windows 11 on one disk and Framewraith on another in VMware, before his desktop. Then with BitLocker on, before dual boot goes public (Sam pointed out on December 26 that many people have it on, and in his test Windows did turn it on by itself). Round two, on the same virtual machine: save the recovery key, turn device encryption back on in Windows, then check that the menu leaves Windows out, that Your PC says why, and that Restart into Windows opens it without asking for the key. So far our code has only seen a pretend locked drive.

**On the website after the dual boot test has passed, not before:** the steps to try Windows 11 and Framewraith together in VMware, with Sam's own pictures, and the folder with two drives as a download (Sam asked on December 26). The pictures are in [screenshots/dual-boot-vmware](screenshots/dual-boot-vmware). The folder needs the version that's on the website: 0.5 can't do this yet, so this goes up together with the first public version that has it. **Done on December 27, with 0.7.4.** Nobody has followed the new steps from start to end yet, and VirtualBox is untested

**After the dual boot test, on its own:** VMware's 3D graphics on, with a snapshot first. Only the switch changes, on an installed system, so the result says something about 3D and nothing else. Last tried with 0.2, where the driver (`vmwgfx`) kept failing. If it works now, a video may play smoother.

## In 0.7.4

**Sam decided this on December 27, 15:45:** the whole new design goes into 0.7.4, with the Hub as close to Windows as possible, and 0.7.4 is the one that goes public, with his new pictures on the website. The rest of the 0.7.3 test comes first, so its bugs can be fixed here. Nothing else gets added. How the installer works stays the same, unless the test finds something. The start gets the new menu, which Sam added at 16:28.

- [x] **A page "About this PC", like System > About in Windows 11** (Sam, December 27, with pictures of the Windows one). Its own page in the Hub, first under Tools, and its own entry and icon in the start menu, so it opens like an app. It's one page behind both, so there's only one thing to keep up. A click on the System box on Your PC opens it too, and so does the search. Windows words that find it: system, about, specs, properties, my computer. Your PC itself stays short, and its System box gets the processor's name
  - Four boxes on top: processor, graphics card, memory, storage with how much is used. Two graphics cards are both named, where Windows only says "Multiple GPUs installed"
  - The PC's name with its maker and model under it, and Rename this PC
  - Device specifications, with a Copy button: name, processor, memory, graphics, 64-bit, touch or pen
  - Framewraith specifications, with a Copy button: version and build, installed on, the Fedora and Bazzite it's built on, kernel, Secure Boot on or off
  - Support: the maker, with a link to its website if we know the right one
  - Every name comes from the PC itself, so there's no list of processor families to keep up. No serial numbers or IDs on the page or in Copy, so a picture of it is safe to share
  - A chip icon of our own. No Intel or AMD logos (settled with Sam): Intel wants a license or written permission, and AMD's permission is only for advertising and selling products with an AMD chip in them
  - KDE's own Info Center stays reachable at the bottom, for everything else
  - **Right-click on This PC, then Properties,** is how Sam gets there in Windows. KDE's menu already has a Properties line, for the icon's own file. Look for a way to add "About this PC" to that menu without changing KDE's program
  - [The design](design/about). Written on December 27, seen with made-up numbers only
- [x] **The rest of the Updates page, closer to Windows Update** (Sam, December 27, after seeing it in 0.7.3). There already: look first, the version and what's new, Update now or Later, each app, going back. New, as four lines under it:
  - Update by itself, on or off. It's on today, but only the older window can change it
  - Pause updates for 1 week, with the date they start again
  - Update history: each version with its date and if it worked
  - Go back to the version before, moved here from the bottom of the page
  - The page in 0.7.3 follows the newer design ([round 1](design/hub-round-1/6.png)), except for the check mark next to "All your apps are up to date". The PC picture with a sign for each state, "Last updated" and going back as a full row are from the [earlier design](design/updates/5.png). Sam likes that one, so they come back. "More options" follows Windows Update (Sam, December 27, with a picture)
  - [The new design](design/updates-2)
  - Then the older window behind Show details can go, once a real update through the new page has worked
- [x] **Each service's own icon on the Streaming page** (Sam, December 27). The design has it that way ([page 5](design/hub-round-3/5.png)), but 0.7.3 was built with the same play sign on every row. Fetch the icons while the system is built, like for the website cards, so a PC never asks for them. A row without a good icon keeps the play sign. Looked up on December 27: [YouTube](https://www.youtube.com/howyoutubeworks/resources/brand-resources/) wants every use of its logo approved first, and [Netflix](https://help.netflix.com/legal/notices) doesn't want its marks used in a way that looks like it backs us. The others aren't looked up yet. **Sam decided the same day:** our own picture in 0.7.4, a screen with a play sign, and the real logos once the services say yes. He asks them
  - Jellyfin, Plex and YouTube (the VacuumTube app) are real apps from Flathub, so they get the app's own icon. The same goes for six rows on More apps, like OpenRGB and Visual Studio Code. Written on December 27, the pictures come with the build
- [x] **The color pictures on Your PC** (Sam, December 27, who expected them in 0.7.3): a screen, a drive, the update arrows with a check, a folder with a clock, a screen with a pulse line, a gauge, and small arrows on the three boxes, as in [the design](design/your-pc.png). 0.7.3 has the layout, the numbers and the texts from it, but the plain line icons from round 1, and Sam wasn't told. For Windows, our own window picture in color, not Microsoft's logo
- [x] **Hold every Hub page next to its design,** so nothing like the Streaming icons gets missed again. Done on December 27 for all pages: the layout and the words match. On More apps, the apps that aren't on Flathub keep one plain sign, where the design has their own icons
- [x] **Network and Recycle Bin on the desktop from the start,** like in Windows (Sam, December 27, with a picture of This PC, Network, Recycle Bin and Control Panel). This PC is there already, and Settings is our Control Panel. The Recycle Bin shows if it's full. Our own or KDE's icons, not Microsoft's. PCs that are already installed get each new icon once
- [x] A faint lighter square behind the logo on the hello page, hardly visible (December 27)
- [x] On Tweaks, the long line under the title runs over the northern lights and is hard to read (0.7.3's test pictures)
- [x] The titles on the Your PC cards line up, and on every other page. In 0.7.3 some start further right, because their icons are wider (Sam's picture, December 27)
- [x] The Streaming page said that each one gets an icon in the start menu. That's wrong: Bazzite's tool puts most of them in the Steam library. It says so now (found on December 27 while reading the tool)
- [x] **The startup menu with our logo** (Sam, December 27: "just like that"), like [the preview](design/startup-menu/preview.png). Tried the same day with Fedora's own signed files (shim 16.1-7, grub2 2.12-84) in a virtual PC with Secure Boot on:
  - The background, the logo, the corners and the green bar show. Our own letters are refused ("prohibited by secure boot policy"), and the built-in ones take over by themselves. The menu keeps working
  - So: our letters when Secure Boot is off, the built-in ones when it's on
  - The places have to be in percent. On a small screen the lines sat too low and two texts lay on top of each other
  - No small pictures in front of the lines: the system's own ones can't have any, and one with and three without looks wrong
  - The ISO gets it too, because that's the first thing people see
  - If the look can't load, the plain menu comes up. Tried with Secure Boot on and off, on two screen sizes, and with files missing. With a damaged picture it shows an error first and waits for a key, so each file is written completely before it gets its name
- [x] **The green and red corners on the sign-in screen,** to match (Sam, December 27)
- [x] **The installer opens in the top left corner,** so the panel with speed and heat stays in sight (Sam, December 27). Its own icon on the taskbar in place of Firefox's
- [x] **After "Restart now" in the installer, a full screen says "Restarting"** until the PC restarts (Sam, December 27: "It needs the same treatment"). In 0.7.3 the window closed and the empty desktop stayed for about half a minute
- [x] What the rest of the 0.7.3 test finds: the empty desktop after Restart now. It's fixed above
- [x] The Hub's lowest part sat behind the taskbar right after signing in, on a small screen (Sam, December 27). It leaves room on both sides now, and the menu on the left is tighter so all of it shows
- [x] **The welcome page comes up at every sign-in** (Sam, December 27), not only the first time. A switch on the page turns it off. After the first time it says Open Framewraith Hub in place of Set up this PC. Opened from an icon, the Hub still starts on Start
- [x] **The Hub can be made narrower** (Sam, December 27: "resizing is not working right"). It stopped at 1142 pixels, because three cards next to each other held it wide. Now they move under each other, down to about 890, so it fits on half of a normal screen
- [x] **About this PC shows the processor's speed** in GHz, like Windows (Sam, December 27). The normal one, and the highest where the PC says it
- [x] **Konsole is called Terminal,** like in Windows (Sam, December 27). Searching for Konsole still finds it. Its own title bar still says Konsole
- [x] **Our own picture for Bazaar,** the app store (Sam, December 27): a shopping bag with an arrow. The app keeps its name
- [x] **uBlock Origin's own icon** on the Browsers page (Sam, December 27). It's free software, and NOTICE says whose it is
- [x] **The ghost is gone** (Sam, December 27: "not sure where the ghost came back from"). It was still on KDE's own page behind "More details" on About this PC. Now it has our logo, our version in place of "45", no "NVIDIA Edition", and framewraith.com as the link
- [x] YouTube, YouTube Music and Amazon Music on the Apps page line up with the others again (seen in Sam's picture)
- [x] The welcome page says "no online account" in place of "no account needed" (Sam, December 27: "we still need a local account")
- [x] **"Restarting" and "Shutting down" under the logo** on the way down (Sam, December 27). There was only the logo
- [x] **The startup menu stays up for 10 seconds** when Windows is on the PC, also when its drive is locked (Sam, December 27: "that screen goes away too fast"). With a locked Windows it was 5
- [x] **Right names in the startup menu.** In Sam's picture 0.7.4 was still called 0.7.2: the system only writes a new name when an update brings a new kernel ([someone else found the same](https://github.com/vincent-pochet/noctiri/pull/25)). Now it says "Framewraith" and "Framewraith, the version before", which is always right
- [x] **A locked Windows has a line in the startup menu too** (Sam, December 27: "I also think windows is missing"): "Windows: start it from the Hub". It says why, and where the button is

## Moved to December 28: 0.7.4 on the desktop

Sam's plan (December 27): install it in VMware on his desktop, which has an AMD Ryzen 9 3900X. Every test so far ran on his Intel laptop. One test per message.

- [x] Install from the public ISO, downloaded from framewraith.com, checksum first. It's also the first try of the download page
- [x] After **Restart now** in the installer: the full screen that says Restarting. Nobody has clicked the real button since it was added
- [ ] How long: the black screen, the install, and the first start, next to the laptop's times
- [x] About this PC: is the processor's name right (Ryzen 9 3900X), and its speed
- [x] The Hub and Updates
- [x] Sound, and copying text and files from Windows
- [x] Copying text from Framewraith to Windows
- [ ] The first weekly update (December 29) reaches this virtual machine. It's the first one on the public version, so keep it
- [x] Lockdown with Ctrl + Shift + F12, because the automatic test says it failed
- [ ] Windows Memory Integrity on or off on the desktop, because it changes VMware's speed

VMware doesn't show the real graphics card, so this says nothing about AMD graphics, games or heat. That needs an install on the desktop's second drive, with a USB stick, and is the test after this one.

**Windows and Framewraith on two drives, on the desktop in VMware (Sam's idea, December 28).** So far BitLocker was only turned on after Framewraith was installed. Many PCs have it on before:

- [x] BitLocker on in Windows, 100% done, recovery key saved outside the virtual machine, Windows restarted once without asking for it. Then a snapshot
- [x] Install Framewraith on the second drive, with the steps on the website
- [x] Your PC says that Windows is found and locked, and Restart into Windows opens it. Does it ask for the recovery key? Do it twice
- [x] BitLocker is still on in Windows afterwards
- [x] The result goes on the website, as "tested in a virtual machine". A real PC comes after

**After VMware, on the real PC (Sam's decision, December 28):**

- [x] Which disk is V: on, and is anything else on it? Alone on its own NVMe drive, and Windows doesn't start from it (December 28). Windows' drive is the same model and size, so the installer's line "Windows is on this drive" decides
- [ ] A backup of the desktop, on a drive that isn't the second one
- [ ] BitLocker: off, or the recovery key saved
- [ ] The USB stick, made with Rufus 4.6. Written in DD Image mode in 5 minutes 15 on December 28. Still to see: does his PC start from it? Then [his three pictures](screenshots/rufus) go in the dual boot guide on the website. The middle one matters most, because Rufus recommends the other choice
- [ ] Install on the second drive, and Windows still starts
- [ ] The Radeon RX 580, sound, Wi-Fi, Bluetooth, sleep, heat, and one real game
  - First game: Shadow of the Tomb Raider. It has its own benchmark, runs on both systems and cost $3.99 in the Steam sale that ends on January 4 (read on December 28)

## Moved to after 1.0: a speed test in the Hub

Sam said yes to this for the list on December 30. Linux has tests, but no simple window that anyone understands.

- [ ] One page, one button, about 5 minutes
- [ ] Plain results for the processor, graphics, memory and drive
- [ ] Results are saved, to compare after an update. It would have shown the clock on the second monitor slowing games down
- [ ] No tests of our own: a good face on free ones that exist. Check their licenses first. Nothing gets uploaded

## Moved to a build of its own, after 1.0: make it yours

Sam's plan (December 28): people should be able to change everything about how it looks. What comes out of the box stays as it is. Nothing here is built, so the website only says it once it works. It needs his yes before it starts, because it's a big addition after 1.0.

**Themes and icons**

- [ ] Theme packs on the Appearance page of the Hub: wallpaper, colors, icons and pointer, with a preview and one click back to Framewraith's own look
- [ ] More from KDE's store. **Limit:** global themes and widgets from there can run code, and one deleted a user's files in 2024 ([KDE's warning](https://discuss.kde.org/t/warning-global-themes-and-widgets-created-by-3rd-party-developers-for-plasma-can-and-will-run-arbitrary-code-you-are-encouraged-to-exercise-extreme-caution-when-using-these-products/12714)). So our Hub offers packs we've checked, not the whole store
- [ ] Smaller desktop icons, as a setting in the Hub. KDE can already do it, but it's hard to find
- [ ] Show people how to pin apps to the taskbar and the start menu. KDE can already do both: check that it works well in all three layouts

**The side panel**

- [ ] More designs to pick from, in the spirit of other Linux desktops with a live panel, like Kodachi. Our own designs. The one with round gauges is on the 0.8 list
- [ ] Turn each part on or off, and move it: network, VPN, heat, addresses (the addresses have a switch since 0.7)
- [ ] Hide the name Framewraith on the panel
- [ ] A line for your own text or gamer tag, with a glow or a small animation. Measure what an animation costs in a game first

**Icons in groups on the desktop, like Stardock Fences on Windows** (Sam uses it)

- [ ] Compare: KDE's own Folder View widget, [paddocks](https://github.com/SonicP3L1C4N/paddocks), Cubbies and Tokri. None of them is tested yet

**The website**

- [ ] A section that says you can make it look the way you like, with pictures of different looks. Only after the parts above work

## Moved to a later version: permission for logos

- [ ] Sam asks the streaming services if their icon can be on the button that installs their app (December 27). First look up where each one takes such requests, and write one short text he can send
  - **Looked up on December 27, after Sam asked if free software is treated differently:** YouTube and Netflix don't say so in what we could read. US law does let people use a name to point to the real product, free or not, as long as nobody thinks the owner is behind it. Courts look closer when it's the logo and not only the name. This isn't legal advice
  - **The rows on Streaming aren't the services' own apps.** YouTube is VacuumTube, an unofficial app that also blocks ads, and most others come from a community launcher that Bazzite's tool downloads. The page says so from 0.7.4 on. So the logos would sit on someone else's app, and that's the wrong thing to ask YouTube about
  - Better to ask about: the cards on Apps that open the real website, like YouTube and YouTube Music. YouTube has its own [request form](https://support.google.com/youtube/contact/brand_request?hl=en)
  - No place to ask found yet for Netflix. Disney+ has a press contact on its press site

## In 0.7.3

Written on the evening of December 26. Built that night with Sam's yes, after the test with Windows' encryption passed on 0.7.2. **It passed the automatic test, and no person has tried it yet.**

- [x] Restart into Windows shows right away that something happens, lets apps ask about unsaved work, and can be stopped
- [x] The faster start only in a virtual machine, so Fortnite's check stays whole on a real PC. A switch "Faster start" on the Tweaks page, only shown in a virtual machine
- [x] The line of a Windows that's gone leaves the startup menu. The automatic test takes the drive out and looks
- [x] Welcome is now Framewraith Hub, in the new look on every page ([designs](design)). An older account's desktop icon gets the new name too
- [x] The first sign-in opens on a page that says hello ([design](design/hub-welcome)), with "Set up this PC"
- [x] Updates looks first: the version, the date, the size and what's new. Then Update now or Later. It shows how far it is, goes on when the window is closed or the screen is locked, and leaves a message with the time when it's done
- [x] Every app with its old and new version, one at a time or all together. The older update window is still there, under Show details
- [x] Search on every page ("Find a setting or tool"), also with Windows words like task manager. It goes to the right place and runs nothing
- [x] Your PC shows the real processor cores, memory, free space, and if there's an update
- [x] Repair, Manage and Tweaks in plain words, tools for experts at the end, and one "Go back" in place of two
- [x] New cards: Scan paper (Skanpage) and GitHub Desktop. WinBoat's card says it needs a Windows license
- [x] Help: Windows' encryption and the USB stick, and a keyboard that does nothing in the startup menu
- [x] The black screen at startup says what's really happening, in the voice of a movie computer (Sam's idea, December 26): "Systems coming online", the core system, graphics, storage, and Secure Boot when it's on. PCs that are already installed get it too
- [x] Your PC and Help say how to turn on Windows' encryption without being asked for the recovery key, and what to do when Windows asks
- [x] The installer's window can be moved and minimized. Its close button is off on purpose

**Not in it:** the startup menu with our logo. The signed startup file has all the parts for it, but whether Secure Boot takes our letters needs its own try in a virtual machine, and a mistake there stops a PC from starting. WhatsApp's logo and the order of the desktop icons aren't in it either.

## In 0.7.2

**Sam decided the order on December 26: dual boot and a faster start first, looks after that.** "We need to nail the dual boot before we move into the cosmetic and looks." So this build only has the problems from his dual boot test.

- [x] The black screen with a TPM: the startup menu doesn't have the TPM measure every file anymore, on the ISO, on new installs and on PCs that update. It took more than 5 minutes on the ISO and about 3 at every start in VMware. The TPM itself stays on for Linux and Windows, and Secure Boot isn't touched
- [x] "Start Windows" doesn't show the error line about a missing device first. It says "Starting Windows"
- [x] With two drives, the installer shows them on the page itself, with what's on each one and a button "Choose a drive"
- [x] The button "Erase data and install" is always orange. In 0.7.1 it was only orange when the drive had something on it, and Sam's was empty
- [x] The installer's steps for the blue Secure Boot screen say that "View key 0" is normal
- [x] The black screen says that nothing moves there, and no longer sends people to basic graphics after 5 minutes

**Found on December 26, after Sam asked if the faster start is harmless: on a real PC it would most likely stop Fortnite.** Epic's anti-cheat for Linux asks for "measured boot", which is exactly what the faster start leaves out. Bazzite's own check (`ujust check-anticheat`) looks for it too. 0.7.2 does it on every PC, and only Sam's virtual machine has 0.7.2. Not public.

## Moved to the next small build, before his desktop

- [x] The faster start only in a virtual machine. Real PCs keep the measurements, and get them back if they had 0.7.2. Written on December 26, not tested on a real PC
- [x] When Windows is gone from a PC, its line in the startup menu goes too. That was promised in 0.7, but the checker for the menu turned down what was left, so the old line would have stayed. Found on December 26, tested with the checker only
- [x] The automatic test takes the pretend Windows drive out and looks if its line is gone. Written on December 26, runs with the next build
- [ ] **Turning on Windows' encryption after starting Windows from our menu:** Windows ties its key to how the PC was started that time. Our menu is part of that then, so the normal way in may ask for the recovery key later. **Seen for real on December 26, 22:23, most likely this:** Restart into Windows asked for the recovery key, and the blue screen named our startup file (see the test log). Before it's certain: how Windows was started when the encryption began, and if it works after tying the key again from a start with the button. To add then: Your PC and Help say it before someone turns encryption on, and how to repair it (suspend and resume BitLocker after coming in with the button). If it's true, the guide and Your PC have to say: use Restart into Windows first, then turn encryption on
- [x] **"Faster start" as a switch on the Tweaks page** (Sam's idea, December 26). In a virtual machine it's on by itself, and the switch can turn it off. On a real PC it's off, and turning it on asks first: "This skips a security check while your PC starts. Fortnite will most likely stop working, because its anti-cheat asks for that check. You can turn it off again here." Turning it off brings the check back at the next start. The choice stays after updates. Today the system decides by itself at every start, so the choice has to win over that. On a real PC, only show the switch if his desktop turns out to be slow there: without a gain it's only a way to break Fortnite
- [ ] Time the black screen on his desktop. If a real TPM is slow too, look for another way: a smaller startup file, or a switch that says it turns Fortnite off
- [ ] `ujust check-anticheat` on his desktop: "Measured boot" has to pass

## Moved to the tests before dual boot goes public

- [x] **"Restart into Windows" looks frozen before it restarts.** Written on December 26, not tried on a real desktop yet, the automatic test does that in the next build. (Sam, December 26): for a few seconds nothing reacts, then the PC restarts. Our button tells the system to restart directly, so the desktop stays on the screen while everything behind it already stops. Do it like the normal Restart: set Windows for the next start, then let the desktop close itself. That shows right away that something happens ("Restarting into Windows"), and apps get to ask about unsaved work, which they don't now. If someone cancels there, take Windows off the next start again. VMware's log says it's worse than a few seconds: 41 and 15 seconds, and 1 to 5 with the normal Restart
- [x] **Windows stood still after "Restart into Windows"** (December 26, 2 times out of 3). It was VMware's guest type: Sam had changed it to Fedora 64-bit. Back on Windows 11, it worked six times in a row. Our button did its part each time. The note in the VMware folder says to leave it on Windows 11, and the website's dual boot steps have to say it too
- [ ] **The black screen, after 0.7.2:** in VMware about 16 seconds or less, it was over 3 minutes (Sam, December 26). How long is it on his desktop? Sam: "it does not tell the end user if its working or not". A percentage isn't likely: GRUB has a part for it (`progress`), but Fedora's signed startup file comes without it (looked up on December 26). With Secure Boot on, nothing can be added. What helps is getting to the pulsing logo sooner. The startup file is 153 MB. The AMD graphics driver is the largest thing in it (52 MB before packing), and could load from the disk a moment later like Nvidia's does. Only try that on his desktop, which has an AMD card
- [x] Round two of the test: device encryption on in Windows. Passed on December 26 at 22:47, after typing the recovery key once. See the test log
- [x] **Say in the guide and the VMware READ ME: take the DVD or USB stick out, and have Secure Boot on, before turning Windows' encryption back on** (December 26). Without Secure Boot the page was missing. With the Framewraith ISO still in the drive, BitLocker refused and named the DVD as the reason. Write it once the test without the DVD has worked
- [x] **A Windows update that restarts goes to Framewraith in the middle of it** (Sam, December 26, 22:36). Every dual boot PC does that, because our system is first in line. Say it in the guide and in Help: go back with Restart into Windows and let it finish. Later, see if Framewraith can notice it and offer the way back
- [x] **A real update through the new Updates page,** from 0.7.3 to the version after it. Keep the older window until that has worked
- [x] Secure Boot: Framewraith starts with it on (December 26, VMware), and installs with it on (December 27, VMware). The website's steps have to say so. If that works too, the dual boot steps don't have to turn it off at all, and Windows' encryption page stays where it is
- [ ] His desktop, on its second drive. Time the start there too. Sam, December 27: this waits until more is polished, and 0.7.3 can go public before it if its tests pass. The website then says that dual boot hasn't been tried on a real PC yet

## Moved to every build: update or install from scratch?

Sam's idea, December 26, 21:25: update his virtual machine to each new build in place of installing it again. It saves him time, and it's how people get every version after the first one.

- **Normally: update.** Same virtual machine, a snapshot before each update
- **From scratch every second version** (Sam, December 27), and also when the installer changed, before a version goes public, and before the final one on February 1. The automatic test still installs every ISO from scratch by itself, next to a pretend Windows
- **The next build gets both:** first the update from 0.7.2, then an install from the ISO. Nobody has seen 0.7.2's installer changes yet (the drive box, the orange button, the blue screen steps)
- **No new Windows install for that:** go back to the snapshot "Windows only" (December 26, 10:44: Windows 11, encryption off, Framewraith's drive empty). It was made before Secure Boot was turned off, so it also tests installing with Secure Boot on. Take a snapshot of the current state first. Sam wants one virtual machine per build in VMware's list, named after the build, like `framewraith-0.7.1-12252026-with-windows`. So first try a full clone of "Windows only" under the new name: the old one stays untouched. Not tried yet with a TPM. If VMware refuses, go back to the snapshot in the same machine and rename it

- **Windows' encryption: off in the clones, on in one machine** (Sam, December 26, 21:31). "Windows only" has it off, so cloning it can't bring up the recovery key. The machine from December 26 keeps it on. It gets each update, so Restart into Windows is tested with encryption on every time, without waiting for it again. Sam took the snapshot "Encryption on" on December 27, before updating to 0.7.3. Never clone that one. From scratch with encryption on: once before dual boot goes public, and once before February 1

## Moved to when Sam says yes: the website

- [ ] **A page with videos, "See it run"** (Sam, December 30). The page is online since December 31 with his yes: 28 seconds, filmed with a camera (`site/see-it-run.html`). Still to come: the startup in one piece, a game, and short clips. First the real startup of his desktop in one piece without cuts, then short clips from OBS, one thing each. Under 25 MB a clip. Say what PC it is and that he built it in the spring of 2020 (the last part was ordered on March 20)
- [x] The new picture for Switching. On the website since 10:44 PM on December 30, with his yes. The picture he sent had Microsoft's logo and wallpaper in it, which need a license, so the left window shows our own window sign, the word Windows and settings switches (the sign was Sam's idea)
- [x] The new home page: Framewraith OS, "Familiar desktop. Your rules.", and why it exists. On the website since 10:31 PM on December 30

- [x] A new top picture for Under the hood, with movement (Sam, December 30): an engine bay made of computer parts. His picture. On the website since 10:16 PM that evening. The one with the lights off is made from the same picture (`top-hood-off.webp`), so both line up

- [x] A page with shortcuts and tips, `site/shortcuts.html` (Sam, December 30), with his picture. On the website since 10 PM that evening. When 0.9 is public, "Coming in the next version" on it moves up into the rest, and History, the plan on the home page and the answers about monitors, games and Homebrew change too

- [x] The pages for work and for power users, their two cards on the home page, and GitHub's icon at the top of every page (Sam's idea, December 28). Live since that evening
- [ ] **Pages for gaming, work and power users,** and three picture cards on the home page that lead to them (Sam's idea, December 28, after seeing Bazzite's website). The draft is on the branch `three-pages`. The gaming page gets real frame rates from his desktop first. He found the first draft too still next to Bazzite's, so the second one moves (neon, rain, a headline that changes)
- [ ] A short clip of a real game on his desktop, with the frame rate on screen, for the gaming page. The website needs `media-src 'self'` in `_headers` for it, and one file can't be over 25 MB on Cloudflare
- [ ] Ideas from Kodachi's website (read on December 28): check a downloaded ISO right on the page, without a command. Our download is 8.4 GB, so it has to read the file in pieces. And quotes from people who tried it, once there are real ones
- [ ] A way to write to Sam without a GitHub account (from the same review). Many Windows users don't have one. An address of its own on framewraith.com, not his private one. Needs his yes
- [ ] Facts about the project in a form search engines read (structured data), and Google Search Console, which needs Sam's sign-in
- [ ] Measure Windows and Framewraith on the same PC: memory, startup, one game. Then the home page can drop the numbers from other people
- [ ] A video of 60 to 90 seconds that shows the real desktop: start, the Hub, installing an app, a game, back to Windows. From a review Sam asked ChatGPT for on December 28. Recorded on his PC, together with the game clip. A file on our site can't be over 25 MB
- [ ] **Windows 11's install time next to ours** (Sam, December 28). Only with our own measurement: a new Windows 11 virtual machine in VMware on his desktop, same settings as Framewraith's, which took 5:41. Both timed from the click on Install to the first desktop. Found on the web: usually 15 to 25 minutes on an NVMe drive, and people who race it did Windows 11 in about 3 minutes. So never "the fastest"

- [x] A page for installing on a real PC, step by step with pictures: make the USB stick with Rufus, start from it, look around first, the page with the drives, "Use entire disk", Review and install, the first start (Sam's idea during his own install, December 28). Written from what really happened on his desktop, also the parts that were confusing. Only after his PC has started from its own drive. Live since that evening: framewraith.com/real-pc
- [ ] `www.framewraith.com` opens nothing today, only the address without www does. A small change to the website settings

## Moved to after dual boot: the new look

**Sam's wish, December 26 at 21:09: the Hub in the next build, together with dual boot, if possible.** It starts once Windows' encryption has passed its test. What goes in the next build:

1. The dual boot fixes from "Moved to the next small build, before his desktop", and the desktop that looks frozen
2. The new look and the name Framewraith Hub on every page of the window
3. The startup menu with our logo, only if the signed startup file can show it with Secure Boot on. If not, the plain menu stays for now and Sam hears that before the build

4. **The new Updates page, search, and the real numbers on Your PC** (Sam asked on December 26 at 21:11 to have these in the next build too). Checked in the code: our background check already asks the server about the newest system without downloading it, so "0.7.3 is available, you have 0.7.2" can work. The build has to write its version and short notes on the system image for that. Not checked yet: the exact download size, and how fine the progress can be. Everything under "Look first, then ask" and "When you were away" goes in
   - The old update window stays reachable until the new page has done a real update in the test, from one version to the next. A broken Updates page would cut people off from the fix for it

5. **Small things that touch the same pages anyway** (Sam asked on December 26 what else fits without overloading the build). Only words, cards and icons, nothing in how the system starts or installs:
   - Repair in plain words, and only one "Go back"
   - The WinBoat card says it needs a Windows license
   - Two new cards: GitHub Desktop, and a scan app (Skanpage). Both are on Flathub, seen on December 26. Add them to the daily check
   - Help: take the DVD or USB stick out before turning Windows' encryption on, a Bluetooth keyboard doesn't work in the startup menu, and where C: went
   - WhatsApp's logo on its card
   - Desktop icons in Sam's order, with the new name Framewraith Hub

6. **The installer window can be moved and minimized** (Sam again, December 26, 21:25), with its title bar and our icon. It's in this build because he installs from the ISO this time anyway. If Firefox's hidden title bar can't be brought back safely, it waits, and he hears it before the build

Order while building: 1 first, then 2, 4 and 3, each with its own test. What isn't solid in time moves to the build after, and Sam hears it before the build starts. Not in this build, because each needs its own careful test: the installer's Cancel button (0.8), drivers and Bluetooth, Windows apps in their own windows, the Rescue USB.

The design for Welcome (Sam had ChatGPT make it, December 26):

- [x] **The Your PC page as in the design:** [picture](design/your-pc.png) and [notes](design/your-pc-notes.png). Three tiles on top (System, Storage, Updates) with this PC's real numbers, "PC tools" under them, short descriptions, a picture on each card, Back and "Finish setup" at the bottom. The order: Windows, backup, hardware monitor, drive speed. Our own window picture in place of Microsoft's logo
- [x] **The question before Windows starts:** "This starts Windows once. Your usual startup choice stays the same.", with a green button that says Restart into Windows
- [x] **A search field in Welcome,** "Find a setting or tool". It knows Windows words, like Task Manager, and takes you to the right place without running anything. The largest piece. If the title bar can't hold it, it goes above the list on the left
- [x] The list on the left and the page scroll separately, and Show at login and the bottom row always stay visible. Check at 1280 x 720, at 150% and with only the keyboard
- [ ] Sam may have ChatGPT design more pages. Save each one in `docs/design`, and make them all with the same parts
- [x] **A good-looking startup menu, with our logo** (Sam asked on December 26, with a picture of 0.7.1's plain green one). A still picture behind it, the logo, the name, and clear lines: Framewraith, Windows, PC settings (now "UEFI Firmware Settings"). No GRUB version on top, and the countdown stays. **The design is made:** [picture](design/startup-menu/preview.png) and [files](design/startup-menu). It works in a plain GRUB without Secure Boot, not tried in Framewraith. In this order:
  1. **Done, and it's good news** (December 26): Fedora's signed startup file (grub2-efi-x64 2.12-84.fc45) has all five parts a theme needs: `gfxmenu`, `gfxterm`, `png`, `jpeg` and `font`. The automatic test looks at the one in our own system too
  2. Try the theme in the virtual machine with Secure Boot off and on, and with an update in between. Fonts from outside were refused with Secure Boot in [Fedora's bug](https://bugzilla.redhat.com/show_bug.cgi?id=2144113), so the words may have to be part of the picture
  3. If anything is missing or fails, the plain green menu comes up by itself. A PC that doesn't start is worse than a plain menu
  4. Then Sam's laptop and desktop: real screens have other sizes than VMware
- [x] **All pages of the window in one new design** (Sam, December 26): ChatGPT draws them, and the name on them is Framewraith Hub
  - **Done: Start and Updates** ([pictures and rules](design/hub-round-1), page 8 has the rules), **and "Your PC"** with its "Restart into Windows?" question ([picture](design/your-pc.png)). Round 1 sets the look for all pages: Inter, the colors our window has now, the title in the middle. Suggested to Sam, it's closest to what we have. The search box and the Back button come from "Your PC"
  - An [earlier Updates design](design/updates) has three things worth keeping: "Last updated" with the time, the version that "Go back" returns to, and "Available after restart"
  - **Done: Appearance, Browsers, Apps, Games, Privacy & Security** ([pictures and notes](design/hub-round-2)). Every title and button of today's pages is in them, checked against `pages.json`. While building: mark the network that's on under the firewall (the design marks none, because the pictures we gave it didn't either), and give apps their own color icons like on Updates
  - **Done: the 7 long lists** ([pictures](design/hub-round-3), page 9 has the rules, page 10 has plainer wording). One design for Virtual machines, Help, More apps, Streaming, Manage, Tweaks and Repair. Build the rows from the real list, never from the pictures
  - **Four rows in the pictures of round 3 aren't in Framewraith:** Antigravity (AI) and "Move to the stable update track", "Move to the testing update track" and "Move to a 'verified' image" (they move a PC to Bazzite's own system). The build leaves them out. They're drawn because the example pages given to ChatGPT were made from Bazzite's list before that step. Skip their plainer wording too
  - The plainer wording on page 10: check each line against what the button does. "Your Windows drive appears separately" is only true with Windows on the PC
  - Missing in the Updates design: a button that updates all apps at once. We have that today, so keep it, next to "App updates"
  - Start has new sentences under the three choices. Check that they're true before using them, also "only starts when you open it": Games has a switch that starts Steam with the PC
  - Building Updates needs the version, date, size and notes from the system image, and the real progress. Check first that we can get them (see "Look first, then ask"). Building the look comes after dual boot
- [x] **Welcome becomes Framewraith Hub** (Sam said yes on December 26, because it does far more than welcome people). It changes everywhere at once: the start menu, desktop, window, messages, Help, installer texts, the startup menu's message, website and guides. The first steps still say "Welcome to Framewraith", and searching for "Welcome" still finds it. In the code it's "@DISTRO@ Hub"

## Moved to after the new look: drivers, so it works right away

Sam, December 26: people shouldn't have to worry about drivers when they switch. Dual boot first, then looks, then this. The one exception is his own desktop: its Wi-Fi has to work before he dual boots there.

What we found on December 26 ([linux-hardware.org](https://github.com/linuxhw/Trends), about 7,100 Linux PCs, December 2025). Windows users aren't in it, so it's a guide, not the whole market:

- Wi-Fi: Intel 44%, Realtek 18%, MediaTek 12%, Qualcomm 9%, Broadcom 7%
- Network cable: Realtek 55%, Intel 28%
- PC makers: ASUS 18%, Lenovo 14%, HP 11%, Dell 9%, Gigabyte and MSI 8% each, ASRock 4%
- Linux keeps drivers in the kernel, so a new kernel matters more than a large ISO. Ours was 7.3.9 on December 26. MediaTek MT7902 (many ASUS laptops) needs 7.1, MT7927 (new ASUS and Gigabyte boards) needs 7.2

**What our own system said (0.7.2, kernel 7.3.9, December 26).** This looks up each chip in the installed system. It doesn't prove that a chip works, only that its driver is there:

- Network cable: a driver for all 15 chips we looked up, 10 Gbit included
- Wi-Fi: a driver for the Realtek, MediaTek and Qualcomm chips, and Intel from 3168 to Wi-Fi 7. MT7902 and MT7927 are covered, with their firmware files
- Graphics: Intel and AMD, old and new. Nvidia's driver 620.85.02 is in
- **Broadcom Wi-Fi: the drivers are there, but both kinds are switched off.** Broadcom's own package blocks the free ones (`brcmfmac`, `bcma`, `b43`), and Bazzite blocks Broadcom's (`wl`). So no Broadcom Wi-Fi card works by itself. The first test said "ok" there, and that was wrong
- Intel 7265 and 8265 and the ASIX AX88179 cable adapter have their drivers too. The first run said no, because the test asked in the wrong way
- Printing: CUPS, the search on the network, USB printers without a driver, HP's drivers, brlaser for Brother lasers, Gutenprint and Samsung's are in and ready. 10,787 printer models in the list. Scanning over the network is in too, and so is KDE's Printers page (`plasma-print-manager`)
- Not in: Epson's own driver (`epson-inkjet-printer-escpr`) and KDE's scan app (Skanpage)

- [x] **See what our own system knows.** The second run is the one that counts: 74 chips looked up, 68 with a driver that starts by itself. The other 6 are all Broadcom Wi-Fi, switched off
- [ ] **Sam's desktop:** board model and Wi-Fi chip from Device Manager, checked against our system before he installs. Then start the ISO on it without installing, and see if Wi-Fi, sound and Bluetooth work
- [ ] **Try before installing:** a check in the live welcome window that says what works on this PC: Wi-Fi, cable, Bluetooth, sound, graphics. In plain words, before anything is erased
- [ ] **Older Broadcom Wi-Fi** (older HP and Dell laptops, and Macs). Every Broadcom driver is switched off, see above. Bazzite's command `ujust configure-broadcom-wl` should turn one on, but people report that it didn't help on some Macs. Turn on the right one by itself, only on PCs with that chip. Then try it on a real one
- [ ] **Older Nvidia cards: GTX 900 and 10 series.** Our image has Nvidia's new driver, for GTX 16 and RTX and up. Bazzite has another image for the older ones. Decide: a second image, or say it clearly before installing
- [ ] **"Get drivers" page, like Windows Update:** looks at the PC, says what's missing, and offers what can be added. Linux can't fetch any driver from the web the way Windows does, because most are already in the kernel. What can be fetched: firmware updates for the PC and its parts (fwupd, Dell, HP and Lenovo take part), the Broadcom driver, printer drivers. Never from an unknown website
- [ ] **Bluetooth as easy as on Windows** (Sam, December 26): mice, keyboards, headsets, controllers. It's in the system already (Bazzite turns it on, and KDE has the window for it), but no person has tried it on Framewraith. Test on a real PC: pair, restart, sleep and wake, and type the password on the login screen with a Bluetooth keyboard. Then an "Add a device" button in the Hub and near the clock
- [ ] **Bluetooth in both systems without pairing again.** Every dual boot PC has this problem: a device keeps only its newest key, so pairing it in Windows breaks it in Linux and the other way round. Projects like [bt-dualboot-sync](https://github.com/Dm1stry/bt-dualboot-sync) copy the key from Windows to Linux. That only reads the Windows drive, which is our rule. It can't work when that drive is locked with BitLocker. Offer it as a button, never by itself, and look at the project's code first
- [ ] **The startup menu can't use a Bluetooth keyboard,** because Bluetooth only starts with the system. Keyboards on a cable or with their own USB receiver work there. Say so in the dual boot guide. Framewraith starts by itself after 10 seconds anyway, and Restart into Windows needs no keyboard
- [ ] **A "Mice, keyboards and headsets" page:** show the right app for what's plugged in. Logitech: Solaar. Many gaming mice (Logitech G, SteelSeries, ASUS and others): Piper. Razer: OpenRazer, Bazzite has a recipe. Lights: OpenRGB, already on the Games page. Headset battery and sidetone: HeadsetControl. The makers' own apps (G Hub, Synapse, iCUE) don't exist for Linux. Check each app and its list of devices before adding it
- [ ] Bluetooth sound: LDAC and AAC come with Fedora, aptX doesn't. The microphone lowers the sound quality on most Bluetooth headsets, and Bazzite has a switch for that. Put it in plain words on the page
- [ ] **Printing over Wi-Fi, without looking for drivers** (Sam, December 26): HP, Brother, Canon, Epson. Printers from about 2010 on that can do AirPrint, Mopria or IPP Everywhere need no driver: the PC finds them by itself on the network. Our firewall lets that through on a public network too (it allows "mdns"). Test it with a real printer: print, scan, and after a restart. Help already says how to add one
- [ ] **Older printers,** mostly Brother lasers like the HL-L2300D: people on Bazzite had to install Brother's own file by hand. brlaser is already in (0.7.2), and it's made for lasers like that, so try that first. Worth adding: Epson's driver and a scan app. It has to work without a terminal
- [ ] **No internet at all?** Say so and offer the way out: a phone by USB cable shares its internet, and works like a network card
- [ ] Fingerprint readers: the second most common thing without a driver in those numbers. See which ones work, and say it honestly
- [ ] A page on the website: what works, what doesn't, tested by whom

## Moved to a later version: Windows apps in their own windows, like VMware's Unity

Sam's idea, December 26: Outlook, Acrobat and other apps that don't exist for Linux, next to Linux apps on the same desktop. "Then it really makes it compelling for people to switch."

What we found that day:

- It exists, and we already offer it: [WinBoat](https://github.com/winboat-org/winboat) on the Virtual machines page. A real Windows runs hidden in a virtual machine, and each app gets its own window through Microsoft's own remote app feature. Still a beta. [WinApps](https://github.com/winapps-org/winapps) does the same with more to set up by hand
- **Nobody has tried it on Framewraith.** It's also on the list of things never tested
- VMware took Unity out of Workstation with version 17.6
- Kubernetes and OpenShift can run a Windows virtual machine too, but with the same KVM underneath that WinBoat uses. They're made to run many machines on servers. On one PC they only add memory use and moving parts
- Wine doesn't cover it: Microsoft 365 doesn't run in it reliably, and CrossOver stopped supporting Office with version 26. Wine and Bottles stay the first choice for smaller programs, because they need no Windows and no license
- The limits: a Windows license, WinBoat asks for at least 4 GB of memory, and 32 GB of disk, no real graphics card inside it, so no games and no heavy 3D or video work

- [ ] **Try WinBoat on a real PC:** install it from our page, then Outlook, Acrobat Reader and Word. Time the first start, see how it feels, how much memory it takes, and if printing, copy and paste and files work
- [x] Our WinBoat card didn't say that it needs a Windows license. Only the page in More apps does
- [ ] **One click for the whole thing,** if it's good enough: check if the PC can do it, say what it needs, set it up in our own window without a terminal
- [ ] Windows apps in the start menu and a double click on a file that opens in them
- [ ] It stops by itself when no Windows app is open, so it costs nothing during a game
- [ ] **One "Open this Windows app" helper** that picks the way: a Linux version when there is one, then the website, then Bottles, and WinBoat only when nothing else works
- [ ] **Ready-made Windows apps, like ThinApp did it** (Sam, December 26): install an app once on a clean system, pack it with its DLLs and settings, and it opens on other PCs without an installer. ThinApp itself is no help: it needs Windows underneath, and its newer packages didn't run in Wine (reports from 2010 and 2011). The Linux way is a Wine folder with the app in it, packed with the exact Wine version it was tested with. CrossOver does this as .rpm and .deb, and flatpak-wine-runtime as a Flatpak. It only helps for apps that Wine can run, so not for Microsoft 365. First try: one free app, packed on one PC and opened on another. Only pack what the maker allows us to pass on, or let the package fetch the maker's own installer
  - **Notepad++ is the first one to pack.** Tried on December 26 in the work session, not on Framewraith and not packed yet: the portable 8.9.9.1 with Wine 9.0 opened in about 2 seconds, and a typed line was saved. The Wine folder took 690 MB, so one shared Wine for all apps is better than one each. It's free software, so we may pass it on
  - **Adobe Acrobat Reader is the second one to try.** Reports disagree: a guide says it works with Wine 11.11, WineHQ's own page says it wouldn't install with 10.2. Adobe wants an agreement from anyone who hands Reader out, so the package has to download it from Adobe. Adobe makes no Linux version
  - Acrobat Pro: try it in WinBoat, not Wine. We found no report of it working in Wine
  - Visual Studio: WinBoat too. Newer versions are rated "will not install" in CrossOver on the Mac. Visual Basic 6 had limited success in old tests
  - Not needed: GitHub Desktop and Visual Studio Code have Linux versions (GitHub's is made by volunteers, on Flathub). VS Code is already on our list. Add GitHub Desktop there
- [ ] Say it honestly on the website: which apps work which way, tested by us

## Moved to a later version: Framewraith on the Rescue USB

Sam, December 26: someone whose Windows can't be saved, or who doesn't want it anymore, should be able to go to Framewraith from the same stick. The work is in the [Rescue USB](https://github.com/esoheil-afk/rescue-usb) project. Its own hardware test comes first, and Framewraith's first tested final version.

The safest way we see: the Rescue USB doesn't install anything itself. It gets the ISO, checks it and puts it on the stick. Then the PC restarts into Framewraith's own installer, the one that gets tested. People make the Rescue USB with Ventoy, so a second ISO on the same stick shows up in its menu.

- [ ] **A menu entry on the Rescue USB: "Replace this system with Framewraith (free Linux)".** One page: what it is, what it can't do, the website. An entry from the same author, no pop-up and no banner, because the Rescue USB promises no ads
- [ ] **Before that, in this order:** is the drive healthy? Offer to copy the files off first. Say plainly that installing erases the drive, or can go next to Windows once dual boot is public
- [ ] **Get the newest version by itself:** one small file on framewraith.com with the version, size, link and SHA-256. Signed, like the Rescue USB's online scripts: a checksum from the same website only finds a broken download, not a swapped one
- [ ] Is there room? The ISO is almost 9 GB and the Rescue USB about 2 GB, so a 16 GB stick is close to full. Check before the download, go on after a lost connection, and clean up a failed one
- [ ] Say on the Rescue USB page which Ventoy to get: Bazzite's guide asks for 1.1.18 or newer for systems based on Fedora 45, and ours is one ([guide](https://docs.bazzite.gg/General/Installation_Guide/install-guide/), read on December 27)
- [ ] **Try Framewraith's ISO from a Ventoy stick on a real PC,** with Secure Boot on and off. Never tried. Everything above depends on it

## Moved to a later version: more testers

- [ ] **A gamer who tries it on a strong PC and shows it to people** (Sam, December 28). His own card, a Radeon RX 400/500, isn't made for high frame rates
- [ ] **Show that games run, instead of comparing with Windows** (Sam decided this on December 29, it replaces the comparison planned before). The Gaming page gets a clip and the numbers of each game, with his hardware next to them: an older PC, so people know what to expect. Never write that it's as fast as Windows, because that isn't measured. A comparison can come later, maybe with a better graphics card
  - The Gaming page is live since December 29, with Tomb Raider's numbers and two photos. The clips of Tomb Raider and DOOM are on it too
- [ ] Get listed where people look for distros (Sam asked on December 29): DistroWatch has a form and a waiting list, DistroSea lets people try a distro in the browser. With 1.0, not with the beta. Ask DistroSea first if a system this big works there
- [x] A second game: DOOM from his library, a Windows game through Proton. Works, December 29
- [ ] Maybe a racing game with a benchmark after that
- [ ] **A search on the website** (Sam asked on December 29, only if it's useful. It is: 15 pages, and the answers are spread over them). A magnifying glass in the top bar on every page, results while typing, with the page and the section. A script makes the word list from our own pages, so it can't get old, and a test checks that. It runs in the visitor's browser: nothing is sent anywhere, and `_headers` stays as strict as it is. The app search on Compatibility stays. Not a sitemap page: the menu has every page, and `sitemap.xml` is there for Google
- [ ] A YouTube channel (Sam, December 29: after the website). First videos: about a minute each of Tomb Raider and DOOM from his recordings, then the 60 to 90 second desktop video. He makes the channel himself
- [ ] People can send in a video of their own PC (Sam's idea, December 29). Think about how, without an account and without collecting data

Sam tests alone, December 26. More PCs find more bugs.

- [ ] **"Test it on your PC" page on the website:** start from the stick without installing, look at five things (Wi-Fi, sound, Bluetooth, screen, sleep), send the result. Ten minutes, nothing gets erased
- [ ] A button in the live system that fills in the report: PC model and chips, no names, serial numbers or addresses. The person reads it before sending
- [ ] A list on the website: which PCs were tested, by whom, what worked. Good and bad
- [ ] Ask for testers when 0.7 is public, and start small, with 5 to 10 people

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

## The way to 1.0 (Sam, December 28)

What's heavy and needs the most testing comes first, looks come later. Small builds, so when something breaks we know where it came from.

| Version | What it is | How Sam tests it |
|---|---|---|
| 0.8 | Safety, speed and the installer | One new install |
| 0.8.1 | Things people do every day: copy and paste, drives, apps, antivirus | One update, no new install |
| 0.9 | Looks and comfort | One update |
| 0.9.1 and up | Every change gets its own number (Sam, December 30) | One update each |
| The last 0.9 number | Release candidate: only fixes from here on. Real PCs, real games, other people | One new install from the USB stick |
| 1.0 | February 1, 2027. The release candidate with its fixes | |

Whatever can't be finished and tested in time moves to after 1.0. The date stays, the list gets shorter.

**On the website for 1.0:** it says that few people have tested it so far, and to try it in a virtual machine or on an older PC first, with a backup, before it goes on the main PC.

## In 0.8

**Sam said yes to the build on the evening of December 28,** after his first real install. He updates his desktop to it. The lines he can see for himself come first. "Tested here" means with our own checks, not on a PC.

After an update:

- [x] "Your PC" and About this PC say the same memory (64 GB), and "Your PC" and the side panel say the same free space. On his desktop it was 63 and 66, and 983 GB and 915G
- [x] About this PC shows the graphics card's own name, like "AMD Radeon RX 580", and not all seven that share a number
- [x] The side panel says whose heat it is: Heat (CPU) and Heat (GPU)
- [x] The side panel shows the processor's speed in MHz, of the fastest core, and its use with a decimal under 10%
- [x] (built, first start not measured yet) The index of help pages took 11 seconds on the first start, and 21 in 0.7.4. Make it while the system is built, or later when the PC is idle

- [x] The logo on the Gaming and Work wallpapers and on the sign-in screen sits lower, so a wide (21:9) monitor doesn't cut it off (Sam's desktop, December 28). On an even wider one (32:9) it still would
- [x] "Saving to the disk" in the side panel, where it said btrfs-transaction

Only with a new install, because it comes with the ISO:

- [x] Desktop icons on a new account in Sam's order, from his own desktop: This PC, Documents, Network, Framewraith Hub, Get your Windows apps, Settings, Recycle Bin. An account that exists already keeps its own order
- [x] Every drive says what's really on it: "Windows is on this drive", "No Windows found, but it has something on it" or "Empty". The installer's own "Currently installed: Windows" is gone, in the list and on the page
- [x] "Use entire disk" is the choice from the start when Windows is on another drive, and never on a drive that has Windows or a locked part. A choice made by hand stays. Review and install still says what gets erased before anything happens
- [x] No warning about another Linux because of HackBGRT, and plainer words when there really is one
- [x] Windows is in the startup menu from the very first start
- [x] A better guess of the time left. It said 7 minutes with a little over 4 to go
- [x] (built, not measured in a real install yet) Copy the apps while the system is being put together. Could save about a minute

The build itself:

- [x] **Start and check each weekly system before PCs get it** (works on `next` since December 28: installed on a disk, started, signed in, ten checks passed, 22 minutes in all. It comes to `main` with 0.8) (Sam asked on December 25 for everything that keeps the project alive by itself). Save the weekly build under a waiting name, start it in a virtual machine, sign in, and only then give it to PCs. If it doesn't start, PCs keep the one they have, and the Tracker says so. Try it on the test branch first: a mistake in this one could stop all updates
- [x] List everything that starts by itself, and turn off what most people never use until they need it. Listed on December 28: a later start takes about 14 seconds in GitHub's machine, and no single service that could go takes more than a second
- [x] Look at the [Security page](https://framewraith.com/security) before the build: 0.8 takes the newest Bazzite, and says in its notes which serious ones on that list it fixes (Sam, December 28). Looked at on December 28: a fix is out for 13 of the 14 serious ones. The build takes what Bazzite and Fedora have that day, and the page checks 0.8 by itself once it's public

## Moved to the next version with a new installer

- [ ] **A Cancel button while it installs** (Sam, December 26), so nobody has to turn the PC off by hand. It asks first, then stops, takes away the parts it made and goes back to the live desktop. No restart. The warning has to be honest: what was on that drive is erased in the first seconds and can't be brought back, so Cancel leaves the drive empty. Next to Windows on the same drive, it only removes our own new parts. It never touches another drive. Test it in every step, also that installing again right after works, and with a startup entry already written
- [ ] Find out what takes the installer up to 48 seconds to open, and start loading it earlier. 0.7 only makes the wait look alive
- [ ] Setup and apps still take longer than in 0.4 (1:27 and 2:02, against 0:50 and 1:34). Find out why before changing anything
- [ ] Find out if reading the ISO or writing small files holds the copy back

## Moved to the tests of 0.8 and later: which PC gets what

- [ ] Sam's desktop **updates** to 0.8, no new install (his decision, December 28). It has to be switched to the test version once, because it follows the public one
- [ ] 0.8's installer changed a lot, so it needs one new install on a real PC before it goes public: his second PC, an older workstation with two Xeon processors. First find the exact model. Framewraith needs UEFI, and HP's Z800 from 2009 doesn't have it
- [ ] The next new install on his desktop is the release candidate, the last 0.9 number

## In 0.9.4

The Security page by itself, so Sam can try it on January 1. His go-ahead came at 9:07 PM on December 31.

- [x] **Security as its own page in the Hub** (Sam, December 31). Today there is "Privacy & Security", but the antivirus, the VPN, the ad blocker and the security lab are hidden behind "More tools" at the bottom, and the password managers are under Apps. Sam didn't find them. One page called Security, with everything in sight: how protected you are, firewall, antivirus, VPN, privacy, passwords, and the security lab with its Kali tools. The password managers stay under Apps as well. The search still has to find the old words
- [x] Six buttons at the top of that page: Firewall, Antivirus, VPN, Privacy, Passwords, Security lab. Each goes to its part
- [x] The Kali Linux tools open with one button. The first time it gets them, and then a list says what each one does
- [x] The old page name still opens the new page, and the search finds "antivirus", "defender", "kali" and "nmap"

## In 0.9.5, January 1: the rest of the plan (Sam's yes, December 31, 4:58 PM, and January 1, 11:32 AM)

It was called 0.9.4 until the evening of December 31. Every build has its own number, so the later ones moved up by one.

- [x] **The six buttons on the Security page stay in place** while the page moves under them, and the part you're at is marked in green (Sam, January 1). In the code, seen in a drawn window only
- [x] The first line in the Hub says "A free gaming desktop that feels familiar if you come from Windows". Proposal: "Familiar desktop. Your rules.", like the website. Sam's yes on January 1
- [x] `nmap` runs in the Kali box without an extra word (Sam, January 1: it stopped with "Operation not permitted"). In the code, not tried in a real box yet
- [x] Every tool on the Kali list started once in a real box (Sam, January 1). tcpdump can't work there and is out, nmap needed a fix, the other eight start
- [x] The Kali window without lines that look like a task ("Done. Open it with" is gone in the code): "To enter, run", "Done. Open it with", and Kali's own message below our list. Don't use `~/.hushlogin` for that message: the box shares the home folder, so it would change the PC's own sign-in too
- [x] The Mac layout's start menu, the logo in the top left corner, works, but Sam didn't see it (December 31). Make it look like a button: larger, or with the word "Menu" or "Apps" next to it. Try both and show him
- [x] In the Mac layout, the Hub has a line and a square for its window buttons, and other windows still have KDE's arrows. One kind for all, with the buttons on the left
- [x] **The terminal on the ISO says "Welcome to Bazzite Live ISO"** (Sam, December 31). It should greet people as Framewraith, in our colors and with plain words, like the terminal after the install. The window is called Konsole there, not Terminal
- [x] **Track while it installs** (Sam, December 31): the power mode goes to Track when the install starts, like during a game. Measure it on a real PC with and without: copying is mostly up to the drive, and unpacking up to the processor. A virtual machine can't show the difference, because the PC around it decides the speed
- [x] **The first screen of the ISO** (Sam, December 31): the welcome window can't be moved, and on a small screen it covers the side panel. Give it a bar to grab, or keep it off the panel. The panel there says "Version" without a number, and still has the plain look instead of the gauges
- [x] **The questions of Go back in our own look** (Sam, December 31: the purple question mark should have the Framewraith logo). KDE's own window asks them today, with an orange triangle, a purple question mark and small buttons. Same for every other place that uses `kdialog`. Our small window (`small_window` in the Hub) has the bar and the buttons already
- [x] **Two code editors on the Apps page, VSCodium and Visual Studio Code** (Sam, December 31). VSCodium first: the same editor without Microsoft's tracking. The card of Visual Studio Code says in plain words what's different, also that it comes with an AI assistant, because our rule is that nobody gets AI without asking for it. A test keeps that word off our pages, so change the test for this one card on purpose. Look at first: where the "More apps" page gets it from today, and which package of Visual Studio Code is best (Flathub's isn't made by Microsoft)
- [x] The Mac layout's button says "Menu" (Sam picked it over "Apps"), the bar is a little taller, and the date is next to the time
- [x] The Hub's window buttons move to the other side right away when someone picks another layout
- [x] The button on the Updates page has the number: "Go back to 0.9.4"
- [x] **Fortnite without commands** (Sam, January 1): the card on the Games page opens our own window. It shows the ten checks in plain words, sets the startup settings with one button, offers the restart, and can undo it. Bazzite's `ujust check-anticheat` does the work. Seen in a drawn window only
- [x] **Epic Games Launcher on the Games page** (Sam, January 1). The first click gets Epic's own file and puts it in the start menu. Not tried with the real download yet: a session can't reach Epic's server

What to know about these:

- Someone who has the Mac layout already keeps it as it is. The new bar and our window frame come when they pick Mac style again
- The ISO's side panel shows the version now. It has the plain look on a small screen, like in VMware. Look at it again on the next ISO
- On Sam's desktop the launcher is in his own folder already. Our button doesn't know that one and gets its own copy. Delete the first one after that
- The frame rate card on the Games page says that Fortnite has its own counter (Sam tried the shortcut on January 1)
- **In the code since January 1: the version in the startup menu, on every start** (Sam, January 1: with the number it's "working great"). The system's own names have it on the first start after an update, then ours replace them. Ours can read the version of each installed system, like the Go back button does
- **For 0.9.6: the Fortnite window and "How protected am I?" can be made bigger** (Sam, January 1), and all ten checks fit without scrolling. In the code, seen in a drawn window only
- **For 0.9.6: OpenRGB is a normal app, from Flathub** (Sam, January 1). Install, Open, Uninstall and updates work like for every other app, without a terminal and without Gear Lever. Whoever still has the old file gets Open. In the code, with a test. The app itself works on Sam's desktop, also with the Fortnite settings on, and the Effects part comes with it. The Hub's card isn't tried yet.
  - Why: Bazzite's recipe downloads a file, opens Gear Lever and deletes the file when that command ends. With Gear Lever open already, that's right away, so the second click on Install hangs on "Installing..." forever PowerShell's card always says Install too, and clicking it again updates it. Find better words for that one
- **For 0.9.6: the lights go on when OpenRGB is closed, and after a restart, without any setting to find** (Sam, January 1: "these should be done by default, users will have hard time figuring all of that out"). Installing it in the Hub turns on four of OpenRGB's own settings: Minimize on Close, Start at Login, Start Minimized, and loading the profile "My lights" at the start and after sleep. What somebody picked stays. In the code, with a test. Going on after closing and coming back after a restart are both seen on Sam's desktop, with the settings made by hand. Still to see: the Hub doing it
  - Opened a second time, it ran twice and the lights flickered (Sam, January 1). Now the start menu and the Hub go through `open-lights`: it brings the window back, or clicks Show/Hide in the icon's menu. Tried here with a real icon and menu, not with OpenRGB itself. The start menu gets it when OpenRGB is installed from the Hub, or opened from there once
  - What nobody can do for them yet: saving the profile. OpenRGB's window for that has nothing ticked at first. The Lights page should do it with one button
- **For 0.9.6: devices that only a newer OpenRGB knows, like Sam's water cooler** (January 1). Fedora's permission list is older than the app on Flathub. `tools/openrgb-rules.py` makes the missing part from OpenRGB's code. With a new OpenRGB, run it again. Once Fedora catches up, delete both
  - The list works: with OpenRGB's own full one the cooler shows up on his desktop. Ours has another name, because OpenRGB warns when 60-openrgb.rules is there twice. **After he has 0.9.6, he deletes his:** `sudo rm /etc/udev/rules.d/60-openrgb.rules`. Then the cooler has to be found with ours
- **For 0.9.6: Epic's launcher installs without a terminal** (Sam, January 1, 4:20 PM: it opened "that screen", and a window would be more like Windows). The card works like every other app now: Install, a bar with percent, See why when it fails, then Open and Uninstall. Tried here with a made-up file, not with Epic's
- **For 0.9.6: Epic's own picture on the card** (Sam), from the launcher on the PC, so it comes after installing. Fortnite's too, from the shortcut that Epic's launcher puts on the desktop. We ship neither
- Fortnite's shortcut names the launcher's file by its full path. Somebody who moves or deletes that file has a dead icon. Sam's pointed at his first copy in Downloads. Changed to the Hub's copy on January 1, and the game starts. The first copy was still running then. After a restart with only the Hub's copy it starts too (4:50 PM)
- **For 0.9.6: a switch to start Epic with the PC** (Sam), off at first, and only there when the launcher is installed. It writes the same file as the launcher's own switch, "Run launcher on startup": `~/.config/autostart/epic-games-launcher.desktop`, with `--autostart` (seen on his desktop, 4:41 PM). `--autostart` keeps the window closed, only the icon near the clock is there (after a restart, 4:49 PM)
- Still with a terminal: PowerShell, WinBoat, the virtual machine setup. They ask for a password or a choice, so each needs its own window
- **For 0.9.6: "Restart into the BIOS" at the top of Repair** (Sam, January 1). Bazzite's tool for it was there, as "Restart into the PC's own settings" and in a terminal. Now it has the name people look for, asks first in our own window, and searching for BIOS or UEFI finds it. Not seen on a real PC yet
- Track went back a little late after one game (Sam, January 1, 5:10 PM). He tried it again at 5:17 PM and it works right. Nothing to change
- **The mail to Epic goes out when the version with the Fortnite window is public** (Sam, January 1). To linux-gaming@epicgames.com, from sam@framewraith.com, and Sam sends it. It asks about being listed and about Fortnite's icon. The text is written. Aim for Tuesday, January 12, if 0.9.6 is public by then. Sam pays for Workers Paid (his yes, January 1). Correct before sending: the Hub already shows the icons that the launcher puts on the PC, so ask if that's okay, and if they may be on the website
- [x] **The license is the GNU GPL 3.0 or later** since January 1, with Sam's yes (7:48 PM). On GitHub and the website. PCs get the license files in `/usr/share/licenses/switchkit` with the next build
- **The arcade on the gaming page** (Sam, January 1, "for later"): simple game scenes on the screens of the cabinets in place of the starbursts, so nobody thinks of slot machines
- **ONLYOFFICE has other window buttons** (Sam, January 1, with a picture): an arrow down and an arrow up. It draws them itself. Its own switch for it is `--system-title-bar`, which writes `titlebar=system` in its settings. In the code for the next build, for new installs. Who has it already starts it once with that word. Not seen yet: how it looks, because its row with tabs then sits under our bar
- [x] **ONLYOFFICE's AI tools** (Sam, January 1, "not a bad thing"): they aren't installed. It asks, with "Maybe later" and "Don't show me ONLYOFFICE AI Tools", and after that both buttons are gone on his PC. Said on the website since January 1. Not in the Hub, because the Hub never mentions AI (a test checks that)
- **Icons of the streaming services** (Sam asked again on January 1). His rule from December 27 stands until he changes it: no logo without permission. The rows install a community launcher and not the services' own apps
- The launcher looks for its own updates (Settings, About: Check now). Not seen yet: an update that really changes our file
- For Help: a black or blank launcher has its own fix, Settings, System, Use CPU rendering
- Track while it installs isn't measured yet. That needs a real PC

## Moved to later: the slow start in VMware

Sam, December 31, 9:07 PM: he isn't worried about it. He thinks it comes from his old virtual machine, updated since 0.7.3 and running on many snapshots, with Hyper-V underneath. The fresh machine without snapshots was slower than on December 26 as well (test log, December 31), so the snapshots don't explain all of it. It stays under the known problems on the website.

- [ ] Starting in VMware is slow again: more than a minute between the menu and the bar under the logo, on both machines (Sam, December 31). On December 26 it was 16 seconds. See if the faster start still does its work
- [ ] The startup screen crashed twice in the old virtual machine (`ply_event_loop_watch_for_timeout`). Look at what sets it off, and tell Fedora if it's theirs

## Moved to 0.9.7, 0.9.8 and 0.9.9: the order that counts (Sam's yes, January 1, 10:22 PM)

**Sorted again on January 2: the lists for 0.9.8, 0.9.9 and after 1.0 in ROADMAP.md count now.** The security score is the first thing in 0.9.8.

**Sam said yes. This order counts.** Where the older lists below say another version, this part is right. New with his yes: the security score moves up to 0.9.7, Geekbench is in 0.9.7, and Framewraith Shield comes after 1.0, in 1.1 or 1.2.

- **0.9.7, backup and recovery, moved to the front,** because it has to be in 1.0 and needs the most days of testing: one Restore page and "put system settings back" (both written), Pika Backup to a USB drive tested for real with a file brought back, a reminder for people without a backup, the page on the website
  - [x] **The Updates page says when this PC updated by itself** (Sam, January 2: his desktop was on for a while, and he couldn't tell). "Your PC got this update by itself today, 3:12 AM" while it waits for a restart, "Installed automatically" after it, and the same in Update history. It knows this only for updates from 0.9.7 on
    - [x] On his desktop, 0.9.5 said "Looking for updates" for a few minutes, and then 0.9.6 was ready. Most likely the automatic update was at work (a guess, no log). While that runs, the page now says so instead of "Looking"
    - [ ] Sam sees it on a real PC: if "Looking" still stays for minutes, get the log
  - [ ] Startup menu: "UEFI Firmware Settings" in plain words, like "BIOS settings" (seen on Sam's picture, January 2)
  - [x] **Deleted files show right away** (from Sam's test on January 2: he deleted one, emptied the Trash, and the page said "Nothing yet" until the next hour). The page now checks by itself when it's opened, not during a game. A check every hour stays
  - [x] **Earlier versions of files stay on for new installs, and people get told** (Sam's decision, January 2). A slide in the installer, and a switch on the last page of the setup (Your PC). For PCs that update it stays off until someone turns it on. The slide only shows with a new ISO
  - [x] Found before a build: with the Restore page's new parts, Your PC didn't open anymore. Fixed, and the test in the virtual machine now opens every page before PCs get a version
  - [x] **Start Epic with the PC works from the Hub too** (Sam found that it didn't, January 2, and wanted to keep the switch). Epic goes by `startOnBoot` in `~/.local/share/com.epicgames.eglv2/settings/app-settings.json` and only reads it when it starts. The Hub asks, closes the launcher, changes the startup file and that one line, and starts it again near the clock. Not while a game from Epic runs. If Epic renames the line, the Hub leaves the file alone. The other way round worked already, and the switches now look again each time the page shows
    - [ ] Sam tries it with the real launcher: does it close when it's asked, and do both switches say the same
  - [x] **Empty Trash was gray with files in it** (Sam, January 2, on his desktop). KDE's desktop goes by a note in `~/.config/trashrc`, and only KDE's own programs write it. `switchkit-trash.path` notices files from others and corrects the note. Not tried on a real PC yet. KDE should know about it too
  - [x] **The Restore page.** Written on January 1, not in a build yet, and nobody has tried it on a real system. Undo a mistake is now called Restore and has three parts: your files, settings, the system. The old name still opens it, and the search finds it
    - Settings: `libexec/switchkit/settings` compares `/etc` with `/usr/etc`, shows what differs in plain words with the newest on top, and puts one back after the password. What was there is kept in `/var/lib/switchkit/settings`, 20 times, with an Undo
    - Never on the list: accounts, passwords, drives, networks, printers, the PC's name and language, and our own privacy switch. Files that were added only show in the folders where guides tell people to put one, like `udev/rules.d`
    - **Refined the same night, after Sam's [design](design/restore/1.png):** clearer names and buttons (View changes, Restore, Remove), green around Restore, and Restore history. The question before it and View changes say what a setting affects
    - Restoring is all or nothing: if a step fails, everything goes back to how it was. Each file is compared after it's written
    - Undo doesn't bring back what could lock someone out: an administrator file with a mistake (checked with `visudo`), a sign-in file that's missing, that every program could change, or that needs a part this PC doesn't have
    - Left out on purpose: the design's "Display settings" in the history was only an example. Screens are set in KDE's own settings, and this page doesn't cover them
    - Other critical files, like the firewall's, aren't checked before Undo
    - [x] The test on GitHub printed what a PC that nobody touched shows: `modprobe.d/tuned.conf`, `tuned/bootcmdline` and `udev/hwdb.bin`. All three are on the list `NEVER` now, for the build after 0.9.7
  - [x] **Put back, then deleted within the same hour:** the version with the mistake came back (found by the virtual machine on January 2, in 0.9.6 and 0.9.7). Putting a file back now also saves it as the newest version. For the build after 0.9.7
    - [ ] Sam tries it: his `60-openrgb.rules` would be a good one, if it's still there
  - [ ] **Security score** (Sam: definitely before 1.0): OpenSCAP and Lynis, with version, date and the same test on plain Fedora. He sees the numbers before anything goes public
  - [x] Geekbench 7 on the Apps page. In the code, not seen yet. The free version has no offline results, so the card says that they go on Geekbench's website. Say it on the privacy page too when 0.9.7 is public
  - [ ] His Geekbench and Tomb Raider numbers on the website, with the age of the PC
  - [x] **Restore points, written on January 1,** not in a build yet and not tried on a real system. `libexec/switchkit/points`, a part of its own on the Restore page
    - Made by themselves before an app from the Hub, an app from Bazaar (its official hook, `before-transaction`), one of Bazzite's tools, and an update started on the Updates page. Apps within 10 minutes share one
    - Going back: system settings with the password, the desktop at the next sign-in (by `env/switchkit-point.sh`, because the desktop writes its settings again when it closes), and newer apps only when someone ticks them. How it was before that is a point too
    - Keeps 10 made by hand and 10 others. The system's part is in `/var/lib/switchkit/points`, where programs of the person can't change it
    - Not in it: a person's own files (the first part of the page), games, and accounts, networks and printers
    - Limits: an update that installs by itself in the background makes none, but the version before keeps its own system settings. An app that was removed isn't installed again, the page only names it. Apps installed with a typed command make none
    - [ ] Sam tries it: make one, change the wallpaper, go back, restart
  - **The idea behind it** (Sam): before an app is installed from the Hub, before an update, and with a button. Not for games. What goes in: system settings, desktop settings, the list of apps. The system itself doesn't need it, because the version before is kept, and an app from Flathub can't change system files. Find out how to do it for apps installed from Bazaar
- **0.9.8, everyday use:** Installed apps, download progress, the new antivirus app, PDF Reader, cloud storage and more apps on the Apps page, security or features on the Updates page, the test that settings stay
  - [ ] **Apps in a box on the Updates page** (Sam, January 2): the Claude app said that an update is available, and the Hub said that all apps are up to date. It only looks at apps from Flathub. Claude and ChatGPT have a box each, and `distrobox upgrade` updates it. Show them only for who installed one
  - [ ] Right-click on the taskbar, "Task manager" (Sam). Ctrl + Shift + Esc opens it already. See if KDE lets us add a line there without patching it
  - [ ] OneNote, Outlook and Canva as web apps with their own window
- **0.9.9, stability:** what the long tests find, no terminal for the rest
- **The long tests start now and run with every version,** not only at the end:
  - [ ] Long run (`memory-watch` is written and tested with made-up leaks, not yet on a real desktop): write down the memory of every program of ours and KDE's every few minutes for 3 days on Sam's desktop, and look for anything that only grows. Plus crashes from the system's log
  - [ ] Burn-in on his desktop: OCCT is free on Steam. First the hardware, so a bad memory stick doesn't look like our mistake
  - [ ] In a virtual machine on GitHub: stress-ng, full memory, many updates and going back, one after another
  - [ ] Sleep and wake, many times, on a real PC
  - [ ] The same benchmarks for every version, in a table: Tomb Raider, Geekbench, drive speed, startup, memory after startup
- **1.1, looks:** the start menu, the taskbar and the area by the clock, the Performance page, copy and paste with VMware
- **1.2, Windows apps:** WinBoat with one click, and ready-made Wine apps, Notepad++ first and Acrobat Reader second
- Two rules changed: after 1.0 each version has one topic (it was "no big additions"), and backup comes before everyday use

## Moved to 0.9.7: everyday use (Sam's yes to the split, January 1, 9:32 PM)

0.9.6 went out with the first half of its list. Every build has its own number, so the rest is 0.9.7 and backup is 0.9.8.

- [ ] What Sam finds while testing 0.9.6 goes first
- [ ] An Installed apps page with Uninstall
- [ ] Show how far an app's download is
- [ ] Something in place of ClamTk, which isn't maintained anymore, and "PDF Reader" as the name of the PDF app
- [ ] Copy and paste with VMware, both ways
- [x] "Put system settings back"
- [ ] The test that an update never changes a setting someone picked
- [x] ONLYOFFICE with our window buttons, for new installs. In the code, not seen yet
- The website's page "Backup and recovery" goes with 0.9.8

## Moved to 0.9.7, 0.9.8 and 0.9.9: what the two lists had missed (Sam's yes, January 1, 9:46 PM)

Found on January 1, 9:40 PM, when he asked if the two lists were checked against all notes. They weren't. The details are in the older parts of this file. He said yes to this split, and put the bigger ones in a 0.9.9 of their own.

- In 0.9.7: Uninstall in the start menu's right-click menu, how long an update took, no second password manager popping up (KWallet), antivirus on the side panel and by the clock (together with the new antivirus app), Firefox once on the side panel, plain words for the password at the Fortnite card
- In 0.9.8: GIMP, Blender, DaVinci Resolve, Sniffnet (like GlassWire), Geekbench and a copy app on the Apps page, Canva as a web app
- Before 1.0, on the website or GitHub: "New to this? Start here", a way to write to Sam without GitHub, one button that publishes a version, and everything running without Claude
- **In 0.9.9, in this order:** security or features on the Updates page, results from OpenSCAP and Lynis, no terminal for the rest, a Performance page in the task manager, then the start menu like Windows and the area by the clock. The last two are the riskiest, so they come last
  - Cutoff is January 20. What isn't built and tested by then moves to after 1.0, and the release candidate starts without it. February 1 stays the plan
  - The new start menu and the area by the clock only come by themselves on new installs. A PC that updates keeps what it has and can pick the new one, because an update never changes a setting someone picked
  - Start menu: a preview picture for Sam first
  - The release candidate is 0.9.10 if nothing comes in between. Check before it's built that every place that compares version numbers puts 0.9.10 after 0.9.9
- The home page still says that 0.9.8 is the last one before the version with only fixes. Change it with the next website push
  - [ ] The same page: a drive that dies takes its files with it on any PC, with any system. Say it that way, and not as a limit of Framewraith (Sam, January 2). Then the USB backup as the answer
  - [ ] For the page about backup and recovery, three steps in pictures (Sam's idea): the mistake, Previous versions, the file as it was. He sent them, they have to be cropped and he sees them first. The one with the mistake still has a stray letter. The window has to be taken again on 0.9.7, where its button is green and says Restore
  - [ ] For the page about backup and recovery: a picture of the right-click menu with Previous versions, and of its window (Sam, January 2). He has one in the chat "Framewraith 0.9.7". It needs a new one from a PC without extra apps, because theirs show up in that menu, and his drive names are on it
- Many lines under "0.8.1", "0.8.2" and "0.9: the map" are built and tested but still open here. Go through them with the test log

## Moved to 0.9.6 and 0.9.7: undo a mistake (Sam, December 31)

**Written on January 1, 2027, another way than planned.** No snapshots of the whole home folder: those would keep deleted games, and Steam's folder would have to move on PCs that have games already. Instead `libexec/switchkit/versions` gives every file in the folders people see a second name on the drive (a reflink, which takes no room until the file changes). So nothing has to move, no administrator is needed, and it works on a PC that was installed earlier.

- What it keeps: everything of the last day, then one version per day, for 30 days. Not: games, apps, hidden folders, files over 1 GB
- It stops and makes room when less than a tenth of the drive is free (50 GB at most), and it waits while a game runs
- Backup programs leave its folder out (`CACHEDIR.TAG`), because the versions would take their full room there
- Known limits: it only looks once an hour, so a file made and deleted in between isn't there. A very large folder (over 200,000 files) isn't followed completely. What someone deletes can still be found for 30 days, so the page has a button that deletes it for good, and Clean up has it too

Sam: people who don't know Linux may change or delete a file they shouldn't, and should be able to go back without a support ticket or a search on the web. Like Linux Mint's snapshots or Time Machine. It's the same wish as "Go back to an older version of a file" from December 29, so this list replaces that line.

What protects people today:

- The system's own files can't be changed, also not with vi. Every version is kept next to the one before, and Go back on the Updates page returns to it
- Settings of the whole PC (`/etc`) can be changed with the admin password. Each version has its own copy of them, and the untouched originals are in `/usr/etc`
- A person's own files have nothing yet, unless they set up Pika Backup

What's missing:

- [x] **Snapshots of the home folder by themselves,** every hour, kept for a few weeks. Bazzite has the parts (snapper, `ujust configure-snapshots`), switched off. Today it's a line in the Hub that opens a tool for experts
- [x] Games stay out, or the drive fills up: a deleted 100 GB game would keep its space as long as a snapshot has it. Steam's folder needs a volume of its own. Moving it on a PC that already has games is the risky part, so try that in a virtual machine first
- [x] It stops and says so when the drive gets full, and it doesn't run during a game
- [x] Right-click a file or folder in Files, "Previous versions". The add-on kio-snapshot does this, but it didn't find the home folder on Bazzite ([issue 5751](https://github.com/ublue-os/bazzite/issues/5751)). See if that's fixed
- [x] **One page in the Hub, "Undo a mistake":** a file of mine is gone or broken, the desktop looks wrong, a system setting is broken, an update made trouble. Each leads to the right way back, in plain words
- [x] "Put system settings back": shows which files in `/etc` differ from the originals, and puts back the ones you pick. It keeps a copy first. Written on January 1, see "the Restore page" above
- [x] New installs have it on. A PC that updates gets asked, because an update never changes what someone picked
- [x] Say it plainly: snapshots are on the same drive, so they don't help when the drive dies. That's what Pika Backup is for
- [ ] **A page "Backup and recovery" on the website** (Sam, December 31), online when this works and not before: bring back a file, go back a version, put a setting back, make a backup on a USB drive, and what each one can't do. The page "Shortcuts and tips" links to it, and Help in the Hub gets the short form
- [x] **Links from the Hub to our own pages with information** (Sam, December 31), only those: Security (known vulnerabilities), Shortcuts and tips, Privacy, Under the hood, the Windows drives page, History, and Backup and recovery. In Help, as one group called "On framewraith.com". They open in the browser only when someone clicks

## Moved to 0.9.8: backup and cloud storage (0.9.7 until January 1. Sam, December 31: split it up, but have both in place)

- [ ] **The backup strategy, two ways to choose from** (Sam, December 31). The first is the one we recommend: an external drive with Pika Backup, every day while the PC is in use. Cheap, and it stays in your hands. The second is for people who want one more copy somewhere else, or who are used to OneDrive saving their desktop, documents and downloads by itself: a cloud
- [ ] **Proton Drive as that cloud** (Sam). Its app for Linux is in early access since December 22, 2026, only for Proton's Visionary members so far ([Privacy Guides](https://discuss.privacyguides.net/t/proton-drive-is-coming-to-linux/43189)). Test it when everyone can get it: does it save Desktop, Documents and Downloads by itself, like OneDrive? Until then, only say what works today: the website in a browser, and a command line tool without syncing by itself. The Hub offers it only when the app is out and we tried it
- [ ] **"Cloud storage" as a group of its own on the Apps page** (Sam, December 31). Nothing is installed or suggested by itself: people pick one if they want it. So nobody has to say "I lost my OneDrive, I can't use this". Read on December 31, nothing tried yet:
  - Official Linux apps: MEGA (encrypted, 20 GB free), Dropbox (2 GB free), pCloud, Filen (encrypted, has an .rpm and an AppImage). For each: is it on Flathub and who keeps it there, does it sync by itself, can it take Desktop, Documents and Downloads
  - OneDrive: Microsoft has no app for Linux. There's the free OneDrive Client for Linux by abraunegg, with windows made by others. None of the windows is on Flathub. See if one is good enough for people who don't know Linux
  - Backup into a cloud people already have: Deja Dup, on Flathub, encrypted, by itself, Google Drive for sure. Check if OneDrive still works with it
  - iCloud: no app for Linux. The website in a browser, as an entry in the start menu
  - Proton Drive comes first in the list once its app is out
- [ ] The website says it for people who come from a Mac: Framewraith runs on Intel and AMD processors, so not on a Mac with an M1 or newer
- [ ] Test Pika Backup for real: a USB drive, the first backup, the next day by itself, a deleted file back, and what it says when the drive isn't plugged in
- [ ] **Prices next to each other on the Backup and recovery page** (Sam): what OneDrive gives for free and in its first paid steps, and what the others give. With the date they were read, from each maker's own page, because they change. Read on December 31 on other sites, so check again: OneDrive 5 GB free, 100 GB for $19.99 a year, 1 TB for $99.99 a year together with Office. MEGA 20 GB free, paid plans in euros, and the sites don't agree on them. Dropbox 2 GB free, 2 TB for about $120 a year. Proton Drive 5 GB free, 200 GB for about $48 a year. A USB drive is paid once
- [ ] **What free means, on the home page or on Switching** (Sam): no license, no activation key, no subscription. And what someone could save: Microsoft 365 Personal is $99.99 a year, and ONLYOFFICE is free and opens the same files. A new Windows 11 Home license is $139 in Microsoft's store, but most PCs come with one, so that only counts for people who build a PC. Say that too

## Moved to January: the website for someone who doesn't know computers

- [ ] The first person without any computer knowledge looked at the website on December 31. They clicked around and didn't understand what it is. Nothing at the top says it in everyday words: a computer needs a system to run, most have Windows, this is another one, and it's free
- [ ] One short part near the top of the home page, "New to this? Start here": what it is, who it's for, what you can do with it (mail, web, photos, documents), and what it costs. No words like Linux, distro, ISO or kernel before that
- [ ] Then show it to the same person again. If they can say in one sentence what Framewraith is, it works

## Moved to January: finding people, and Fortnite

- [ ] **Someone with an Nvidia card and a spare drive** (Sam, December 31). He asks in his posts from January 1. If nobody is found by the middle of January, he puts a card in his own PC
- [ ] What to test with it, on one page: install, start, two monitors, sleep, one game, one update. Ten minutes for the first part
- [x] **Ask for Nvidia testers on the website** (Sam, January 1, 2:49 PM). It's on the gaming page. Starting from the USB stick is enough, nobody has to install. Next to it, a link to [Scorpion's Rebar](https://github.com/Wallsy19/scorpions-rebar): a USB stick that gives older cards Resizable BAR, for more frames in some games. Not tried on Framewraith. It's open source (GPL 3, with credit). Link to it for now, don't build it in: it changes how a PC starts, and that isn't tested here. Its Secure Boot stick adds a key of its own, and Bazzite's Fortnite check wants well-known keys only, so the two probably don't go together
- [ ] Is Resizable BAR already on, on Sam's desktop (RX 580)? Linux's AMD driver does it by itself when Above 4G Decoding is on in the BIOS: `journalctl -k -b | grep BAR=`. A line about it in the Hub could help others
- [ ] If there's no Nvidia test by February 1: decide with Sam. One way is that 1.0 is final for AMD and Intel, and Nvidia is still called a beta next to the download
- [ ] **Fortnite:** try it on Sam's desktop first (Secure Boot, TPM 2.0 and IOMMU on, `ujust check-anticheat`). Then he writes to linux-gaming@epicgames.com, the address Epic gives for makers of Linux systems ([Epic, December 2](https://onlineservices.epicgames.com/news/eac-linux-v2-brings-fortnite-to-linux-in-beta)). It isn't on Steam: it comes from the Epic Games Launcher, which has a Linux version now ([Starry Hope](https://www.starryhope.com/linux/fortnite-linux-easy-anti-cheat/)). The key of Bazzite's kernel is on Epic's list. The mail is a draft in Sam's mailbox, with an empty line for the result. He sends it after the test
- [ ] The Fortnite card says before the click that it asks for your password, and why (Sam, January 1). The question itself shows "/usr/bin/bash ... as the super user". Plain words there too, if the system allows it
- [x] **For 0.9.5: the Fortnite check in our own window, without a terminal** (Sam, January 1). Like "How protected am I?": a row for each of the 10 checks in plain words, what's missing first. When only startup settings are missing, a button sets them, says before the click what stops working (hibernation, undervolting, some fan tools), and then offers the restart. Another button takes them back. Uses Bazzite's `ujust check-anticheat`, so their fixes reach us
- [ ] Later, a small extra: moving dots in our terminal windows while something takes long, like rpm-ostree's "Staging deployment" (Sam, January 1). Best place: the Kali window
- [ ] Put the Epic Games Launcher for Linux on the Games page, next to the Fortnite check (Sam asked for it on January 1). First install it on his desktop, so we know which steps people need. Bazzite recommends Epic's AppImage for now
- [ ] **sam@framewraith.com** (Sam's idea, December 31: more official for the mail to Epic). It exists since then and forwards to his own mailbox. Still to do: see a mail arrive, and send from it. Checked on January 1: receiving is on, and so is sending for framewraith.com. But Cloudflare only sends to people outside the account with Workers Paid (5 dollars a month), and Gmail drops "Send mail as" for other domains in January 2027. So it's Thunderbird with smtp.mx.cloudflare.net, port 465, and Workers Paid (on since January 1). **The first mail from it arrived on January 1, 5:58 PM,** with the signature. Still to see: an answer to it. Sam makes the key himself and it never goes in a chat or in this repo. Then decide with him if it goes on the website, for people without a GitHub account
- [ ] **DistroWatch:** its form at distrowatch.com/dwres.php?resource=submit. New systems wait on a list first, so early January is better than February. Sam sends it himself
- [ ] **Framewraith Shield with 1.0** (Sam, December 31: maybe by February 1). Only if it has run in a virtual machine and on his desktop by January 20 without losing the internet. Off until someone turns it on

## Moved to the day 0.9.3 goes public: the pictures on GitHub

- [x] A note on the website for people who have 0.7.4 (Sam, December 31), online together with 0.9.3: "This one update can take up to an hour. The Update now button can stay gray while your PC works by itself, so leave it on. When the button is green again, close the Hub and open it once more. It should say Restart to start using 0.9.3." On the download page and in History. From 0.9.2 on the page says it by itself
- [x] What's new on the Updates page: everything big since 0.7.4, without ChatGPT's name (Sam, December 31). Written in `whats-new.txt`. It has to go into the public 0.9.3 together with the tested code. Sam reads it first
Sam, December 31: pictures on GitHub should match the website. README and `docs/more.md` use the website's own files, so a new file has to be named in both.

- [ ] New screenshots of 0.9.3 on the website, README and `docs/more.md`: the three layouts, the Hub, This PC, the side panel, the startup menu
- [x] Done on January 1, with new screenshots from his PC. The README's banner still says "Leave Windows. Keep your games." The website says "Familiar desktop. Your rules." Same words in both
- [x] README leads to the video page

## In 0.9.3

Meant as the next public beta, if Sam's tests pass (his idea on December 31: 0.7.4 is too old to show with his video).

- [x] Window buttons with a line, a square and an X in both Windows layouts, on new PCs and on ones that have Framewraith already. Someone who picked another window frame keeps it
- [x] Our small windows, like Clean up and Rename this PC, have the same bar as the Hub
- [x] A double-click on a Word, Excel or PowerPoint file opens ONLYOFFICE, also with ChatGPT installed
- [x] A PDF file has a red icon that says PDF
- [x] An app can become the default, like a new browser
- [x] A box drawn on a screenshot starts as a red line
- [x] The side panel says The Hub and not python3, and About this PC shows the PC's name without the router's ending

## In 0.8.1 (built and out, what's still open moved to the tests of 0.9)

Written on the evening of December 29. A line gets its check when Sam has seen it work, see the [test list](test-0.8.1.md).

- [ ] **The update from 0.8 to 0.8.1 on Sam's desktop goes through the Updates page, not a command.** That's the test he wanted, and without it 0.8.1 isn't done
- [ ] **A taskbar on every monitor,** also one that's plugged in later. Start, the pinned and open apps, and the clock. The icons near the clock stay on the main one, like in Windows. Each monitor gets one once, so one that someone removes stays away
- [ ] **Wallpapers in three shapes:** 16:9, 21:9 and tall, for Gaming and Work. A 32:9 monitor gets the 21:9 one. The aurora and the map have no black block, so they stay
- [ ] **Full speed while a game runs,** by itself. Steam, and what I know of Epic and GOG through Heroic, and Lutris. It asks the system to hold the setting, so it goes back when the game ends, and a setting picked by hand wins. Not on battery
- [ ] **Low power after 4 hours** on the lock screen with nothing going on. It counts from when the screen locks, so it needs the automatic lock. Back to normal after signing in
- [ ] **Power** in the Hub, on Your PC: Automatic, Balanced, Performance. "Power mode" in the start menu opens it
- [ ] The power icon near the clock is always there
- [ ] **Screenshots without a window:** Print Screen or Windows + Shift + S, drag a box, let go. Copied, and saved in Pictures, Screenshots. The small message has Annotate. Spectacle itself is still in the start menu
- [ ] Num Lock on after startup, on every PC that isn't a laptop
- [ ] US holidays in the clock. Other countries get their own, from the language
- [ ] One entry each for Claude and ChatGPT, also for someone who has them already
- [ ] "Files" and "Terminal" in the title bars. Only when the system is in US English. The terminal still shows the folder in front: "~ : bash - Terminal"
- [ ] "All Tools" in place of "All Framewraith Tools", which was cut off
- [ ] The message about a Windows drive has our name and plain words, and leads to framewraith.com/windows-drives
- [ ] The see-through side panel with the logo and the power line (Sam saw the look on December 29 with a test copy)

## Moved to 0.9: the map (Sam said yes to writing the code on December 30, 12:43 PM)

Written and tested here, nothing of it is built. It waits until 0.8.2 has passed on his PCs.

- [ ] **The terminal** from the new design: colors, letters, the two-line greeting, the folder and an arrow to type on, and a tip after a typo. It knows words from Windows too, like `ipconfig`
  - In the first round `ipconfig` only got a tip. Sam: "ipconfig did not work" (December 30). In the second round the ones that only show something run: `ipconfig`, `systeminfo`, `tasklist`, `cls`. The rest keeps its tip, so nothing gets deleted or closed by surprise
  - The title of a new window is still "~ : bash — Terminal" on 0.9. Sam wanted only "Terminal" (December 29)
- [ ] **The three side panels** from the new design. They take about a sixteenth of the processor time of the ones before, because they read the sensors themselves and start no helper program. The plain one stays for a conky that can't draw. It comes back by itself if it ever stops
- [ ] **The rounded icons** for the Mac layout. They come and go with it
- [ ] Found by Sam in his virtual machine on December 30, with 0.8.2:
  - After an update the page Your PC said that the version you just got "is available". It only counts a look for updates that this version made itself
  - Files called the Windows drive "Basic data partition". KDE's Solid 6.33 asks the wrong object for our name (`Device::description`), so the partition's name says it too now. Tell KDE about it
  - This PC takes a moment to open from the desktop, and nothing showed that. Now the mouse pointer does. Most of the time goes to loading the window toolkit (GTK), so time it on his desktop first, with a real graphics card, before changing more
  - "Properties" on the desktop icon shows KDE's window about the icon file. Sam's idea: send it on to ours. A small script in KDE's window manager does that (`switchkit-properties`). Only tried with made-up windows so far. If it flashes or fails, "Drive properties" in the same menu still works
    - **Doesn't work in the first round of 0.9** (automatic test, December 30): KDE's window stayed open. Its title had the program's name behind it, "This PC.desktop — KIO Client", and the script only knew the title without it. Changed for the second round. The test now also says if KDE runs the script at all
  - Files had no "This PC" at the left in the automatic test of 0.9. On 0.8.2 it was there, and that code didn't change. In the second round it was there again, without a change to it. So it goes wrong only sometimes. A guess: another program saved the same list at the first sign-in and wiped the line. Look at Sam's Files, he already had the line
  - In the automatic test, the Updates page on 0.9 offered 0.8.2, the older one. It only happens before a version is released to PCs. It should say nothing about an older version
  - The right-click menu of This PC gets "Open", which was missing, and "Drive properties" is now "Properties of this PC's drive", because Sam looked for it and didn't see it. Sam wants to keep both (December 30). He would also like it lower, next to the normal Properties, but KDE decides the place
  - Seen in Sam's picture of that menu on 0.9: "Open with Kate" is at the top, above Open. Sam asked why This PC has "Open With" at all, with KWrite and Okular in it (December 30). KDE sees the icon as a small text file. Find a way to leave both out for our own icons only: real files need them
  - Public and Templates in Files had KDE's flat pictures, and Desktop had no sign on it. The step that made Desktop green ran after ours
  - A 2 TB drive on USB had the picture of a small stick. A disk that isn't a stick gets a drive with the USB sign. It works in the This PC window. The list at the left in Files still has KDE's small USB picture for it (Sam's picture, December 30)
- [ ] **Changed by Sam on December 30, 9:12 PM: the side panel is on the main monitor.** "Forget the second screen for now." The switch for the second one stays on the Appearance page. Before that: **with two monitors, the side panel is on the second one** (Sam, December 30), so it can be seen during a game. It follows when a monitor is plugged in or taken away. `switchkit panel main` keeps it on the main one
  - It has to be measured with a game: the seconds on that monitor's clock cost 2 or 3 frames, and this panel changes every 2 seconds. If it costs anything, let it change less often while a game runs
  - A choice for it on the Appearance page, **done for the second round:** a switch under Side panel puts it on the second one
  - It flickered on his desktop: a heat with a fraction stopped the drawing. Fixed for the second round, see `docs/test-log.md`
  - How it looks on an upright monitor
- [ ] Homebrew's own statistics are off. When 0.9 is public, change that line on the privacy page, and its title back to "Reports that are off"

The order after that:

1. 0.8.2 passes. What Sam finds there gets fixed here
2. First test build of 0.9, without an ISO, through the Updates page. Measure Shadow of the Tomb Raider with the new panel: 72 or 73 on High with two monitors
   - In the same round, in the virtual machine on GitHub: OpenSCAP (CUSP) and Lynis on Framewraith and on plain Fedora KDE, same versions, same day. It only reports and never stops a build. The numbers go to Sam first (his yes, December 30)
3. A second round, only what fits: small things from the lists below. OpenRGB, new apps and the Get drivers page one at a time
4. The ISO, and a fresh install from it in his virtual machine. No reinstall on his desktop: 0.7.4 was installed there from the ISO on December 28, and the installer doesn't change. If it has to change, tell him before anything goes public
5. Sam decides if it goes public, and what it's called: Preview was proposed, not decided

## Moved to 0.9: the rest of the 0.8 list

- **Sam's answers, 2:49 PM on December 29.** The split is OK. 0.8.1: wide wallpapers, power during games, screenshots, Num Lock, holidays, one entry each for Claude and ChatGPT, the names. 0.8.2 or 0.9: copying in VMware, Installed apps, antivirus signs, 1Password, the speed round. He writes when his limit is reset: first explain what's in 0.8.1 and in 0.8.2, then build
  - Screenshots: every other time he gets the box to drag, and the time after that a fixed box he has to move. He wants the mouse to draw it every time, like in Snagit. The window still comes back to the main monitor
  - "Dolphin" out of the title of the file manager
  - Files shows the free space of the Framewraith drive, like This PC in Windows. The thin line under its name is there already
  - **KDE already has the power switch by the clock:** Power & Battery, a slider with Performance at the end. It shows a rocket while it's on. Decide with him if Power Switch in the Hub is still needed, or only the automatic part
  - A taskbar on the second monitor: yes, in 0.8.1 (8:51 PM)
- [ ] A screenshot program with more than Spectacle (Sam uses Snagit on Windows, and it doesn't exist for Linux). Offer Flameshot on the Apps page as a choice, Spectacle stays the default. First hear what he misses after a few days. Known so far: no scrolling capture, no library

- [ ] Darken the lit windows behind the panel a little in the wide wallpaper, if words are hard to read

- [ ] **1Password from the Hub: copying doesn't work** (Sam, December 29). The app from Flathub can't copy on Plasma since Fedora 45 (Flathub issue 20). `flatpak override --user --socket=x11 com.onepassword.OnePassword` may fix it, but don't build that in for everyone yet: if the window itself moves to X11, other X11 programs could read what someone types, also the master password. First find out if the window stays on Wayland. Until then the page should say: add 1Password to your browser, it fills everything in, and copying from the app doesn't work right now
- [ ] Say on the Passwords page that a passkey from a phone doesn't work in Firefox on Linux, and what does

- [ ] Signed system images. On the test branch first, in Sam's virtual machine, because a mistake here could stop updates
- [ ] The installed apps bring two or more versions of the same shared parts (GNOME, Freedesktop, graphics). Dropping or replacing the apps that need the older ones makes the ISO smaller and the install faster. Goes together with the app list
- [ ] Go through every installed app: keep, hide or change
- [ ] A smaller startup file (153 MB today). Largest in it: the AMD, Intel and older Radeon drivers with their firmware, and 32-bit copies of system files nobody needs there. Time the black screen on Sam's AMD desktop before touching the AMD part. It's what loads during the black screen
- [ ] The step that sets up apps took 4.6 seconds. See what it does on later starts
- [ ] The side panel comes up a little after the desktop on the first start. Measure how long, and see if it can be there sooner without slowing anything else down
- [ ] The desktop itself (plasmashell) used about 550 MB. Find out what takes it: the wallpaper, a widget, or the virtual machine having no graphics card
- [ ] The Welcome window uses about 300 MB while it's open. See what can be loaded later, and make sure closing it gives all of it back
- [ ] **Speed gets its own round in the next version or two** (Sam, December 27): how fast the disk reads and writes, what in Linux can be faster, and what can be off. This whole list belongs to it
- [ ] When Secure Boot is on and its key was skipped, say so in the Welcome window with a button to ask for it again. Matters for dual boot and Fortnite
- [ ] Find out why the blue Secure Boot screen came up after installing 0.5 but not after 0.6, with the same settings. It came up again with 0.7.1 on December 26, Secure Boot off, in the virtual machine that had it on for Windows. Add to the installer's steps: "View key 0" is normal, go down to Continue. Sam read it as zero keys. Test the steps with Secure Boot on
- [ ] **White areas while starting** (Sam, December 26, 20:42): the logo screen was cut off, with white to the right and below, and it cleared up by itself. Seen once, on the first start with Secure Boot on in VMware. Watch for it, also on his desktop

## Moved to every version: settings stay (Sam, December 30)

- [ ] **An update never changes a setting that someone picked.** Go through every step of ours that runs at sign-in or after an update, and test it: change the settings, update, compare
  - Read through on December 30: every step of ours that touches an account runs once, and only adds something new or fixes a file of ours. Nothing turns a setting back on. Removed icons and taskbars stay away. A changed file in `/etc` stays changed
  - One step broke the rule: 0.8.2 turned off the seconds in the clock on the second monitor, for everyone, because they slowed games down. Next time ask, or only change it for new accounts
  - Our own wallpaper changes to the shape that fits the monitor at every sign-in. Someone who wants the wide one on a tall monitor can't keep it
  - Not tested yet: the whole thing on a real update, with many settings changed before it

## Moved to 0.9: every day

Copy and paste with VMware. The plan is further down:

- [ ] The startup menu on a wide monitor: the logo and the letters look stretched (Sam's desktop, December 28). Windows' own logo is stretched there too, so it's the screen size the PC starts with, not our picture. See if the menu can ask for the monitor's own size
- [ ] Text from Windows to Framewraith, in Kate and in the terminal. No stray character at the end, as in 0.5 and on 0.7.4 (Sam's desktop, December 28)
- [ ] Text pasted on the desktop makes a normal text file. In 0.5 its type was unknown
- [ ] A file from Framewraith to Windows. On 0.7.4 paste is greyed out in Windows (Sam, December 28)
- [ ] Text from Framewraith to Windows
- [ ] A picture, both ways
- [ ] A file and a folder, both ways. A file from Windows already works in 0.5, so this can't get worse
- [ ] Dragging a file, both ways
- [ ] All of it again after suspending and resuming, and after a restart
- [ ] A password copied from 1Password: see if it reaches Windows, and decide if it should. Today our helper keeps it inside
- [ ] A real PC, or a virtual machine without VMware: the service isn't running

Apps and protection:

- [ ] An "Installed apps" page like the one in Windows: every app with its icon and size, a search box, and Uninstall. A Help answer for "uninstall" and "remove"
- [ ] Uninstall from the start menu's right-click menu. Today it opens Bazaar, after up to 30 seconds of "Refreshing"
- [ ] **Installing an app feels long** (Sam, December 25: VLC took more than 2 minutes). Find out how much of it is the download, the shared parts that come with the first app, and saving it to the disk. Show it on the card, like "Downloading, 120 of 300 MB"
- [ ] **Antivirus on the side panel, under Protection** (Sam, December 28): "Not installed", "Ready", or a warning when its virus list is too old. Our scanner (ClamTk) only works when someone starts it, so "running" wouldn't be true. Show the date of the last scan too, if ClamTk keeps one. First check: where its Flatpak keeps the virus list, how it updates, and after how many days it counts as old
- [ ] **A second shield by the clock for antivirus** (Sam, December 28), like Windows Security: only when it's installed, green when the virus list is fresh, yellow with a message when it's old. It has to look different from privacy mode's shield. A click opens the scanner's card
- [ ] **No second password manager popping up.** The first time 1Password opened, another window came with it that looked like a password manager, most likely KDE's own password store (KWallet). Set it up quietly with the sign-in password, so nobody has to answer that. Check that Wi-Fi passwords and browsers still work
- [ ] **A dark, locked screen should wake from the mouse,** like in Windows. On 0.5 in VMware only a key did it. Look for a known KDE or VMware bug, try it again on 0.6 with the new VMware tools, and on a real PC. If it's only VMware, say so in the VMware guide
- [ ] **How long an update took,** on the Updates page when it's done, like "Done in 3 minutes", and next to each version in Update history (Sam, December 27). The time from Update now until it's ready, without the restart

## Moved to 0.8.2: This PC, drives and easy commands

**Written on December 30, before Sam's tests of 0.8.1, and not built yet.** What to look at is in the [test list](test-0.8.2.md).

Sam said yes on December 29, 8:58 PM: This PC and Properties go in 0.8.2, together with everything that fits and can be done in one go. OpenRGB, the lights and the new apps are for 0.9. He's off on December 30 and 31 and wants to test then.

**This PC and drive properties** (Sam, December 28), with the [new design](design/drives). First of the larger pieces:

- [ ] "This PC" on the desktop opens our own page: six folders, then the drives as cards with a bar and the free space. A folder or drive opens in Files. It's a window of its own, because KDE's Files can't show a page like this without patching it
- [ ] A locked Windows drive shows a lock and its total size. Opening it leads to its properties with Restart into Windows
- [ ] Right click on a drive or USB stick on that page: the short menu from the design, with Eject only for USB
- [ ] Properties of a drive: name, type, file system, used and free space as a ring, Clean up, Check drive health. On the locked one the name can't be changed, so no field to type in and no Apply
- [ ] Clean up: decide what it removes, and show how much each part frees before anything goes. Never the version to go back to
- [ ] Two places keep KDE's menus: icons on the desktop and the list at the left in Files. Both are fixed in KDE's code. See if Properties there can lead to ours, and if the extra tabs (xattrs) can go

The drives in Files, the same code:

- [ ] **Opening an inside drive asks for the password, a USB drive doesn't** (Sam, December 29). When the question is closed, Files shows a red "You are not authorized to perform this operation". Windows doesn't ask. Proposal: no password for the person who set up the PC, and plain words if it still fails. Drives locked by BitLocker still need their key
- [ ] **Inside drives are there after signing in, with their free space and without a question** (Sam, December 29: after the password each one shows its bar). KDE can open drives at sign-in (Device Auto-Mount). Proposal: the drives with files open by themselves, the one with Windows on it opens with a click, so nobody deletes something in there by accident. Check: a Windows that was only paused (Fast Startup), a missing drive, and that starting doesn't get slower. Before Restart into Windows they have to be closed properly
- [ ] Icons that tell the drives apart in the list: Windows (NTFS), Framewraith, USB. Our own drawing of a window for the Windows ones, not Microsoft's logo
- [ ] The main Windows drive says "929.8 GiB Internal Drive (nvme0n1p2)" in the title and the list. It should say Windows. Small system parts like "Windows RE tools" don't belong in the list at all

Drives, the way Windows people expect them:

- [ ] Clicking "This PC (Framewraith)" opens your own files. In 0.7 it has the right name, but still opens a system folder: KDE takes the first place where the disk is in use, and that's `/etc`
- [ ] Windows drives show as "Windows (C:)", and other drives by their name and size. USB sticks stay under "Removable"
- [ ] No "C:" for our own disk: on a PC with both systems, the Windows drive is the real C:, and there would be two. Guides that say C:\Users wouldn't work here either. A line in Help explains where C: went

Added on December 30, from his tests of 0.8.1:

- [ ] **PowerShell** as a choice on the Apps page, in the terminal people have already. Its statistics to Microsoft are off (Sam asked for it to move from 0.9)
- [ ] The Power button in the taskbar, with Cruise, Street and Track
- [ ] Our own icons for the desktop, the taskbar and the folders, and for updates
- [ ] "More apps" on the Apps page
- [ ] Windows + Pause opens About this PC, like in Windows (Sam asked for a quick way, December 30)
- [ ] About this PC shows the version in plain sight, under Device specifications, with the build, if it's the newest one and when that was checked last (Sam, December 30)
- [ ] Times on the Updates page look like the clock in the taskbar, 24-hour or AM and PM. They always said PM (Sam, December 30)
- [ ] A message on the screen for a moment when Num Lock or Caps Lock changes, like Asus laptops do (Sam, December 30)
- [ ] The Updates page shows what's really going on. In Sam's virtual machine (0.7.3 to 0.8.1, December 30) it said "Looking at what's new" long after all 1.3 GB had come in. Now it goes by the network card too, and says when it's putting the system together
- [ ] AM and PM in the clock for new installs in the US (Sam said yes on December 30). Other countries get what's normal there. A PC that has Framewraith already keeps its hours, also after a new layout
- [ ] The message about a new monitor says Framewraith, not "KDED"
- [ ] A game runs as smoothly with a second monitor as with one. On 0.8.1 it was 70 and 71 with two, 73 and 73 with one. The clock on the second taskbar redrew that monitor every second. Without its seconds it's 73 and 72 with two monitors. Hiding the whole taskbar during a game (Sam's idea) isn't needed for this
- [ ] The tall monitor gets the tall wallpaper. It got the wide one on 0.8.1, with the front of the car cut off. Cause in KDE unknown, so Framewraith picks the picture for each monitor itself now

From Sam's two-drive test on December 28:

- [ ] Our own drive is called "framewraith" in Files on a new install, not "This PC (Framewraith)". Find out if the name only comes with the second start
- [ ] No Unmount on our own drive
- [ ] No "Open with Kate" on the desktop's own icons

Easy commands and Help, they share one list of commands and one page:

- [ ] **Easy commands of our own,** there in every terminal after every start. His example: one word that shows the free space on the drives in a readable way. **Not `free`:** Linux has that already, for memory, and guides use it. Never cover up a real command. `space` it is (Sam, December 29)
  - `space` prints something people from Windows understand at a glance: each drive by its name, a bar, how much is free and of how much. No `/`, `/var` or `tmpfs`. A Windows drive may say C:, our own doesn't (decided before, because there would be two)
  - The same for memory, in the way PowerShell shows things: `memory` or a better word
  - Under the answer one line: "The Linux command for this is `df -h`". That's how people learn it, by seeing both
  - These commands only show things. Nothing in them can delete or overwrite a file
- [ ] One command that lists all of them, like `help command`. `help` belongs to the shell, so pick another word or add ours to it. It should fit with `how`, which answers questions in plain English
- [ ] **A cheat sheet, Windows command next to the Linux one** and ours, on the Help page and on the website, for people who want to learn it
- [ ] **A Help page that explains the icons:** by the clock, on the drives, and the small signs on files and folders (Sam, December 29). With a picture of each, and what to do when it shows up

## Moved to 0.9: Sam's ideas from the afternoon of December 29

The idea behind all of them, in his words: simplify things for people, because Windows was good at that, and people don't want to learn the command line.

- [ ] The side panel says Firefox once, not "firefox-bin" and "Isolated Web Co"
- [ ] Password windows with a fingerprint reader: finger and password at the same time. On Sam's PC (December 30) the window waits for the finger first, takes the password but doesn't look at it, and Files gives up with a red error before the reader does. Look at how the sign-in asks for both
- [ ] A line on the Help page: fingerprint readers from ElanTech that work by swiping are unreliable on Linux. On Sam's PC 9 of 14 swipes didn't count, and the check after a fresh setup still failed. In Windows it's better. How to turn it off: `fprintd-delete $USER`, or Users in Settings
- [ ] A screenshot program that comes closer to Snagit (Sam, December 30). First he tries what's there: Annotate has arrows, boxes, text, numbers for steps, and blur. Only look for another one if something is missing
- [ ] The word "beta" on the website: what to call 0.9 and the versions after it, up to February 1 (Sam's idea, December 30: something like pre-release or release candidate). A release candidate has everything in it and only gets fixes
- [ ] Scanners and all-in-one printers: Sam can't test them, so say so, and ask the first people who have one
- [ ] Results from independent tools on the Security page (Sam, December 30). OpenSCAP with Fedora's own profile for desktops (CUSP), Lynis, and OpenSSF Scorecard for the project itself. Always with the version, the date and the same test on plain Fedora next to it. Sam sees the numbers before anything goes public
- [ ] Geekbench on the Hub's apps, for measuring a PC (Sam, December 30). Version 7 is on Flathub as `com.geekbench.Geekbench7`. First he tries it from Bazaar. Check what the free version uploads before it gets a card
- [ ] **Cloud backup on the Apps page.** Proton first (Proton Drive), then every other good choice there is for Linux. Check each one before it goes in: is there a real Linux app, who makes it, does it back up by itself or only open in the browser
- [ ] **Snagit and Camtasia** (both from TechSmith): check again if there's a Linux version. If not, say so on the Compatibility page and name what does the job
- [ ] **Canva:** an app for Linux, or its website as an app with its own window and icon, like the streaming services
- [ ] Ready links in the browser to sites like these, one click each. Compare with web apps from the Hub first: those work in any browser and don't change someone's bookmarks. No sponsored links
- [ ] **Go back to an older version of a file,** like Time Machine on a Mac and Previous Versions in Windows (Sam, December 29: "there are still some gaps"). Our disk format (Btrfs) can keep snapshots every hour with very little space. Wanted: snapshots by themselves, and in Files a right-click "Previous versions". Look at what's out there (snapper, Btrfs Assistant, KDE's own plugins) before building anything. Say clearly that this isn't a backup: it's on the same drive. Linux Mint's Timeshift is mostly for the system, and we have going back for that
- [ ] A YouTube icon on the desktop, for the YouTube app with its own window. Ask him: for everyone, or only for people who add it from the Hub
- [ ] Test a network cable on Sam's desktop. Wi-Fi works, the cable was never tried on a real PC
- [ ] The Power & Battery window by the clock: use KDE's slider for the power setting. It shows Sam's UPS as a battery on a desktop, and "claude-desktop is blocking sleep", which nobody understands. See if the words can be plainer

From the website's new privacy page, December 29:

- [ ] Homebrew's own statistics off for everyone (`HOMEBREW_NO_ANALYTICS=1`). Then change that line on the privacy page
- [ ] A switch for the check at fedoraproject.org every few minutes. Say what stops working without it: the sign-in page of a hotel Wi-Fi
- [ ] Record what a fresh install sends over a few days, and put the result on the privacy page, whatever it shows
- [ ] Try a network cable, a Bluetooth device, a printer, a scanner and a NAS on a real PC. The website says they aren't tried yet
- [ ] A list of tested PCs people can search, once there's more than one real PC

## Moved to after 0.8.1: more that GitHub does by itself

- [ ] **More eyes on the code, before 1.0** (Sam, December 29). What runs already: our own tests, ShellCheck, CodeQL, the start test of every build
  - CodeRabbit: free for public projects. It reviews pull requests, so one big one with the code for 1.0. Sam has to sign up and allow it on GitHub. It's AI too, so it adds to a person, it doesn't replace one
  - A person: ask in the Universal Blue community, where Bazzite comes from, with one small part at a time and a clear question. The parts that run with admin rights first
- [ ] **"github-actions[bot]" as a name on GitHub** (Sam, December 29: "bot" can make people think that something collects data). Three commits have it, from `security.yml` and `upstream.yml`. Both set the name themselves, so new ones can say "Framewraith daily check". It has to stay clear that a person didn't write them. Old commits stay as they are. Issues such as the Tracker are posted by GitHub under its own name, and that can't be renamed. One line in the README says what it is. Small, can go in with the website search
Sam's idea (December 29): GitHub does the work, not him and not Claude. Compared on that day with the GitHub projects of Bazzite, Bluefin, Aurora and the Universal Blue template. Kodachi has no automation there to look at.

- [ ] **One button that publishes a version,** after Sam's yes. It builds the public ISO, swaps the download, makes the VMware folder, and writes the new version, date, size and checksums into the website, README and history. Then it reads the live page to check. Today all of that after the ISO is done by hand. This saves the most
- [ ] **It has to run without Claude** (Sam, December 29: he may not keep the subscription forever). Every job is plain code on GitHub, with a page that says in simple steps what to do when one fails. Ready before 1.0
- [ ] **The Updates page says what kind of update it is** (Sam, December 29), like Windows Update, in a window and in plain words:
  - "Security update, recommended": which programs were patched, by whom, and the serious ones by name. The list can come from Fedora's security updates, `tools/security.py` reads them already
  - "New features": what's new, with a link, and "You can wait with this one"
  - One honest limit: the system is one image, so nobody can skip a feature version for good and still get the security patches that come after it. Waiting is fine, skipping forever isn't. The page has to say so
- [ ] **How automatic after 1.0?** Proposal for Sam: every week the patches, tested in a virtual machine, with a few days on the test line first. Features only after his yes. A new ISO once a month, because installed PCs get updates without one. A stop switch he can use from his phone
- [ ] **"What changed" written by itself** for every build: which programs got a new version, from the two system images. Bazzite, Bluefin and Aurora do this (`changelogs.py`, `generate_release.yml`). It can feed `whats-new.txt` and the Updates page
- [ ] Old system images cleaned up by itself, never the one people have or the one before (all three do it)
- [ ] A checker for our own workflow files, so a mistake is found before a build runs (Aurora uses zizmor)
- [ ] Questions that nobody answers get closed after a while, with a friendly note (`actions/stale`). Only once there are many
- [ ] Not needed: an AI that moderates questions (Bluefin has one), and Renovate, because Dependabot and `upstream.yml` do that here

## Moved to 0.9: looks and comfort

- [ ] **Okular becomes PDF Reader** (Sam, December 30). In the second round of 0.9: it's a Flatpak, so the way Files and Terminal got their names doesn't reach it. The print window says "Printer Properties — Okular", which means nothing to someone from Windows. Same idea as Files and Terminal: the start menu, the title bar and its print windows. Searching for Okular should still find it. Sam saw the old name again on 0.9 (December 30): not in the first or second round, so it goes in the third
- [ ] **Sniffnet on the Apps page, as something like GlassWire** (Sam, December 29, he wants the best pick in 0.9). A live picture of the traffic and which programs cause it. It only shows, it doesn't block. A choice, never installed by itself. First find out how it installs without adding a package to the system, and if it may read the network without a terminal. If that doesn't work, tell him before picking another
  - OpenSnitch, a firewall per app, stays on the roadmap for "Ask before an app goes online". It runs all the time, so measure a game with it on
  - Not Portmaster: people reported on Bazzite's forum that updates broke it, and that its makers call this kind of system out of scope
- [ ] **DaVinci Resolve on the Apps page** (Sam, December 29), as a choice, next to Kdenlive. It's free, has a Linux version and isn't on Flathub. Bazzite has a recipe for it (`ujust install-resolve`, with davincibox): check that it's in our image, and give it a button without a terminal
  - The person downloads it from Blackmagic's own site, and people report that it asks for a registration. We never pass the file on ourselves
  - Say on the card, before the click: the free version on Linux has trouble with ordinary MP4 files (H.264 only in part, no AAC sound). That's what phones make, and most likely OBS too. Look at converting a file with one click, or an OBS setting that Resolve can open
  - davincibox is made for AMD cards from the RX 6000 on. Older ones may need another driver (rusticl). Sam's RX 580 is an older one, so test there first, and say on the card which cards work
- [ ] **More useful apps on the Apps page** (Sam, December 29). His goal: someone from Windows opens the Hub, looks at the list and thinks "I didn't know I could do all that on Linux". Useful ones only, not many of the same kind, sorted by what people want to do, each with one plain sentence. Not every app has to be tested by him, so a card must not say that it was
  - Video: Shotcut as the easier one next to Kdenlive. CapCut has no version for Linux: check if its website works well enough to be a web app, and say on the card that it's the website
  - Video helpers: HandBrake (makes files smaller or another format) and LosslessCut (cuts a clip without quality loss)
  - Photos and drawing: GIMP, Krita, Inkscape, digiKam or something simpler for photos
  - Sound: Audacity
  - Every day, for people who only do email and documents: an email program, an office suite, PDF signing and filling, scanning, notes. See what's there already
  - Check for each: exists on Flathub, who makes the package, free or not, still updated, opens on our system. Add each to `tools/upstream.py`
- [ ] **GIMP and Blender on the Apps page** (Sam, December 29), one click each from Flathub, not preinstalled. Flathub calls its Blender package community-made, not supported by the Blender Foundation, so say who makes it on the card. Check the same for GIMP. Try Blender with an AMD card: does it use the card for rendering, or only the processor
- [ ] Start menu organized like Windows: pinned apps, search, All apps from A to Z, and less see-through. Preview picture first
- [ ] **The area behind the arrow near the clock** (Sam, December 25, for a future version): "Status and Notifications" with Notifications, Vaults, Input Method, Weather, KDE Connect and more. Make it calmer and closer to the one in Windows 11: notifications and quick switches first (Wi-Fi, Bluetooth, privacy mode, firewall, brightness), and hide what most people never use
- [ ] The login screen: it has AM and PM in the US, and so does the desktop from 0.8.2 on. See if our name can stay sharp there: it's part of the picture, so it gets blurred with it when the password box shows
- [ ] Look at the size of the pulsing logo on a real screen (Sam asked on December 25 if it should be smaller or more square). It has a fixed size, so it looks larger in a small VMware window. Decide on his desktop
- [ ] The name on the black screen in solid blocks in place of # signs, so the letters look smooth. Only if it also works on a plain text screen and with Secure Boot on
- [ ] **A percentage next to the bar on the logo screen** (Sam's idea, December 27). The bar goes by how long the last start took, so the number would be a guess too, and could stand at 90 for a while. Decide after the black screen is shorter, because that's the longer wait
- [ ] **Something that moves on the black startup screen, like dots** (Sam, December 27). GRUB can't draw while it loads a file, and loading is all it does there, so dots would stand still too. Showing the lines one after another would work, but each one makes the start a second longer. Better to make the screen shorter: a smaller startup file, so the pulsing logo comes sooner
- [ ] **Theme cards in Settings, Quick Settings:** they show KDE's own Breeze, Breeze Dark and Automatic, with KDE's pictures. Not tested: does clicking one lose Framewraith's green, wallpaper or taskbar? If it does, add our own dark and light themes there
- [ ] WhatsApp's logo on its card. The icon service has none for either of its addresses (0.7 and 0.7.1), so take it from another place
- [ ] The task manager shows a red "missing some sensors" bar in a virtual machine, most likely because there's no graphics card to read. See if it's there on a real PC, and leave out what can't be read


- [ ] **A copy app like TeraCopy on the Apps page** (Sam, December 28): a queue, pause, and a check that the copy is right. He asked for Ultracopier. Its own site says pause and the check are only in the paid version, so compare it with others first, FreeFileSync too. It needs a way to install without a terminal, and has to work with KDE. Not preinstalled

Larger pieces. The first ones to wait if time runs out:

- [ ] **The task manager, closer to the one in Windows 11** (Sam sent pictures of both on December 25). **Keep the Overview page with its round gauges as it is: he loves it.** Add a Performance page next to it: processor, memory, each disk, each network and each graphics card, with a graph of the last 60 seconds. For a disk: how busy it is, read and write speed, size and model. For a graphics card: how busy and how hot. Also a way to startup apps, which KDE keeps in Settings. Check first what its pages allow without changing KDE's program
- [ ] **A side panel with round gauges, like a car's instrument cluster** (Sam, December 25), as a choice next to the one with bars: processor, graphics, memory and heat, with a needle. Our own design. First check that the panel program in the image can draw it, and measure that it costs no more than the bars
- [ ] **Streaming services as web apps from Chrome or Brave** (Sam's idea, December 27: he uses YouTube that way on Windows). The service's own website in its own window, with its own icon in the start menu, in place of the community launcher. The browser fetches the icon from the service itself, so we ship nobody's logo
  - Sam again on December 29, on his desktop: the YouTube button on the Apps page only opens Firefox with tabs and an address bar. He wants its own window and its own icon, like on Windows. So the website cards on Apps count too, not only the Streaming page
  - The icon: with Chrome from Flathub on Plasma 6.8.2, `--env=CHROME_WEB_APP_DESKTOP_ID_PREFIX=com.google.Chrome.flextop.` in Chrome's start command brings a web app's own icon back in the taskbar (KDE bug 527431, someone's comment). Test it on our system
  - Firefox can do this on Windows. For Linux it's in development, so look again before building
  - Chrome does this on Linux too, and Google calls it a web app. To test on our system: Chrome from Flathub keeps the app grouped under Chrome's own icon ([report](https://github.com/flathub/com.google.Chrome/issues/435)), and some people say that Brave's web apps don't show up in the menu on Linux ([report](https://community.brave.app/t/brave-pwas-on-linux-do-not-appear-in-application-menu-and-require-manual-launch-via-brave-apps/647785))
  - A website can't be installed that way by our button alone: the browser asks the person. Try making the window and the icon ourselves
  - Needs Chrome or Brave on the PC. If neither is there, say so and offer to install one
  - Try each service signed in before it goes on the page. Disney+ is known to have had trouble with copy protection on Linux
  - VacuumTube stays as a second choice for YouTube, under its own name and icon
- [ ] **No terminal for the rest** (Sam ran into it again on December 28, installing OpenRGB on his desktop, and put it in 0.9): More apps, Streaming, RGB lights, Fortnite check, WinBoat, security lab, Manage, Tweaks, Repair. Installing shows the same progress bar on the card as on the Apps page. The text stays behind "Show details"
  - OpenRGB first. Its recipe also installs Gear Lever, opens it, and leaves two clicks to the person ("Unlock", then "Move to the app menu"). It should be one click, and in the start menu after it. Check if Flathub's OpenRGB finds the same parts as the one he has: four memory sticks, the ASUS board, his mouse and keyboard
  - An app from a single file (AppImage) shows as "AppRun.wrapped" in the side panel. Show its own name
- [ ] A picture of the task manager for the website (Sam's idea). Taken on a PC where the red bar is gone, and added with the next published version

Website:

- [ ] In the VMware steps: how to start the ISO next to Windows, with Sam's pictures [19 and 20](screenshots/dual-boot-vmware) (December 27). Without "Power On to Firmware" people land in Windows and get confused
- [ ] The dual boot guide as its own page, with Shift + Shut down as a step before the install (Sam, December 27). It's step 3 in [dual-boot.md](dual-boot.md) already. Goes live with the first public version that has dual boot
- [ ] The time comparison from December 26, same laptop and same virtual machine, one run each: Windows 11 about 27 minutes to the desktop with its updates skipped, Framewraith about 16. Say how it was measured. Better with a second run each

- [ ] **Screens on water coolers** (Sam, January 1). Later, after 1.0. Looked up that day: for ASUS's Ryujin III there are several Linux projects (pictures, GIFs, temperatures), like zaclanzon/ryujin-iii-lcd-linux. For the first Ryujin (0b05:18ae, 160 x 128, Sam's) none was found, and liquidctl only knows II and III. What it would take: record what Armoury Crate sends on his Windows drive, then send the same from Linux. Could become a small project of its own
- [ ] **A "Lights" page with one-click themes** (Sam, December 28; for later, he hasn't picked a version). OpenRGB stays the engine. Read on December 28:
  - From Sam's test on January 1: fans and light strips on the board's own headers need a number of lights first (it's 0), so the page has to ask for that or set it. And an effect needs one clear On button, because OpenRGB's own page confused him
  - OpenRGB is open source (GPL 2) and can be changed, but we don't have to: it takes commands from other programs, so the Hub can have the buttons
  - Its own Effects Plugin has rainbow wave, breathing, color cycling, music and moving pictures. 1.1 is from October 16, 2026, with a file for Linux. The plugin's API number has to match OpenRGB's (1.0 and 1.1 use 5): check which OpenRGB Bazzite's recipe installs
  - First step: install the plugin together with OpenRGB. Second: themes like Christmas and Halloween that we make ourselves, never ASUS's files
  - ASUS's lights from a few words use AI. Ours wouldn't, or only if someone turns it on
  - Someone wrote that two OpenRGB windows at once can break ASUS lights. Not confirmed: check it, and only let one open
- [ ] **Fans: CoolerControl in the Hub, opt-in** (Sam, December 28). Bazzite has a recipe. Linux knows his board, the ROG Crosshair VIII Hero (Wi-Fi), for heat and fan speed. If it can also change the speed is a test on his desktop. The BIOS can always do it

Sam, December 30, while testing 0.8.1:

- [ ] The second group of our own icons: text editor, zip tool, Hardware monitor, lock screen, app installer, Help, file types, and the signs for warning, error and information. The first group is in 0.8.2. App logos stay as their makers drew them, and so do the small signs by the clock
- [ ] A second set of icons for the Mac layout: familiar to people who come from a Mac, and clearly our own. Nothing that copies Apple's. They switch together with the layout. The design is there and Sam likes it (December 30): our objects on a dark, rounded tile. Folders inside Files come without the tile, because at 22 pixels it makes them too small
- [ ] A better looking terminal. The design is final and Sam likes it (December 30):
  - Background `#0B1013`, 95% solid. Letters: DejaVu Sans Mono. The arrow `#2FE39B`
  - Normal: `#202C32 #FF808A #2FE39B #F2B84B #85B7FF #C6A3F9 #71D6E5 #D5DFE5`
  - Bright: `#9FB0BA #FFA8AF #87F8C8 #FFDA8A #B2D3FF #E0C5FF #A8EFF7 #F4F7F9`
  - The greeting: the name with its version, and one line about `commands`
  - The line to type on: the folder and a green arrow, no user name and no PC name. **Connected to another PC over SSH, its name shows,** so nobody types in the wrong one
  - A mistyped command says so in plain words, with the command that comes closest
  - The title says Terminal only
- [ ] A new side panel, one for each choice on the Appearance page. Network doesn't read well, and something is missing. A new design comes first. It has to stay light: conky, at most 10% of one core
  - The design is final and Sam likes it (December 30). Gaming: two gauges (graphics and processor) with heat in C and F, graphics memory, speed, memory, power, disk, network, using the most. Light: three bars, power, network, using the most, free space. Work: storage, network, protection, memory, using the most
  - Every bar shows what's used. The gauge turns amber when it's warm and red when it's hot, with a word under it. No app twice in the list
  - Gaming is about 945 pixels tall. On a smaller screen it leaves out parts from the bottom
  - Measure it with Shadow of the Tomb Raider before it goes in, also on the second monitor. A clock with seconds there cost 2 to 3 frames
- [ ] A free check of the code with Aikido before 1.0, next to CodeRabbit. Sam signs up himself, for this repo only

## Moved to after 1.0

- [ ] A small Easter egg on the website about building this with an AI helper, like an inventor and his workshop assistant (Sam, December 29). In our own words and pictures, no movie clips or characters
- [ ] **Screen modes with one click, in the Hub** (Sam, December 29, for 1.0 or after): Normal, Vivid, Movie, Gaming and Eye care, like Armoury Crate on ASUS laptops. Eye care: KDE's Night Light does it, plus less brightness. Vivid and Movie: a color profile per screen, try it on both of his monitors. HDR only where the monitor has it. Always one click back to Normal, and off by itself for photo work
- [ ] **Theme packs with one click** (asked again on December 29): icons, colors, wallpaper and lights together, like a cyberpunk one. Close to Windows in feel, with our own or free icons, never Microsoft's. Belongs to "make it yours"
- [ ] **Framewraith Light** (Sam, December 29, after 1.0; on the roadmap as "A light edition for older PCs"). For entry-level and older PCs: the web, email, documents. Full or Light, chosen in the installer or as a second download, with the difference in plain words
  - Fewer parts: drivers for one graphics card maker only (AMD and Intel, or Nvidia), fewer effects, no side panel, no game parts. Each choice is an image of its own that has to be built, tested and updated every week, so start with one
  - Measure first on a real cheap PC with 4 GB of memory. Today we say 8 GB, and Bazzite's limits are UEFI, a 64-bit Intel or AMD processor with 4 cores and 8 GB. Fedora's own smaller base (Kinoite) may be the better start
  - No Raspberry Pi (Sam dropped it on December 29)
- [ ] **Framewraith for Chromebooks** (Sam, December 29, after 1.0): the same name and feel, and it may be built on something other than Bazzite. He has two Chromebooks to test on
  - First: their exact models, the chip (Intel, AMD or ARM), memory and storage. Then look up if other firmware exists for them, and if sound, touchpad and keyboard work in Linux
  - Compare a few bases on the same Chromebook, Fedora Kinoite first, because most of our parts are made for Fedora and KDE. Then see which of our parts can move over: the Hub, the layouts, the look, Help
  - Try a ready Linux on one of them before building anything of our own
  - Changing it erases the Chromebook, and going back has to be possible: write that down first. Never promise "runs on Chromebooks", only name models that were tested
- [ ] **A Family page in the Hub** (Sam said yes on December 29, for after 1.0). A child's account without admin rights, screen time per day, bedtime, and a web filter, all from one page
  - The two things that matter most to him: screen time, and blocking adult sites and other sites that are bad for children. Those two first, the rest later
  - The filter should also turn on safe search and YouTube's restricted mode, and hold for every browser and for the Hub's own Tor Browser and VPN, which would get around it. A child's account shouldn't be able to install those
  - Say on the page that no filter catches everything
  - Screen time: Timekpr-nExT, works on KDE. It's a system package with a service, so see how it fits our image, and if it's still looked after. Also look at LiFE Parental Control, made for KDE and in beta in March 2026
  - Websites: Family Link's website rules do work in Chrome on Linux, but only while the child stays signed in to Chrome, and not in other browsers. A filter for the whole PC (a family DNS) closes that gap, and browsers' own encrypted DNS has to be off for it
  - Screen time and app limits from Family Link don't work on Linux
- [ ] **Our own website blocker in the Hub** (Sam's idea, December 30. He decided: after 1.0, in a repository of its own, and we start building now). The idea came from an ad for a Pi-hole project
  - A page with: a switch for ads and trackers, a switch for adult sites, a box to type a site to block, a list of sites to always allow, "pause for 10 minutes", and what was blocked
  - **No AI in it, a regular program like GlassWire** (Sam)
  - Later, not right away: scam sites and scam mails, and packages for Ubuntu, Debian and Mint (Sam, December 31). The list is in its `docs/plan.md`
  - Version 0.2 is in its own repository, `framewraith-shield`, private for now, with the new design in it. It blocks in the tests, with the real engine and lists. It never ran on a real PC
  - **The new design (December 31):** a dark window with a menu on the left, green cards, a big shield, the northern lights and mountains, bars next to the most blocked sites, and a line at the bottom that says if it's on. **Sam picked the name on it: Framewraith Shield**
  - To change in the design: no VW logo, no logos of Google, YouTube or TikTok. Separate pages, not everything on one. It has to work in a small window too
  - Idea with it: a child's account can't turn it off. Version 0.1 already asks for the admin password for every change, not tested on a real PC yet
  - We build the page, not the engine. First choice to try: dnscrypt-proxy on the PC itself, which blocks by name and has a weekly schedule. Compare with AdGuard Home. Not tested yet: how it fits next to systemd-resolved, and which block lists may be used (their licenses)
  - It has to work together with the switch for encrypted DNS (`libexec/switchkit/privacy`), which uses the same setting
  - Off until someone turns it on, and an update never changes it
  - Limits to say on the page: it blocks whole sites, not one page. It can't take out ads that come from the same address as the video, like YouTube's. A VPN, Tor Browser and a browser's own encrypted DNS go around it. Someone with the admin password can turn it off
  - Test: hotel and airport login pages, VPN on and off, games online, sleep and wake, and that the internet still works if the blocker stops
- [ ] **A family filter for the whole home, as a project of its own** (Sam's idea, December 29; a separate repository, not part of Framewraith). A small Linux box next to the router from the internet provider: blocks adult and bad sites for every device, with a simple page to manage it. Look at what's there first (AdGuard Home, Pi-hole, OPNsense): the useful part would be a setup that anyone can follow
- [ ] **Framewraith from a USB stick, and it remembers** (Sam, December 29, like Kali Linux). Our ISO already starts from the stick without installing, but forgets everything. Missing: a part of the stick that keeps files and settings. He's fine with more storage for that once people use Framewraith
- [ ] **For people who'd buy a Chromebook** (Sam, December 29): a part on the website for those who mostly read email, write documents and browse. What Framewraith does beyond a Chromebook, with sources, and without saying that it runs on one
- [ ] The monthly ISO by itself (`AUTO_RELEASE`): Sam wants it after 1.0. An email tells him that a build is out, he puts it on his desktop, and says if something is wrong

- [ ] Framewraith on a PS5, only an idea (Sam, December 29). Read that day: `VivaLaVent/ps5-bazzite-deck` on GitHub already starts Bazzite on a PS5 and is a bootc image like ours, so ours might fit on top. Not tested. It needs a hacked console with the right system software, and PS5 discs won't run on Linux. Don't buy a console for it before 1.0

- [ ] Clear names for our own lines in the startup menu: "Start Framewraith" and "Framewraith, the version before". The system writes these lines itself at every update, so ours would be overwritten. Look for a way that can't stop a PC from starting
- [ ] Later, to look at: [efibootnext](https://github.com/graingert/efibootnext) puts a BitLocker-safe Windows line in the menu itself. It's made for Ubuntu, and it loads Linux first to do it, so it's slow
- The main page of Settings in the style of Windows 11, motherboard tools, deleted files, USB protection, the music and video group, German. Details are in the older list below
- Everything under "make it yours", Windows apps in their own windows, the Rescue USB entry, and the driver pages, each with its own list in this file

## Moved to other versions: the older 0.8 list, for the details

What was open here is in the lists above since December 28.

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

Also written down on December 25:

- [x] **The Repair page in plain words** (seen on December 25). "Rollback to the prior Framewraith deployment" does nearly the same as Go back on the Updates page: keep one. "Terminate all Wine/Proton processes" becomes something like "Close a stuck Windows game". "Restart PipeWire service" becomes "Fix the sound". Tools for experts, like saving kernel panics, go below the rest
- [x] **The Updates window** (seen on December 25):
  - Use the wide logo with the name Framewraith in place of the square one (Sam's idea). The app has a square space for it, so the wide one would be tiny there. It goes in our own Update window
  - One clear button, "Check for updates", like Windows. Now there are two for the same thing: "Start update" and "Click to update System Image and Software"
  - **Look first, then ask** (Sam, December 26, updating 0.7.1 to 0.7.2): "it should first scan, say new update available and then give the option. This is going to update without even saying what version we are going to." So:
    1. Opening the window only looks. It downloads nothing
    2. "Framewraith 0.7.2 is available. You have 0.7.1", with the build date, the size of the download, and what's new in a few lines
    3. Two buttons: **Update now** and **Later**. The apps are listed under it with their own versions
    4. While it runs: what it's doing and how far it is. At the end: "Ready. Restart to start using 0.7.2", with **Restart now** and **Later**
    5. No internet, or the check failed: say that, never "You're up to date"
    - For this the system image has to carry its version, date and short notes, so the window can read them without downloading it. Check what `bootc upgrade --check` gives
    6. **When you were away** (Sam, December 26: "I can't tell when it finished"): a message that stays until you've seen it, "0.7.2 is ready since 7:14 PM. Restart to use it". The page shows the same after signing in again, with the time it started, the time it finished and if it worked. Find out why the window was gone after the screen had locked
  - Sam first clicked "Update only your apps" by mistake, because it's on the same page and looks alike. With one window that goes away
  - "Brew" and "Flatpak" mean nothing to someone from Windows: "Command-line tools" and "Apps"
  - When nothing was new, say "You're up to date" and don't offer a restart. "System Updated!" sounds like something changed
  - "Toggle Console" becomes "Show details", and "Reboot System" becomes "Restart". If the app can't be changed safely, do this in our own one Update window instead

### Windows and Framewraith on one PC, the rest

- [x] Our name on top of the startup menu, in place of "GNU GRUB". It needs a theme, and Secure Boot may refuse its files

### Drives, the way Windows people expect them

Sam asked on December 25, after opening Files on 0.5. A known problem of Fedora's read-only desktops ([Fedora KDE](https://pagure.io/fedora-kde/SIG/issue/624)).

### Copy and paste with VMware

The plan: [ovt-wayland](https://github.com/goproslowyo/ovt-wayland), a rebuilt open-vm-tools with builds for Fedora 45 and Bazzite. It says text, pictures, files and dragging work both ways on KDE.

- **Why it moved out of 0.6 (December 25):** its newest releases have no files for Fedora 45, which is what we use. Its December 7, 15 and 21 releases have files for older Fedoras only. For 0.7, build it ourselves from its source with Fedora's own package, on GitHub
- No cost on a real PC: the VMware service only starts inside VMware
- One person keeps it up, and the changes are large. Use one fixed version, check its checksum, and never download "latest"
- If it doesn't fit a newer Fedora, the build uses Fedora's own version again instead of stopping
- Our own clipboard helper goes away when this works, so two things don't fight over the clipboard

**The full test, on the version that has it** (Sam's decision on December 25: test the new version, not the one it replaces). Every line gets a result in the test log. Use new text each time, so an old copy can't pass for a new one:

### Faster

**Looked up on December 28:** Bazzite's kernel, its two gaming schedulers and compressed memory are in our build already. A tester measured Bazzite's start at 14.8 seconds, and plain Fedora 45 at 11.1 ([source](https://computingforgeeks.com/fedora-vs-bazzite/)), so about 4 seconds are in what starts by itself. Tweak guides promise more frames without showing how they measured. Those stay out until our own test says something else.

**The rule:** measure first, change one thing, measure again on the same PC. What makes no difference gets left out. The kernel stays as it is, because anti-cheat depends on it.

Measured on 0.5 in GitHub's virtual machine: startup 23 seconds, 1.8 GB of memory in use, install 4 minutes 12.

Startup:

Memory:

Install:

Games:

- [ ] Measure one real game on a real PC before changing anything

### The black screen at startup

It belongs to the startup menu (GRUB), before Linux runs. It does one thing at a time, and that's loading the system, so an animation can't run next to it. The pulsing logo starts on the next screen.

1. **Done in 0.6:** the name drawn with plain characters in green, and "Loading" under it. Needs nothing extra, and works with Secure Boot
2. **Make it shorter:** 23 seconds in VMware on Sam's laptop, 46 on the first start. The startup file (153 MB) is what loads. How long it takes on a real PC isn't measured
3. **Real picture of the logo:** only after a test with Secure Boot on. People report that pictures and themes there were ignored, and some that the PC hung after an update. A PC that doesn't start is worse than a plain screen
