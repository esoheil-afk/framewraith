# Test log

The tests called 0.2.1, 0.2.2 and 0.3 here all said "0.3" on the screen. [Every build](builds.md) explains why.

What happened when somebody really tried a build, what was confusing, and what we changed because of it.

## 0.2 beta (2026.12.23), VMware Workstation Pro 26H2, December 23, 2026

Tested by Sam. Host: Windows 11 laptop, Intel Core i5-12500H. Virtual machine: 4 cores, 12 GB of memory, 80 GB NVMe disk, 3D graphics on.

### Results

| Check | Result |
|---|---|
| Starts from the ISO | Yes with UEFI. No with BIOS, which is VMware's default |
| Reaches the desktop | Yes, about 3 minutes after the start menu |
| Wallpaper and taskbar | Show up. Some icons are blank |
| Sees the virtual disk | Yes, 80 GB |
| Installs and restarts | Yes, after about an hour and a half |
| Welcome page after login | Yes. All three desktop styles work. It still said "Bazzite Portal" |
| No AI by default | Not tested yet on an installed system. The welcome page lists the Claude and ChatGPT installers |

### What we found

| # | Found | Plan |
|---|---|---|
| 1 | With BIOS the virtual machine skips the ISO and shows a network boot error | Fixed on the website: its own UEFI step |
| 2 | VMware's setup pages leave beginners guessing, and it can save the virtual machine inside OneDrive | Fixed on the website: every page explained |
| 3 | After "Booting Launch Framewraith Installer" nothing moves for a while. It looks broken | 0.3 |
| 4 | The loading screen shows a small circle, no message and the Bazzite logo | 0.3 |
| 5 | The start menu is only up for 3 seconds | 0.3 |
| 6 | The welcome page opens before anything is installed, so it looks like Framewraith is already on the PC | 0.3 |
| 7 | A Bazzite announcement about Fcitx5 pops up. It means nothing to a new user | 0.3 |
| 8 | "Bazzite Portal" and "Manage Bazzite" still appear in the welcome page | 0.3 |
| 9 | "Install to Hard Drive" and two taskbar buttons have blank icons | 0.3 |
| 10 | Claude and ChatGPT are listed on the first page people see | 0.3, already planned: they move to the optional folder |
| 11 | The copy step says nothing while it works. It looks stuck | 0.3: a real progress bar. `ostree refs --repo=/mnt/sysroot/ostree/repo \| grep -c blob` counts the finished layers |
| 12 | With 3D graphics on, VMware's Linux graphics driver (`vmwgfx`) fails over and over with the KDE desktop and floods the log. Others have reported the same error | Fixed on the website: 3D off |
| 13 | The installer shows the Bazzite logo and its blue and purple colors | 0.3 |
| 14 | The installer's date page shows a time 5 hours behind the clock on the taskbar, for a PC in New York | To check |
| 15 | The clock runs on universal time until the time zone is set, and drifts in the virtual machine | To check |

### Install speed

| Try | Settings | Copy speed | Result |
|---|---|---|---|
| 1 | 3D on, side channel mitigations on | About 0.25 GB a minute | Stopped by hand after about 40 minutes, still copying |
| 2 | Both off | About 0.36 GB a minute in the first 5 minutes | Finished in about 1 hour 30 minutes. The copy alone took 45 |

Both settings changed at once, so we don't know how much each one helped.

The laptop had Windows' Memory Integrity on, so VMware ran on top of the Windows hypervisor (`Monitor Mode: ULM` in `vmware.log`). That mode is known to be slow. Expect a different time on a real PC.

### Startup

The installed 0.2 took about 4 minutes from restart to the login screen, about 2 of them on a black screen with nothing but "Booting". The first start also prepared the system a second time and restarted by itself, to add one Bluetooth setting.

## 0.2.1, automatic test on GitHub, December 23, 2026

No person has tried this one. GitHub installed it in its own virtual machine, which is faster than the laptop above, so the times can't be compared directly.

| Check | Result |
|---|---|
| Starts from the ISO | Yes. The first window was up within 48 seconds |
| Installs | Yes, in 4 minutes 12 seconds |
| ISO size | 8.4 GB (0.2 was 8.9 GB) |
| Starts after the install | It started, but only to a text login. The test installs without a window, and that makes the installer pick text mode. Being tested again |

The repeat of that test, started the way a person's PC starts, reached the login screen and the desktop. It installed in 4 minutes 11 seconds.

## 0.2.2, automatic test on GitHub, December 23, 2026

Still no person. The test skips the installer's own pages, so clicking through them is not tested.

| Check | Result |
|---|---|
| Installs | Yes, in 5 minutes 42 seconds |
| ISO size | 8.9 GB (8.3 GB the way Windows counts it) |
| Starts after the install | Yes, in about 30 seconds, without restarting by itself |
| Login screen | Our picture and logo, no Bazzite |
| Welcome window, app folder, live PC panel | All show up |
| AI apps installed | None |
| Small things to fix | The Welcome window has a generic icon on the taskbar. The installer's top bar is green instead of dark. The Nvidia container service fails when there is no Nvidia card, which is harmless. The black "Booting" screen has no message yet |

## 0.2.2, VMware Workstation Pro 26H2, December 23, 2026

Tested by Sam on the same laptop as 0.2. The install and the first start are done.

| Check | 0.2 | 0.2.2 |
|---|---|---|
| Copying the system | 45 minutes | About 5 minutes (12.9 of 13.0 GB after 4 minutes 55 seconds) |
| Whole install | About 1 hour 30 minutes | About 12 minutes (started at 9:32 PM, finished page on screen at 9:44 PM) |
| Restart to login screen | About 4 minutes | 1 minute 56 seconds from the moment Linux starts (`systemd-analyze`: kernel 20 s, initrd 6 s, the rest 1 min 30 s). The black "Booting" screen before that wasn't timed. Sam: a lot faster than 0.2 |
| Extra restart on the first start | Yes | None (`journalctl --list-boots` shows one start) |
| Steam opens by itself | Not checked | No sign of it in the photos after login |
| Welcome window | "Bazzite Portal" | Our own. Sam: the menu looks great |
| Clock on the installed system | Not checked | Right: 9:55 PM, December 23 |

What he said: the ISO starts much faster, the loading message shows up, and the logo and icons are right. The bright green bar on top of the installer hides the logo.

He called the install time acceptable, and a significant improvement.

| # | Found | Plan |
|---|---|---|
| 1 | The green bar on top hides the logo. 0.2.2 already had a rule for a dark bar, but it used a name that this version of Fedora's installer doesn't have | Rewritten for the version we ship. Check it in the next test's pictures |
| 2 | The live clock showed New York time at first (21:21), then jumped 5 hours ahead (02:44) during the install. The likely cause: VMware passes on local time, the live system reads it as universal time, and the correct universal time arrives from the internet later | Get the time from the internet first, then set the time zone |
| 3 | The last page says "Successfully installed" and "Reboot", with no time | Replaced with "Done in 12 minutes" and "Restart now" |
| 4 | The date on the taskbar is day first (24 12 2026). Sam wants 12/24/2026, and 24-hour time is fine | US systems show month first, with 24-hour time |
| 5 | "Booting Framewraith 0.3 (ostree:0)" on a black screen tells a new user nothing. Sam asked for a progress bar | A message there, a real progress bar on the logo screen right after, and a smaller startup file |
| 6 | The terminal is see-through, so the text of the window behind it mixes with the commands | Barely see-through (95% solid, was 90%). Sam likes the look |
| 7 | The Welcome window still has the generic yellow icon on the taskbar and title bar | Already changed after 0.2.2, to check in 0.3 |
| 8 | "Putting the system together" took about 4 minutes on the laptop (9:37 to 9:41 PM), against 30 seconds in GitHub's test. The copy before it took 5 | The time left now counts on that. Making the step itself faster is on the roadmap |
| 9 | The live panel says "no sensor found" for heat. VMware doesn't pass the processor's heat sensor to the virtual machine | It now says "hidden in a virtual machine", and real PCs get processor and graphics heat (AMD and Nvidia) in C and F. To check on real hardware |

## 0.3, December 23, 2026

The first try froze for 44 minutes while downloading packages from Fedora, and was stopped. The build now gives up after 20 minutes and tries again by itself.

The third try worked. Automatic test on GitHub:

| Check | Result |
|---|---|
| Installs | Yes, in 5 minutes 12 seconds |
| ISO size | 8.9 GB (8.3 GB the way Windows counts it) |
| Dark installer bar | Yes, the logo and version stand out |
| Message on the black "Booting" screen | Yes |
| Green progress bar on the loading screen | Yes. It touches the top of our logo, moved up for the next build |
| Welcome window icon | Ours |
| Clock and date on the installed system | Right: 24-hour, 12/23/2026 |
| Clock on the live desktop | Still universal time in this test, which opens the installer twice. Our helper kept listening to the first one. Rewritten for the next build. With one installer it may work, to check on the laptop |
| Heat | Says "hidden in a virtual machine" |
| Startup file | 153 MB, was 162 MB |

Sam's test in VMware on his laptop, December 24 (in progress):

| Check | Result |
|---|---|
| Ready VMware folder | Opens in VMware Workstation with the right settings, and starts to the live desktop. Didn't need the "Upgrade" VMware offers |
| Black screen to the live desktop | About 1 minute |
| Clock on the live desktop, before the installer opens | Right to the second, but in universal time. For the next build, it works out the hours from the PC's own clock and the internet time, without looking up where you are |
| Clock after the installer opens | 5 hours back (05:14 at 10:14 AM), with the right zone, New York. Fedora's installer replaces the exact time with the PC's own clock, which VMware and Windows keep in local time. Fixed in Fedora's newest code but not in a release. Same fix added to ours, for the next build |
| Opening the installer | About 50 seconds with nothing on the screen. For the next build, the window stays open and says it's opening, and Firefox is read from the ISO ahead of time. How much faster that makes it isn't measured yet |
| Install time | About 7 minutes by the laptop's clock (10:18:44 to 10:25:41), against 12 for 0.2.2 and 1 hour 30 for 0.2. The installer said 7:30 in all: disk 0:12, copy 3:25 (13 GB, 63 MB a second), setup 2:21, apps 1:32 |
| Clock speed during the install | The virtual machine's clock gained about 35 seconds in 7 minutes. Likely the same bug: after the installer put it 5 hours back, the time service slowly speeds it up to catch up. That also explains 7:30 against 7. To check with the clock fix in |
| Time left | Too long early on: 13 minutes at 5% and 9 at 16%, when about 6:20 and 5:20 were left. Close from the middle on. It trusted the slow start of the copy too much. Now goes by the last 30 seconds, in the next build |
| Details list and finish page | Both work, and Sam likes the list |
| Restart now | Works. The installed system started, not the installer |
| Black screen after the restart | About 46 seconds, against about 2 minutes in 0.2 |
| Green bar | Crosses the logo on the ISO and touches it on the installed system. The first fix would still have crossed the ISO's logo, which is taller. Now above both, with a test |
| Clock on the login screen | Right. It says 10:28 AM while the desktop uses 24-hour time |
| Startup, measured with `systemd-analyze` | 1 minute 1 second, against 1 minute 56 for 0.2.2. The slowest parts (manual pages 19 s, library list 16 s, Homebrew 10 s, app settings 10 s) are first-start work |
| Startup after two more restarts | 27 seconds (kernel 10, startup file 2, the rest 15). The black screen took 23 seconds, counted by hand, against 46 on the first start |
| Installing Brave and OpenRGB from the Welcome window | Both work |
| Switching between Windows 11, Windows 10 and Mac style | Works, no crashes |
| How protected am I? | Works. It ended with "New apps are in the start menu", which is only true for installs. Fixed for the next build |
| Privacy mode | Turns on, and websites open. It asked for a password, and nothing showed that it was on. For the next build: a switch without a password for the PC's administrator, and a green shield near the clock while it's on |
| Sound and video in Firefox | Work |
| Installing Zoom from the "Get your Windows apps" folder | Failed: it opened the icon's text in an editor. Inside a folder, KDE asks whether to open an icon with the editor or launch it. For the next build, one desktop icon opens the app list in the Welcome window instead |
| Password question in the terminal | Showed Linux's old lecture, and nothing while typing. Now plain words and stars |
| Welcome window | Opens with our icon. Easy to lose once closed: now on the desktop too. All the apps from the desktop folder are now on its Apps page |
| Virtual machines | Moved to their own page, named, with GNOME Boxes and WinBoat added. VMware Workstation and VirtualBox are listed as not available yet |
| Two update icons in the start menu | "System Updater" did the same as our "Updates". Hidden for the next build |
| Start screen text | Said to wait 10 minutes. Now says it usually takes a minute or two, and to restart after 5. In the next build |

Sam approved the look of 0.4 from pictures: a new Welcome window, "How will you use this PC?", new wallpapers and info panel, Lockdown and a file backup. Nobody has tried them on a running system yet.

## 0.4, first try, automatic test, December 24

Actions run 51632938627, commit 40b06c5, in a virtual machine on GitHub. Passed. Its file name and its screen still said 0.3, so it was replaced. The ISO called 0.4 is a new one, made after the names were fixed. See [every build](builds.md).

| Check | Result |
|---|---|
| Installs | Yes, in 5 minutes 42 seconds, against 5:12 for 0.3 on the same service |
| ISO size | 8.9 GB (8.3 GB the way Windows counts it), about the same as 0.3 |
| Clock on the live desktop, before the installer opens | Right: New York time, worked out from the PC's clock |
| Clock after the installer opens | Right. The 5-hour jump is gone. The test picks Los Angeles in the installer, and the desktop follows |
| Clock on the login screen and installed desktop | Right |
| Green bar | Clear of our logo |
| Startup | 34 seconds on the first start, against 29 for 0.3 |
| New Welcome window | Opens with the three choices |
| New wallpapers, login screen and panel | Show up |
| Desktop icons | "Get your Windows apps" and "Welcome", nothing else |
| Nvidia service on a PC without an Nvidia card | Fails 6 times at startup and gives up. Same in 0.3. To skip when there's no Nvidia card |

Not tried yet: choosing Gaming or Work, Lockdown, the privacy switch and shield, the backup, updating from 0.3 and going back.

## 0.4, automatic test, December 24

Actions run 51652129442, commit 5f3f52b. Passed. This is the one to test.

| Check | Result |
|---|---|
| Installs | Yes, in 7 minutes 12 seconds. The first try took 5:42 on the same service. GitHub gives each test a different PC, so small differences don't mean much |
| ISO size | 8.9 GB (8.3 GB the way Windows counts it) |
| Name | "Version 0.4 (build 12242026)" in the installer. 0.4 in the startup menu, the Welcome window and the panel |
| Clock | Right from the live desktop to the installed system |
| Services that fail at startup | None. The Nvidia one is now skipped without an Nvidia card |
| Startup, first start | 37 seconds |
| Memory at rest, with the Welcome window open | 1.8 GB of 9.7 |
| Help page | Listed in the Welcome window. Not opened in this test |

Not tried yet: Gaming and Work, Help, Lockdown and its shortcut, the privacy switch and shield, the backup, Kdenlive, updating from 0.3 and going back.

## 0.4, VMware Workstation Pro, December 24

On the owner's laptop (Intel i5-12500H, Hyper-V on in Windows).

| Check | Result |
|---|---|
| Live desktop | Starts. Wallpaper, side panel and the "Welcome to Framewraith" window show up |
| Name | "Version 0.4 (12242026), live" in the panel. Same as the file |
| Clock | Right. 16:20:15, the same second as Windows, and the date is right. It was wrong in 0.2.2 and 0.3 |
| Memory, live desktop | 1.64 GB of 11.7 |
| Opening the installer | A few seconds. The window dims and the button says it's opening. In 0.3 it took about 50 seconds with nothing on the screen |
| Welcome window while the installer opens | Gets wider, because the button's new text is longer. Looks only. Fixed in the code for the next build |
| Clock after the installer opens | Right: 16:24:56 at 4:25 PM. The 5-hour jump from 0.3 is gone on the laptop too |
| Install screen | Works. Version matches the file. Disk prepared in 0:10, against 0:12 in 0.3. The copy was at 8.5 of 13.0 GB after 2:15, 68 MB a second |
| Side panel behind the installer | The installer covers its left half, so numbers show without their names. Looks only |
| Install time | 5 minutes 50 seconds, against 7:30 for 0.3 on the same laptop. Disk 0:10 (0:12), copy 3:16 (3:25), setup 0:50 (2:21), apps and finishing 1:34 (1:32). Nearly all of the difference is in the setup part. Our code for that part didn't change, so we don't know why, and one run each isn't proof |
| Clock at the end of the install | Right: 16:28:39, the same second as Windows |
| Installer window | Can't be moved with the mouse or minimized, and it covers the side panel. The installer runs in Firefox, and its theme hides the title bar. For 0.5 |
| First restart | A blue "Perform MOK management" screen. Normal: the installer asked to add the Secure Boot key. It waits until someone answers, and nothing explains it. Now on the website's beta page. GitHub's test never sees it, because its virtual PC has no Secure Boot |
| Starting screen on the installed system | Our name, green bar and logo, nothing overlapping |
| Welcome window | Opens after signing in, says Version 0.4, and shows the three choices. All text and icons fit |
| Clock on the installed system | Right: 16:33:39 at 4:33 PM |
| Choosing All gaming | Works. The wallpaper changes to the car in the rain and the panel shows different lines. Processor, graphics, memory, what's using the most, storage and network all show. The panel doesn't cover the car or the name |
| Welcome, Appearance page | Works. The second row is cut off at the bottom: "Wallpaper with live PC details" shows only its top half until you scroll. Looks only, for 0.5 |
| Memory on the installed system, Welcome window minimized | 2.07 GB of 11.7 |
| Panel, "Using the most" | Works, but shows the programs' real names: kwin_wayland, plasmashell, conky. Plain names would be clearer, for 0.5 |
| Graphics load and heat | Empty. Expected in a virtual machine. To check on a real PC |
| Processor heat in the panel | Missing. 0.3 had its own Heat line, which said "hidden in a virtual machine". The new panel puts heat next to the processor's load and leaves it out when there's no sensor, so it looks like it was removed. Sam noticed. Own line again in 0.5 |
| Installing an app from Welcome (Zoom) | Works with one click. The button changes from Install to Open, and Zoom shows up in the start menu marked "New!". Free space went from 65.6 to 64.4 GB |
| Start menu over another window | Too see-through. The text behind it mixes with the menu's own small text |
| Opening Zoom | Works. Version 7.2.5 opens to its sign-in page. In 0.3 the icon opened as a text file. Not signed in, no meeting tried |
| Memory with Zoom and Welcome open | 2.72 GB of 11.7 |
| Welcome, Games page | Opens. Starting Steam at login is off, as it should be |
| Zoom's AI panel | Zoom shows its own AI panel when it opens. It's part of Zoom, not Framewraith. The Zoom card should say so, for 0.5 |
| Privacy check | Works. Firewall on, remote access off and updates automatic are good. It points out no disk encryption, privacy mode off, no VPN and Secure Boot off, all true for this virtual machine |
| Lockdown button | Works. Locks the screen right away and cuts the network: its icon has a red X after signing in. The question "Turn the internet back on?" shows up, and Sam likes it. The open windows were still there. The network came back after "Turn it on". The shortcut, Windows key + Shift + L, doesn't suit a virtual machine: Windows uses Windows key + L to lock the laptop. Changed to Ctrl + Shift + F12 in the code, not in this ISO |
| Lockdown's question window | Has a purple question mark and a generic taskbar icon. A lock would fit better, for 0.5 |
| Privacy mode | Turns on. **The green shield doesn't show:** there's an empty gap near the clock where it should be. The build adds the picture after the system's icon list was made, so the desktop doesn't find it. The same thing happened in a small copy of that setup, and making the list again fixed it. Confirmed on the laptop: pointing at the gap shows the shield's own note, "Privacy mode is on". Fixed in the code, not in this ISO |
| Typing "clock" in the start menu | Help comes up first, then the system's own Date & Time. Clicking Help while Welcome is open switches that window to the Help page. No new window opens, so Sam thought nothing had happened. For 0.5. The search inside Help works: "clock" leaves the one right answer |
| Turning privacy mode off | Works. The switch goes off and the gap near the clock closes |
| Finding updates | Hard. They're on two pages, Your PC and Manage, and in the start menu. Sam looked in Manage and called it a bit hidden. For 0.5 |
| Update Now, on the Manage page | **Shows a tip that says "Bazzite Updater" and points to an app that isn't in our menu.** That button comes from Bazzite's own list of tools. Taken out of the code. Not fixed in this ISO |
| The window behind it, System Updater | Opens, with our logo. Sam wants this one, without a terminal in front of it. In the code, Updates now opens it directly, on Your PC and in the start menu. Hidden from it: Rebase Helper, which can switch a PC to one of Bazzite's own systems, and Bazzite's announcements. It said "Last Update: 21 December", the date of the Bazzite version underneath. Now it uses ours. Not tested yet |
| System Updater, Start update | Works. A bar for each part: System and Brew finished, Flatpak (the apps) was still going in the screenshot. There was no newer system to install, so updating the system itself is still to test, from 0.3 |
| Installing an app shows a terminal full of text | It works, but Sam says people new to Linux may think they're being hacked. In the code, the app's card now shows a progress bar instead. If it fails: See why and Try again. Tried with a pretend installer, not with real Flatpak yet |
| VLC from the Apps page | Works: installs, opens, and plays a video with sound. 3D acceleration was off, as our setup says |
| Kdenlive from the Apps page | Installs and opens, with its first setup page and then the editor. No video edited yet |
| Backup, from the Your PC page | Pika Backup installs and opens, and a backup can be set up. It covers the home folder and skips caches. It also accepts a folder on the same drive, which wouldn't survive a broken drive. No backup or restore run yet |
| Copy and paste of text from Windows | Worked, then stopped, with the machine suspended and resumed in between. Pasting gave text copied about an hour before. Not checked again after a restart |
| Copying a file from Windows | **Doesn't work.** Pasting makes a file called "pasted file.txt" with `file:/tmp/VMwareDnD/.../new 3.txt` inside, which is the address of the real file. Most likely our own clipboard helper: it takes any text and passes it on as plain text, and a file's address counts as text. The code now leaves files alone. To check in the next build |
| Dragging a file from Windows | Doesn't work. A known problem in VMware's Linux tools with this kind of desktop (Wayland): https://github.com/vmware/open-vm-tools/issues/792 |
| Start menu search | Finds VLC and Zoom. A heading says "Bazzite Portal Actions". The add-on behind it is out of the code |
| Restart | Comes back to the Work desktop, with the apps still there. 1.81 GB of memory in use after a minute |
| Going back, from the terminal version of Updates | Asks for the password in the terminal. Sam wants a normal window. The new Updates window uses rpm-ostree, which should ask through KDE. To check in the next build |
| Choosing Work | Works. Studio wallpaper, Protection first in the panel, and Steam leaves the taskbar |
| Clock after suspending the virtual machine and resuming it | Right: 17:44:06, the same second as Windows |
| Copy and paste of text from Windows, December 25 | Still doesn't work. A known problem in VMware's Linux tools, see issue 792 above. To test on a fresh 0.5, before and after suspending |
| Start menu | Works. Sam wants it organized like Windows, for 0.6 |
| Update in the background, December 25 | The updater (`bootc`) was busy at 10:24 and gone by 10:35. Not restarted yet, so what it fetched isn't checked |
| KDE's Help Center | Opens next to our own Help, which is confusing: two helps, and this one is about KDE. Sam asked to change it, for 0.6 |

### Updating 0.3 to 0.4, on the laptop

The first time anyone updated one version to the next.

| Check | Result |
|---|---|
| Download | 301.8 MB of a 5.2 GB system. Only the part that changed |
| Time | About 5 minutes, download included, while VMware was saving a snapshot |
| Restart | "Booting Framewraith 0.4", then the new login screen, then the desktop. Welcome says Version 0.4 |
| Clock | Right |
| Password | Not asked for |
| Wallpaper | **Lost.** 0.4 left out the garage picture that 0.2 and 0.3 use, so the PC fell back to another one. Everyone on 0.2 would have had this. The picture is back in the code, and a test now stops a build that drops a wallpaper |
| Side panel | Right, and it says 0.4. Choosing All gaming works |
| Desktop icons | **The Welcome icon is missing.** Sam noticed. New icons only reach new accounts. In the code, each new icon is now added once at the first sign-in after an update, and stays away if someone deletes it. Not in this ISO |
| Going back to 0.3 | Works as far as seen: Updates, 2, password, restart, then "Booting Framewraith 0.3". The desktop after it wasn't checked |

## 0.5, automatic test, December 24

Commit 57cac74, 8.87 GB. The install and the first start ran by themselves in a virtual machine on GitHub. Nobody clicked anything, so this proves that it installs and starts, not that every button works.

| Check | Result |
|---|---|
| Install | 5 minutes 1 second (0.4 on Sam's laptop: 5:50). Copy 2:40, setup 0:35, apps 1:00, finishing 0:20, rounded |
| Startup | 29 seconds. The longest part is a help page index that is only made once |
| Memory at rest | 1.8 GB of 9.7 GB, with the Welcome window open |
| Services that failed | None |
| Firewall | Our own closed setting is on, with only the services on our list |
| Background updates | The new check runs and says yes, as it should on a fresh install |
| Desktop icons | Documents, Get your Windows apps, Settings, This PC and Welcome |
| Side panel | Heat has its own line and says "hidden in a virtual machine" |
| Name and clock | Framewraith 0.5 everywhere, right time in the live session and after the install |

### The public 0.5, automatic test, December 24

Built again from `main`, squeezed smaller: 8.36 GB. It went onto the website after this test.

| Check | Result |
|---|---|
| Install | 4 minutes 12 seconds |
| Startup | 23 seconds |
| Memory at rest | 1.8 GB |
| Services that failed | None |
| Firewall | Closed |
| Updates come from | The normal channel (`latest`) |

## 0.5, VMware Workstation Pro, December 25

On Sam's laptop (Intel i5-12500H), the public ISO in its own ready-made folder.

| Check | Result |
|---|---|
| Starts from the ISO | Yes. "Booting Start Framewraith" with our loading message under it. Sam wants the name big and in green there too, for 0.6 |
| Live desktop | Starts. The window says nothing is installed yet and the disk hasn't been touched. The side panel came a little later, within a minute |
| Name | "Version 0.5 (12242026), live" in the panel and "Version 0.5 (build 12242026)" in the installer. Same as the file |
| Clock | Right all the way: the same second as Windows at 11:15:52, 11:16:50, 11:18:29 and 11:19:19 |
| Memory, live desktop | 1.62 GB of 11.7 (0.4: 1.64) |
| Heat in the side panel | Its own line now, for the processor and the graphics card: "hidden in a virtual machine" |
| Time left | **Wrong.** "About 87 minutes left" at 50%, in step 3, when about 2 were left. The install itself was fine. Cause found, see the [checklist](next-build.md) |
| Install time | **7 minutes 43 seconds,** slower than 0.4 on the same laptop (5:50). Disk 0:11 (0:10), copy 3:41 (3:16), setup 1:49 (0:50), apps and finishing 2:02 (1:34). Not known why yet. The 0.4 virtual machine was suspended about a minute before, and one run each isn't proof |
| Slides | Shorter, and nothing is cut off. "Stuck? Type a word" is a bad title on an install screen: it looks like the install is stuck |
| Last page | "Done in 8 minutes", the step list, and what to pick on the blue Secure Boot screen |
| Blue Secure Boot screen | Came up. Sam most likely picked the first line, "Continue boot", which skips adding the key. The last install page said to pick Enroll MOK, but in a paragraph that's easy to forget after the restart. No harm in this virtual machine |
| Restart to the login screen | Under 1 minute 45 seconds. The black screen was about 30 of them (0.3: 46 on the first start) |
| Login screen | Our picture, right time and date. The blurred name in the picture sits behind Restart and Shut Down, and the clock is 12-hour while the desktop uses 24-hour |
| Desktop after signing in | Right. Five icons (Documents, Get your Windows apps, Settings, This PC, Welcome), version 0.5 in the panel, firewall on, updates automatic, Steam closed |
| Clock on the installed system | Right: 11:31:20 and 11:31:35, the same second as Windows |
| Memory, Welcome window minimized | 1.97 GB of 11.7 (0.4: 2.07) |
| Welcome window | Opens by itself, says Version 0.5, and shows the three choices. **Too tall for this screen (1280 x 800): the bottom is behind the taskbar,** and only a strip of the Next button shows |
| Copy and paste of text from Windows, before suspending | Works, in Kate. **But a stray character comes along:** a small box after the text. Pasting on the desktop makes a file called "pasted file" with an unknown type, most likely because of that same character |
| Files (Dolphin) | Opens. The title says "Home - Dolphin". Sam asked what that is, and he won't be the only one |
| Drives in Files | Confusing. One disk shows up as three: a line without a name and a full red bar (the read-only system), "bazzite_xboot" (startup files), and "framewraith", which opens the system's settings folder (`/etc`) instead of anything useful |
| Copying a file from Windows | **Works.** `new 3.txt` arrived as the real file, with the right text. In 0.4 it became a file with an address in it |
| Copying text to Windows, and after suspending | Not tested on purpose. Sam decided: 0.6 replaces this part, so the full test happens there |
| Installing an app from its card (Thunderbird) | **The progress bar works.** "Installing 50%" on the card itself, and no terminal. The end of it, and opening the app, not seen yet |
| Desktop icons in a column | Works by hand: right-click, Icons, Arrange, In Rows. Looks like Windows. Six icons fit in a column on this screen (1280 x 800) |
| Thunderbird, after installing | Opens to its "Add your email address" page. No account added |
| 1Password from its card | **Works.** "Installing 76%" on the card, no terminal, then the button says Open, and it opens to its sign-in page. Not signed in |
| A window with KDE's logo next to 1Password | It looked like another password manager, says Sam. He closed it, and it didn't come back when he opened 1Password again. Most likely KDE's own password store (KWallet) asking to be set up |
| Real app icons after closing and opening the Welcome window | Still missing, also for the two installed apps |
| Welcome window, opened by hand | Fits this time: the steps, "Show at login" and the Next button all show above the taskbar. So it's only too tall when it opens by itself after signing in |
| Privacy mode | **Works, and the green shield shows near the clock.** In 0.4 there was only an empty gap |
| Lockdown's shortcut, Ctrl + Shift + F12 | **Doesn't work.** Most likely ours, not VMware's: KDE only reads an app's shortcut from its own folder (`/usr/share/kglobalaccel`), and ours is in a settings file it ignores |
| Proton VPN from its card | Installs and opens to its sign-in page. The side panel says VPN off, which is right. Not signed in |
| Update all your apps | Works. "Getting ready", then "Up to date" within 20 seconds. Everything was already current, so the progress bar during a real update has not been seen yet |
| Right click on an app in the start menu | The menu opens and has "Uninstall or Manage Add-Ons...". The words aren't the ones Windows uses |
| Uninstall or Manage Add-Ons, on Thunderbird | Opens the right page in Bazaar, no terminal. It said "Refreshing" first, and the page was up within about 30 seconds. The uninstall button is only a red trash can with no word on it |
| Removing Thunderbird in Bazaar | **Works.** It asks first, with Keep User Data (already picked) or Delete All Data, and the page goes back to Install. Right after Remove, a large picture of Thunderbird opened over the page and had to be closed. That picture sits right behind the Remove button, so most likely a second click landed on it. That is Bazaar's own window, not ours |
| The Thunderbird card in Welcome after that | **Works.** It went back to Install by itself, with Welcome only minimized, not reopened |
| Firewall, Open to my network | The message says it's open. After OK, **nothing on the screen shows it**: the card looks the same, and the side panel says On either way. Sam thought nothing had happened |
| "How protected am I?" | **Right on every line that can be checked here**, and it says the firewall is open, so the button worked. It opens in a terminal, which Sam says looks like hacking |
| Firewall, Close | **Works.** The message says Closed, and the check after it says "The firewall is on, and closed to other PCs". On an earlier try the check still said open. No message was seen that time, so most likely the click hit something else. If it happens again, look into it |
| Lockdown, from its button | **Works from start to end.** The screen locks, the network icon shows it's off, and the clipboard icon near the clock is gone. After signing in it asks to turn the internet back on, and Google opens in Firefox after that |
| Waking the locked screen | Clicking the mouse did nothing. The sign-in came up only after typing. Not ours by design. Cause unknown: VMware or KDE |
| The Updates page | Looks right: Update everything, Go back to the version before, Update only your apps. The buttons are tested next |
| The window behind Update everything | Opens, and says Framewraith, not Bazzite. Last update December 24. Left over: a purple round icon at the top left that isn't ours. Two ways to start the same update, and words like "System Image" and "Toggle Console" |
| Start update | **Works.** System, Brew and Flatpak each get a bar and a check mark, done in under 20 seconds after the first picture, with no terminal. Nothing new was out, but it says "System Updated!" |
| Is my drive failing? | **Works.** Opens KDE's drive health page, which says VMware's disk works as expected. Sam: it's in the wrong place, tools don't belong in Apps |
| Privacy mode in the side panel | Changes to On |

## 0.6, automatic test on GitHub, December 25

| What | Result |
|---|---|
| Install | 4 minutes 12 seconds. Nothing failed at startup |
| Black screen | Our name large and in green, "Loading" under it |
| Loading screen | One logo that gets lighter and darker, "Starting Framewraith", the green bar. No circle |
| Login screen | The name is at the top right. The clock is still 12-hour, on the list for 0.7 |
| Desktop | Icons in a column on the left, the Welcome window fits |
| Lockdown's shortcut, Ctrl + Shift + F12 | Works: the network was off and the screen locked after pressing it. It didn't in 0.5 |
| App pictures on the cards | 34 of them are in the system |
| Startup files' drive | Marked as hidden |
| Startup time | Missing from the log, which was cut too short. Fixed for the next build |

## 0.6, VMware Workstation Pro, Sam's laptop

December 25. All other virtual machines suspended.

| What | Result |
|---|---|
| Download | Checksum and size match. The first try stopped halfway, the second one was fine |
| The ready VMware folder | Finds the ISO and starts it |
| ISO, black screen | **Works.** FRAMEWRAITH large and in green, "Loading" and the help line under it. The letters are made of # signs, so up close they look rough |
| ISO, loading screen | **Works.** One logo that pulses, with a green glow, "Starting Framewraith" and the bar under it. No circle. It was up 24 seconds or less after the picture of the black screen. Sam: "very nice" |
| ISO, speed | Started. Sam: "seems a little faster". Not measured |
| ISO, live desktop | **Looks right.** Version 0.6 (12252026) matches the file name, the clock is right (14:26:09), 1.60 GB of memory in use, firewall on |
| Side panel | **The gap works:** it's clear which Heat belongs to the processor and which to the graphics |
| Welcome window on the ISO, "Opening..." | **Keeps its size.** But nothing moves while it waits, and everything turns gray. Sam: "it feels like something is frozen". The installer was there within 48 seconds |
| Installer, first page | Version 0.6 (build 12252026), our name and colors. It still can't be minimized or moved, which is on the list for 0.7 |
| Installer, Review and install | Names the disk (85.9 GB, VMware Virtual NVMe Disk), says "Use entire disk", and the button says "Erase data and install". Time zone found right. Clear with one disk. With two it needs plainer words, see the checklist |
| "Files" on the taskbar | The file manager shows as Files, seen on the ISO |
| Install time | **6 minutes 51 seconds.** Disk 0:11, copy 3:11 (68 MB a second), setup 1:27, apps and finishing 2:02. 0.5 took 7:43 and 0.4 took 5:50 on the same laptop. Faster than 0.5 in the copy and the setup, still slower than 0.4 in the setup and the apps. Three runs between 5:50 and 7:43, so call it about 7 minutes |
| Minutes left | **No jump anymore.** From the setup step on it was right: it said 4 with 3:28 to go, and 2 with 2:15 and with 2:00 to go. **At the start it was twice too high:** 13 with 6:02 to go, and 12 with 5:41 to go, because the copy starts slowly. The moment where everything is saved to the disk isn't in a screenshot |
| Last page | **Works.** "Done in 7 minutes", and the Secure Boot steps as a numbered list with "Don't pick Continue boot" |
| Installed system, black screen | **Works.** Sam saw FRAMEWRAITH large and in green. The seconds were not counted |
| Installed system, loading screen | **Works.** The same pulsing logo, "Starting Framewraith" and the bar. No circle |
| Blue Secure Boot screen | **Didn't come up,** while it did with 0.5. Secure Boot is off in both virtual machines. Not known if it wasn't asked for, or if it came and went by itself: it only waits a few seconds. The new steps are not tested yet |
| Login screen | **Works.** The name is at the top right, clear of the buttons, and the time is right. When the password box shows, KDE blurs the picture, and our name with it. The clock is still 12-hour (0.7) |
| First desktop | The icons go down the left side. The clock is right. The Welcome window opens by itself and fits with its bottom row, but this screen is larger than the 1280 x 800 of the 0.5 test, so the small screen is still to try |
| Side panel after signing in | **Works, a little late.** Missing in the first picture (14:43:53) and there by itself in the next one, about a minute later (14:44:56). Version 0.6, 1.98 GB of memory in use (0.5: 1.97), firewall on, updates automatic |
| Speed in daily use, 0.5 and 0.6 | Sam: "pretty snappy and fast", with 3D graphics off in VMware. Only playing a video is laggy. To check on a real PC, where the graphics card does that work |
| App icons on the Apps page | **Works for every app that gets installed:** Discord, Zoom, Telegram, Signal, Slack, Bitwarden, KeePassXC, 1Password, Spotify, VLC, OBS, Kdenlive, AnyDesk, RustDesk, Bottles and FileZilla. **The ones that open a website still have a plain globe or key:** Teams, WhatsApp, YouTube, YouTube Music, Amazon Music, TeamViewer and Proton Pass. Sam noticed that they have no logo |
| Tools out of Apps | The Apps page now ends with "Windows programs and files", with two cards. The other pages are still to look at |
| VLC from its card | **Works,** with the progress bar. At 22% at 14:50:31, 89% at 14:52:21, done by 14:52:55, so more than 2 minutes. Sam expected it to be faster. Most likely it brings shared parts with it the first time |
| Uninstall on the card | **Works.** Open with Uninstall under it, then "Uninstall VLC?", with keeping its settings already picked. VLC was gone in about 20 seconds by Sam's count, nothing else popped up, and the card says Install again. Sam: "very nice" |
| How protected am I? | **Works.** A window in our look, no terminal, with "Check again" (not pressed yet). Three things to look at: disk not encrypted, privacy mode off, Secure Boot off. No VPN is information, not a warning. Firewall closed, remote access off, updates automatic. It fits what the side panel shows and how this virtual machine is set up. Sam: "That's nice too" |
| Firewall card | **Looks right:** "Firewall is on", with Public network marked, and the side panel says On. Sam noticed there is no way to turn it off, which Windows has. Switching to Private is the next test |
| Switching to Private network | **Works.** Private network is marked, and the side panel says it in yellow. But the panel still said On at 15:01:34 and had changed by 15:02:07, and nothing popped up to say it worked. Sam: "I think something should pop up" |
| Back to Public network | **Works.** The side panel says On again, and "How protected am I?" says the firewall is on, and closed to other PCs. Still to test: that someone without administrator rights is asked for a password |
| Privacy mode on | **Works.** The switch is on, the green shield is near the clock, and a message says "Privacy mode is on". Sam: "This one looks great". The side panel still said Off in the picture, which was taken right after. A minute and a half later it said On |
| Privacy mode off | **Works.** The switch is off, the shield is gone, and a message says so. The message still shows a green shield with a check, which looks like "protected". Now on the list for 0.7 |
| Lockdown with Ctrl + Shift + F12 | **Works,** and it didn't in 0.5. The screen locked, and after signing in the network was off and the question came up. "Turn it on" brought the network back. Sam: "this time it worked perfectly" |
| A lock on Lockdown's question | **Only half.** The lock is a small gray one in the title bar. The big picture is still KDE's purple question mark, and the taskbar shows a plain window |
| Task manager with Ctrl + Shift + Esc | **Works.** Sam: "It looks nice and similar to windows 11". A red bar says the page is missing some sensors. Most likely the graphics card, which is empty in this virtual machine. To check on a real PC. The Welcome window used 306 MB while open |
| Files window | **Two fixes seen:** the Desktop folder is green like the others, and "bazzite_xboot" is gone from the drives. Sam: "I do not know if much has changed here". Still there: the line without a name and its full red bar, our disk called "framewraith", and "Dolphin" in the title |
| Restart | **Works.** The countdown from 30 with Restart Now and Cancel came up, then about 10 to 12 seconds of black by Sam's rough count, then the pulsing logo. After signing in, the icons, the clock and the side panel are there, the Welcome window opens by itself and fits the screen, and memory is at 1.76 GB. Sam: "it looks right to me". Shut down and sleep are still to test |
| Tools moved to Repair and Your PC | **Works.** "Is my drive failing?" is the first card on the Repair page, and Open shows the disk with a green check. "How fast is my drive?" and "Hardware monitor" are on the Your PC page. The rest of this page comes from upstream and is hard to read for most people: "kernel panics", "prior deployment", "kill signal" |
| Where Sam stopped on December 25, 21:26 | Next: shut down and sleep, then the rest of the test sheet, on 0.7 |

## 0.7, automatic test on GitHub, December 25

| What | Result |
|---|---|
| Install next to a pretend Windows drive | 4 minutes 12 seconds. The Windows drive is the same to the last byte |
| Finding Windows | On the ISO and on the installed system |
| Startup menu | Shows, in green, with "Start Windows". **Picking it failed:** "Windows was not found from here". Fixed in 0.7.1 |
| Restart into Windows | **Works.** The firmware started the pretend Windows |
| The PC's clock | Keeps local time now, like Windows |
| Firewall | Off, on, off until turned back on, and on again: right each time |
| Files | Our disk is "This PC (Framewraith)", and the line with the red bar is hidden |
| Website logos | Six of seven. WhatsApp's was missing |
| Not seen | The new windows on the installed system: the test couldn't open them. Fixed in the test |

## 0.7.1, automatic test on GitHub, December 26

| What | Result |
|---|---|
| Windows from the startup menu | **Works.** A line about a missing device shows first, then "Waking up the other drives", then the pretend Windows |
| Windows from the button | **Works** |
| Windows drive after the install | Unchanged to the last byte |
| Install time | 8 minutes 52 seconds, and 38 seconds to start. 0.7 took 4:12 and 22 on a faster GitHub machine. The time on Sam's laptop is the one that counts |
| Seen in the pictures | The Windows card on Your PC, "Private network" in yellow, the yellow wall near the clock, the PC's address and MAC in the side panel, Lockdown's own window with its lock on the taskbar, and the Teams logo |
| Not seen in the pictures | The Privacy & Security page, the drives in Files, and what the installer says about each drive |
| WhatsApp's logo | Still missing. The card shows a speech bubble |

## 0.7.1, Windows 11 next to it in VMware, December 26

| What | Result |
|---|---|
| The folder with two drives | Starts, and Windows Setup opens from its ISO. Setup stopped at "The PC must support TPM 2.0", and named nothing else. VMware's setting that should add a TPM by itself didn't. The folder's steps now add it by hand |
| Adding the TPM by hand | **Works.** Encrypt first, then add it on the Hardware tab. Windows Setup then goes on and shows both drives, 80 GB and 100 GB |
| Windows 11's own install, for comparison | About 12 and a half minutes from Next (about 10:06) to the first question (10:18:46), in the same virtual machine. Two restarts, both without reaching 100%: the counter stopped at 77%, started again at 0%, stopped at 62% and went on at 94%. Framewraith gets timed on the other drive next |
| Windows 11's waiting after the first questions | Still not on the desktop at 10:24:30, about 18 and a half minutes after Next. The screens, one after another: "Please keep your PC on" (10:20:10), "Thanks for your patience" (10:20:50), "Sit back and relax while the magic happens" (10:21:28), "Getting things ready for you" (10:21:40), "Your PC will restart before you continue" (10:22:11), black (10:22:33), "Updates are underway" (10:23:03), the device name question (10:23:27), personal or work (10:23:51), "Checking for Windows updates" (10:24:11). That was restart number three |
| Windows 11's update during setup | At 10:24:30 it wants to update and says "About 23 minutes" itself, with one more restart. That's Windows' own estimate, not measured. It has an "Update later" link, so a comparison has to say which one was picked. Sam picked "Update later" |
| Windows 11 asks for a Microsoft account | 10:25:11, about 19 minutes after Next. The page has only a "Sign in" button, no way to skip it. It says that signing in turns on device encryption by itself. At 10:26:48 it asked for a security key in the USB port, which Sam doesn't have, so he was stuck there. Time spent stuck on this counts as sign-in, not as installing |
| Windows 11 on the desktop | **10:33:19, about 27 minutes after Next (about 10:06), with updates skipped and three restarts.** 12 and a half minutes to the first question, then 14 and a half of questions and waiting. The sign-in took about 4 minutes of that (10:25:11 to 10:29:27), partly stuck at the security key. It worked with Cancel and then the Authenticator app. Taking pictures along the way cost a little time too, so do the same for Framewraith |
| Windows 11's questions after installing | At least 15 pages that needed an answer: country, keyboard (no picture, Sam confirmed it), device name, personal or work, update, "Unlock your Microsoft experience", email, security key, Authenticator (no picture), privacy, restore a backup, phone, Edge browsing data, Microsoft 365, "Your PC is ready". No pictures of 10:18:46 to 10:20:10 and 10:26:48 to 10:29:27, and Sam says he didn't take a picture of every page, so the real number is higher. The privacy page has five switches, all on: location, find my device, optional diagnostic data, inking and typing, personalized offers. The pages before Next aren't counted. Count Framewraith's pages before and after its install |
| Windows 11's encryption | **On by itself** after signing in with a Microsoft account during setup. Sam turned it off at 10:38 for the first round, and it was off and finished by 10:41:19 |
| Shutting Windows 11 down | Shift + Shut down at about 10:42. It installed updates first ("Updates are underway", 10:42:40), though updates were skipped in setup. Off, with the snapshot "Windows only" taken, by 10:44. Not part of the 27 minutes |
| Settings for Framewraith | Secure Boot off, and the Framewraith CD/DVD drive on. Sam also changed VMware's guest type from Windows 11 to Fedora 64-bit, so Framewraith is installed with that. Watch if Windows still starts well with it. The folder itself is made with the Windows 11 type |
| Framewraith's ISO, black screen | **Too slow.** Up from 10:49:53 or earlier until after 10:55:03, so more than 5 minutes. It went on by itself, and at 10:55:14 the pulsing logo was there with the bar almost halfway. The likely reason is the virtual TPM, which earlier tests didn't have. Not proven yet. It's before the install, so it isn't in the time comparison, but it gets said next to it |
| Framewraith's installer, first pages | Live desktop with the installer opening at 10:56:11, first page there by 10:56:55, so 44 seconds or less. The "Opening..." bar is there. The memory shows 1.76 GB of 11.7 |
| Choosing a drive | **Not clear enough.** With two drives it picks none, says "No disks selected", and Sam read it as "it can't find a drive" (10:57:40). They're behind "Change destination" |
| The installer marks the Windows drive | **Works, seen by Sam at 10:58:03 with a real Windows 11.** "Windows is on this drive" in orange on the 80 GB one, nothing on the empty 100 GB one. The sizes read 85.9 and 107 GB, so they don't match what VMware and Windows call them |
| The installer says what gets erased | **Works, seen by Sam at 10:59:48.** "Windows on the 86 GB VMware Virtual NVMe Disk stays as it is. Nothing on that drive changes." and "Everything on the 107 GB VMware Virtual NVMe Disk is erased." The list under it only has the 100 GB drive |
| The orange erase button | Green in Sam's picture (10:59:48). Not broken, but confusing: the installer only makes it a warning when the drive has something on it, and this one was empty. Always orange from 0.7.2 on |
| Framewraith's install | **6:48 by its own clock,** started at about 11:00:12, "Done in 7 minutes". Disk 0:11, copying 3:16 (13.0 GB, 66 MB a second), startup and account 1:20, apps 2:01. The times on the pictures fit. The time to the desktop comes after the restart |
| Minutes left | Better than 0.6, still too high: 7 with 6 to go (11:01:07), 6 with 3 and a half to go (11:03:23), 3 with 2 to go (11:05:01) |
| Framewraith's pages before installing | The button in the live welcome window, then welcome, date and time, drive (with its own small window), storage, account, review |
| Blue Secure Boot screen after the restart | Came up by 11:09:05, with Secure Boot off. The steps work: Enroll MOK, Continue, Yes, the password, Reboot at about 11:11. Sam read "View key 0" as zero keys, and asked at each page what to pick. It counts in our time |
| First start | A startup menu showed only for a moment, then the black screen, up from 11:12:26 or earlier until about 11:15:13, so about 3 minutes |
| Framewraith on the desktop | **About 16 minutes,** from about 11:00:12 to 11:16:21, when the wallpaper was there. The taskbar and icons weren't in that picture yet. Sam said the desktop had loaded at 11:17. Windows 11 took about 27, with its updates skipped. Ours has the blue Secure Boot screen (about 2 minutes) and the slow black screen (about 3) in it. Windows has about 4 minutes of signing in to Microsoft in it. One run each, same laptop, same virtual machine, with VMware's guest type changed in between |
| Windows found by itself | **Works, seen by Sam at 11:19:47,** on the first start. Your PC says "Found, and it's in the startup menu when this PC starts. Or go there right now." The button is there, not clicked yet |
| Start Windows from the startup menu | The menu has it as the last line (11:21:21). It showed "no such device" and "Waking up the other drives" (11:21:51), and the Windows logo was there at 11:22:11, 20 seconds later. Sam took the error for a failure. **Works: on the Windows desktop at 11:23:24,** no recovery key, no repair screen, his files there |
| Clock in Windows after Framewraith ran | **Right.** 11:23 AM in Windows, 11:23:24 on the laptop |
| Back to Framewraith after a restart from Windows | **The menu works:** Framewraith is on top, it counts down from 10 (9 seconds left at 11:26:26) and starts by itself. The black screen then took a bit more than 3 minutes, from about 11:26:36 to about 11:29:47. The first start took about the same |
| Clock in Framewraith after Windows ran | **Right.** 11:30:50 in both |
| The button Restart into Windows | **Not passed yet.** It goes to Windows, but Windows then stood still on its logo: at 11:33:19 with one dot of the circle, and the same dot at 11:36:38, 4 minutes after the logo came up. Sam reset it at about 11:37. From the menu it took a bit over a minute to the desktop. Cause not known. It asks first ("Save your work first. The start after that is Framewraith again."), at 11:32:22. The Windows logo was there at 11:32:39, 17 seconds later, with no menu and no error line. Sam: "that worked so good" |
| Round one, encryption off | The startup menu works both ways. The button is open, see above. Round two, with device encryption on, comes after that |
| After the reset | VMware cleared the memory first ("Clearing 4 GB", 11:37:35). Then Start Windows from our menu worked for the second time: error line 11:38:52, circle turning 11:39:20, desktop 11:40:20. Windows wasn't damaged, and its clock is right. Next: the button again. If it stops again, pick Windows in VMware's own firmware menu, which leaves our button out of it |
| Updating 0.7.1 to 0.7.2 from inside | Started at 19:00:03 in the Updates window, which says "System Updated!" with System, Brew and Flatpak done at 19:26:36. The new system was ready at 19:07:39, so about 7 and a half minutes (read from the system itself). When the apps after it finished isn't known, Sam was away. Version not confirmed until the restart. He first clicked "Update only your apps" by mistake (18:58), and the window didn't say which version was coming |
| The Updates window after being away | Sam had to sign in again, and only the Welcome window was there, not the Updates window. Cause not known. He couldn't tell if or when the update had finished |
| The side panel after an update | **Works, seen by Sam at 19:29:36.** "Updates: Restart to finish" in orange, where it said "Automatic" before |
| Restart after the update to 0.7.2 | The menu has 0.7.2 on top, 0.7.1 as the way back, and Windows (19:30:33). **Black screen a bit more than 3 minutes,** from about 19:30:39 to between 19:33:34 and 19:33:50, when the logo was there. Expected for this one start: the startup file on the PC is still the one 0.7.1 wrote. The start after this one is the real test |
| The fix for the slow start, 0.7.2 | **Works, seen by Sam.** Menu with 10 seconds left at 19:37:53, green name at 19:38:05, logo there at 19:38:19. So the black screen took about 16 seconds or less, where it took a bit more than 3 minutes. Same virtual machine, TPM on, after an update from 0.7.1. "You did it. It worked." The ISO and a new install aren't timed by a person yet |
| Restart into Windows, second time, on 0.7.2 | **Works, seen by Sam.** Windows' lock screen was there at 19:42:30, with the right time, and it didn't stop on its logo. So once stuck (0.7.1) and once fine (0.7.2). Nothing in 0.7.2 was meant to fix that, so the cause of the first one is still not known |
| The desktop after clicking Restart into Windows | **Looks frozen for a few seconds.** Sam clicked on something, nothing reacted, and then it restarted by itself |
| Back to Framewraith after Restart into Windows | **Works, seen by Sam.** A normal restart in Windows came back to Framewraith by itself: green name at 19:45:45, sign-in page by 19:46:30, clock right. So the button starts Windows once, as it says. The black screen was a few seconds, for the second start in a row |
| Restart into Windows, third time, 0.7.2 | **Stuck again.** Same picture as in the morning: the logo with one dot, not moving (19:53). VMware's log: the firmware started Windows at 19:52:27, exactly as our button asked. Windows' own start began at 19:52:29, and the last sign of it is from 19:52:32. In the start that worked, the display came next, 2 seconds later. So it stops very early, before Windows' normal drivers for the display and the drives start |
| The pattern so far | Stuck both times when Windows had restarted into Framewraith just before (morning, 19:52). Fine when Framewraith had restarted twice in a row (19:41). Three tries, so a clue only. From our startup menu it was fine both times |
| How long the desktop looks frozen after the button | From VMware's log: about 41 seconds (19:40:54 to 19:41:35) and 15 seconds (19:52:06 to 19:52:21), counted from when VMware's tools had stopped. With a normal Restart it was 1 second (19:37) and 5 seconds (19:30) |
| VMware's logs of all five Windows starts | Both that stopped (11:32 and 19:52) stop at the same place: about 3 seconds after Windows takes over, right after VMware lines up the clocks of the cores, and before Windows starts its display. An idea that it depends on how many cores get lined up (3 or 4) is **wrong**: both numbers are there in good starts and in stopped ones. What the five have in common: the guest type is Fedora 64-bit, which Sam set after Windows was installed. Next: back to Windows 11, as the folder comes |
| Guest type back to Windows 11 | **Restart into Windows: six times in a row without stopping,** plus one after a fresh power on (Sam, 20:05 to 20:30). With the type on Fedora 64-bit it had stopped 2 times out of 3. If nothing had changed, six good ones would be about 1 in 700. So the setting is the cause as far as we can tell. Why VMware does that isn't known, and a real PC doesn't have that setting |
| Framewraith with the guest type on Windows 11 | Starts fine, desktop at 20:03:56. It had only run with Fedora 64-bit before |
| Round two, encryption on | Snapshot "0.7.2 works, encryption off" taken at 20:32. Device encryption isn't in Windows' settings (20:39), though it was there in the morning. What changed since then is Secure Boot, off since 10:49. Most likely the reason, not proven. Next: Secure Boot on, and see first if Framewraith starts with it. The key was added on the blue screen at 11:11 |
| Framewraith with Secure Boot on | **Starts.** Sam ticked Secure Boot in VMware at 20:41 and powered on. Logo screen by 20:42:12, desktop and Welcome window by 20:43:15. Not yet confirmed from inside that Secure Boot reads as on. Sam said the first screen "took long", not timed |
| White picture while starting | At 20:42:12 the logo screen was cut off, with white to the right and below. It cleared up by itself. First time seen, cause unknown |
| Device encryption is back | **Yes, with Secure Boot on** (20:45). Secure Boot was the only setting changed, so that was the reason it was missing. The switch is off. Windows started fine with Secure Boot on. Next: turn it on, let it finish, save the recovery key, and only then restart |
| Device encryption turned on | On at 20:46, with a yellow note: "temporarily suspended", and it resumes at the next restart. Reason for the note unknown. The recovery key gets saved before that restart |
| Encryption after the restart | **Still suspended** (20:54). No key for this PC on Sam's Microsoft page, and C: still offers "Turn on BitLocker". Sam tried that, and it named a reason: "detected bootable media (CD or DVD)". The Framewraith ISO is still in the virtual DVD drive. Next: shut down, take both virtual DVD drives out, start again |
| Encryption without the DVD | **It runs.** "Encryption is in progress" at 20:59, right after starting with the virtual DVD drives out. So the ISO in the drive was what held it up. Next: the recovery key on the Microsoft page, let it finish, then restart |
| How long the encryption takes | Started by 20:59. 85.4% at 21:06, 85.6% at 21:10, 88.3% at 21:27. Fast at first, then slow |
| Encryption finished | **100%, Protection On** (22:09), a bit over an hour after it started at about 20:59. Windows encrypted only the used part of the drive. The recovery key is saved outside the virtual machine. Next: restart, let Framewraith start, and see what Your PC says |
| Your PC with a locked Windows | **Works, first time with a real one** (22:20). "Found, and its drive is locked with BitLocker. It isn't in the startup menu, because Windows would ask for your recovery key", with the Restart into Windows button |
| Startup menu with a locked Windows | It went away "really fast" on this start (Sam), and the name in green came right away. It normally waits 10 seconds when Windows is in it. Not seen if the line was there. Look at the next start |
| Restart into Windows with encryption on | **Asked for the recovery key** (22:23). The last line on the blue screen names two startup files, by the first and last digits of their codes: `9d5c...821f` and `f235...823a`. The first is Fedora's shim, the file every start of Framewraith and of our startup menu begins with. That's certain: shim-x64 16.1-7 gives exactly that code. So Windows' lock and this start came in by two different ways, one through our menu and one straight from the firmware. Most likely Windows was started from our menu at about 20:57, when the encryption began, and tied its key to that. Not confirmed by Sam yet |
| Off by itself at the blue screen | The virtual machine was off by 22:25, about 2 minutes after the blue screen. Sam didn't do it. Most likely Windows turns the PC off when nobody types there. Nothing was typed yet |
| How Windows was started when the encryption began | VMware's page says the last power on was at 20:57:28, and Windows' settings were open by 20:59. Framewraith's desktop alone took about a minute and a half to come up that evening (20:41 to 20:43:15). So going through Framewraith and the button hardly fits. "Start Windows" in the menu does |
| Recovery key typed in | It opened the drive (by 22:36). Windows then finished an update and restarted by itself, which went to Framewraith. So a Windows update that restarts in the middle needs someone to go back to Windows with the button. Next: the button again, and see if it still asks for the key |
| The button again, after the recovery key | **Windows didn't ask for the key** (22:39). No commands were needed. Not a full pass yet: an update had just run, and Windows can pause its protection for one restart then. Next: check that protection is on, and do it once more |
| Protection after that start | **On** (22:41), and Windows' own page says "BitLocker on" (22:42). One more round with the button decides it |
| Round two, encryption on | **Passed in VMware** (22:47). With protection on, a restart into Framewraith and the button, Windows opened without asking for the key. That's two in a row after the key was typed in once. An update ran in between, so it isn't certain which of the two made Windows accept the button. Still open: his desktop, and turning encryption on from a start with the button |

## 0.7.3, tested by Sam

Updated from 0.7.2 in the virtual machine with Windows 11 and encryption on, December 27. VMware on his laptop, snapshot "Encryption on" taken first.

| What | Result |
|---|---|
| Updating 0.7.2 to 0.7.3 from inside | **6 minutes 11 seconds at most,** from 15:06:55 (Update Started) to 15:13:06, with System, Brew and Flatpak all done. Still the older window: the new one comes with 0.7.3. The version isn't confirmed until the restart |
| Restart after the update | The black screen took about 20 seconds (Sam), with the old text, as expected for this one start. The logo came after it. Restart into the new text is the next check |
| The hello page | **Opened by itself after signing in** (15:16:28). It noticed the Windows drive: "It's still on this PC. Open Your PC here to go there." |
| Start page | **Works,** "Version 0.7.3" at the top left and in the side panel, so the update is confirmed (15:17:08) |
| The new Updates page, nothing new out | **Works.** "You're up to date, Framewraith 0.7.3, Last checked today at 3:17 PM", all apps up to date, nothing started by itself, and the way back to 0.7.2 at the bottom (15:17:51) |
| The Hub in a maximized window | **Fits** (15:34). Streaming and Updates fill the window. Streaming shows the same play sign on every row, where the design has each service's icon: on the 0.8 list |
| Your PC in 0.7.3 | **Works.** 4 cores, 12 GB memory, 89 GB free of 105 GB, up to date, and Windows "found, and its drive is locked with BitLocker" (15:46:36). The titles on the cards don't line up, because some icons are wider than others |
| Restart into Windows with encryption on, 0.7.3 | **Passed.** The message "Restarting into Windows, your apps close first" was there right away (15:46:36), Windows' logo 23 seconds later (15:46:59), then the sign-in page. No freeze, no recovery key (Sam) |
| Windows restarts into Framewraith, 0.7.3 | **Works,** by itself (15:51) |
| The new startup text | **Works after the update,** on the second start as planned (15:51:07). "Systems coming online", core system, graphics, storage, and the Secure Boot line, because it's on in this virtual machine. Sam: "it's great, this is better". He would like something that moves, like dots |

### 0.7.3, a new install next to Windows

December 27, in a full clone of the snapshot "Windows only", so without installing Windows again.

| What | Result |
|---|---|
| Cloning a virtual machine with a TPM | **Works.** Started by 16:03:25, there at 16:04:11. Name, both drives and the TPM came along |
| The ISO's SHA-256 | **Matches,** checked by Sam with `certutil` |
| The ISO with Secure Boot on | **Starts** (16:23:52). The menu came up at 16:23:40, then the green name with the Secure Boot line. First try ever: until now it was always turned off for the install |
| The installer's window, 0.7.3 | **Works.** It has our title bar, and Sam moved it to the left and minimized it (16:41:19). The side panel with processor and memory stays in sight then |
| Choosing a drive, 0.7.3 | **Works.** "This PC has 2 drives. Choose the one for Framewraith.", with "Windows is on this drive" on the 86 GB one and "Empty" on the 107 GB one (16:42:49). Sam: "This is so good" |
| The last page before the install, 0.7.3 | **Works.** "Windows on the 86 GB VMware Virtual NVMe Disk stays as it is", "Everything on the 107 GB one is erased", and the button is orange (16:44:03) |
| Install with Secure Boot on | **Works, first time ever.** Started at about 16:45:12, "Done in 7 minutes" by 16:52:13. Disk 0:12, copying 3:24 (13.0 GB, 64 MB a second). The steps for the blue screen are on the last page. Sam: "It looks like a complete product" |
| Restart now, at the end of the install | **Looks frozen.** The window closes, and the empty live desktop stays (16:55:38). Sam measured 30 to 34 seconds. Fixed for 0.7.4, not tried yet |
| First start after the install, Secure Boot on | The green name with "Systems coming online" and the Secure Boot line (16:56:54) |
| The blue Secure Boot screen | **Works.** It came up, and Sam went through it (Enroll MOK) |
| Desktop after a new install with Secure Boot on | **Works.** Sign-in page at 16:58:23, then the desktop (Sam). The installer's restart was at about 16:55, so a bit over 3 minutes with the blue screen in it |
| Windows in the startup menu on the first start | Not there, as before: our system looks for it during that first start. It should be there from the second one on |
| Welcome page on the first sign-in of a new install | **Works.** It came up by itself (17:01:14) |
| Restart into Windows, new install, Secure Boot on, Windows not locked with BitLocker | **Works.** Message at 17:06:52, Windows' logo at 17:07:11, 19 seconds later. No recovery key asked. Guest type Windows 11, checked by Sam. Your PC said "Found, and it's in the startup menu" during the first start already |
| BitLocker in that copy | Off. No lock on the C: drive in File Explorer (17:08:59) |
| Startup menu on the second start | **Works.** Windows restarted the normal way, and the menu has "Start Windows" as its last line (17:18:15). Framewraith started by itself after that. This was the last test of 0.7.3 |

## 0.7.4, automatic test on GitHub, December 27

No person has tried this one yet.

| What | Result |
|---|---|
| Startup menu with the logo and corners | **Works** on the ISO and on the installed system, with "Start Windows" as the last line. This test runs without Secure Boot. With it on, only the menu by itself was tried |
| The ISO's menu | One line was cut off: "Start Framewraith with basic graphics (if th". It says "Start with basic graphics" now |
| An error from the menu | "can't find command `true`", three times in the text log, never on the screen. Fixed, and tried again with Fedora's signed startup file: gone |
| Install | 5 minutes 2 seconds |
| The Restarting screen | **Works.** It came up after the test set what the Restart now button sets. Nobody has clicked the real button yet |
| The installer's window | At the top left, next to the side panel, with our icon in the title bar |
| Sign-in page | Green and red corners are there |
| Desktop icons | Network, Recycle Bin and This PC are there |
| Updates page | Shows the options: update automatically, pause, history, go back |
| About this PC, Update history, Streaming | They opened during the test, but no picture shows them. Sam looks at them |
| Start Windows from the menu, and with the button | **Work,** with a pretend Windows |

## 0.7.4, the public ISO, on Sam's desktop in VMware, December 28

Started on December 28. The first test on an AMD PC, and the first time a person installs the public ISO.

| Part | What it is |
|---|---|
| Processor | AMD Ryzen 9 3900X, 12 cores and 24 threads |
| Motherboard | ASUS ROG Crosshair VIII Hero (Wi-Fi), X570, BIOS 5302 from 10/03/2025 |
| Memory | 64 GB DDR4-3200, in dual channel |
| Graphics card | XFX Radeon RX 580, 8 GB. VMware doesn't show it to Framewraith |

### Results

| Check | Result |
|---|---|
| The one-drive VMware folder from the website | **Works.** Opened with a double-click, and found the ISO by itself. VMware didn't ask if it was moved or copied |
| Startup menu of the ISO | **Works,** with the logo |
| Start from the ISO to the welcome window | **Works.** Under 3 minutes, going by the times of his messages. Sam says it's a lot faster than on his laptop |
| Processor's name on the panel | **Right:** AMD Ryzen 9 3900X |
| Install, 80 GB virtual drive, 4 cores, 12 GB, 3D graphics off | **Works, "Done in 6 minutes".** Preparing 0:08, copying 3:31 (13.0 GB at 62 MB a second), startup and account 0:57, the apps 1:05. That adds up to 5 minutes 41 seconds. The laptop took 7 minutes |
| Time left | **Too high.** It said 7 more minutes after a minute and a half, and it took a little over 4 |
| **Restart now** in the installer | **Works.** The full screen with Restarting came up. The first time a person clicked the real button |
| Blue screen, Enroll MOK, with Secure Boot off | **Works** |
| First start and sign-in | **Works.** The welcome page came up by itself, and with no Windows on the PC it says "Made to fit you" in place of "Windows can stay". Sam says it's very fast. 2.06 GB of memory in use |
| Lockdown with Ctrl + Shift + F12 | **Works.** The screen locked, the network went off, and the question to turn it back on came up after signing in. So the failure in the automatic test was the test |
| About this PC | **Right.** AMD Ryzen 9 3900X, 4 cores, 3.80 GHz (the processor's base speed), 12 GB, 83 GB of storage with 13 GB used |
| Updates, on the public version | **Works.** "You're up to date", with nothing to go back to yet, which is right for a new install |
| Copy text and a PDF file from Windows | **Works,** better than on the laptop, Sam says. But the text still gets a stray character at the end, like on 0.5. The PDF came over as a real PDF |
| Copy a file from Framewraith to Windows | **Doesn't work.** Paste is greyed out in Windows. Our clipboard helper only hands over text |
| Copy text from Framewraith to Windows | **Works,** from Kate to Notepad++. The stray character didn't come along |
| YouTube in Firefox | **Works,** picture and sound, with 3D graphics off |

### Next to Windows 11, with BitLocker on before the install

The two-drive folder from the website. Windows is on an 86 GB drive, Framewraith goes on the 107 GB one.

| Check | Result |
|---|---|
| The installer finds Windows | **Works** (13:18). "Windows is on this drive" under the right one |
| What gets erased | **Clear** (13:19). "Windows on the 86 GB drive stays as it is" and "Everything on the 107 GB drive is erased" |
| Install | **Works,** without any problem, Sam says |
| Your PC, first time after the install | **Works** (13:30). "Found, and its drive is locked with BitLocker", with the Restart into Windows button |
| Our own drive in Files | **Wrong name** (13:34): "framewraith" in place of "This PC (Framewraith)". Its Properties are those of the system folder `/etc`, and its right-click menu offers Unmount |
| Right click on This PC on the desktop | "Open with Kate" comes first, and Properties shows a 243-byte file (13:44). About this PC is there too |
| Restart into Windows, BitLocker on before the install | **Works.** Windows' logo came up and it didn't ask for the recovery key (14:25). On the laptop it asked once, and there BitLocker was turned on after Framewraith was installed. Sam thinks that's the reason, and it fits what the blue screen named then. The second try is next |
| BitLocker after that start | **Protection On,** 100% encrypted, used space only, key kept in the TPM (14:28). So Windows didn't skip the question because protection was paused |
| Restart into Windows, second time | **Works,** no recovery key (14:33). "It's solid, for sure", Sam says |

## 0.7.4, the public ISO, automatic test on GitHub, December 27

`framewraith-0.7.4-12272026.iso`, 8,367,216,640 bytes, built from `54667e9`. No person has installed this file yet.

| What | Result |
|---|---|
| Install | **Works,** in 12 minutes 3 seconds. The test ISO took 5:02 the same day. Compare it with the next one before blaming the ISO |
| Startup menu, logo screen, desktop, Hub | **Work.** The welcome page has "no online account" and its switch |
| Start Windows from the menu, and with the button | **Work,** with a pretend Windows |
| Services that failed at startup | None |
| Lockdown's shortcut | **Failed in the test,** and also in both tests before it (0.7.3 and the 0.7.4 test ISO), where nobody noticed. Most likely the test: since 0.7.3 it takes so long that the screen has locked itself by then. The next test unlocks it first. **Sam tried the shortcut by hand on December 28, and it works** |
| Memory in use | 1.9 GB |

## 0.7.4, tested by Sam

December 27, in the virtual machine with BitLocker on. It had 0.7.3.

| What | Result |
|---|---|
| The new Updates page finds a new version | **Works, first time.** "Framewraith 0.7.4 is available, you have 0.7.3, 312 MB to download", with what's new under it. Nothing started by itself (18:40:06) |
| A real update through that page | **Works, first time.** Still "Looking at what's new" at 18:42:17, ready at 6:43 PM. One piece of 311.8 MB was new, 257 were already there. It asks for the restart and doesn't do it by itself |
| Labels above the taskbar | "Steam" and then "Bazaar" stay on the screen while the mouse is outside the virtual machine. Same with 0.7.3. Not looked into yet |
| Windows 11, Windows 10 and Mac style | **All three work,** switched one after another within two minutes (20:42 to 20:43). The dock and the bar on top are right, and the icons and the panel stay |
| World map desktop | **Works,** with the Mac style (20:43:48) |
| Restarting | **The word shows** under the logo (Sam, 20:31) |
| About this System, behind More details | **Works,** our logo, "Framewraith 0.7.4", framewraith.com (20:30:12). The ghost is gone. It says "KDE" under the name now, which is what the system calls this edition |
| **0.7.4 as the public beta** | Sam's yes at 20:31, after all of this: "this is one of the nicest builds so far" |
| Startup menu, the last changes | **Works** on the second start after the update, as planned (20:27:04): "Framewraith", "Framewraith, the version before", "Windows: start it from the Hub", 10 seconds |
| Welcome page | "No online account" is there (20:26:22) |
| Third update through the Updates page | **Works,** ready at 7:54 PM |
| Startup menu with the logo, Secure Boot on | **Shows** (19:59:35), with the corners and the countdown. **But the names are wrong:** "Framewraith 0.7.2" and "0.7.1", on a PC with 0.7.4. And it was gone after about 5 seconds. Both changed, not tried yet |
| Restarting | Only the logo, without a word (19:56:55). Changed, not tried yet |
| Privacy mode, 0.7.4 | **Works.** The switch is on and the green shield shows near the clock (19:37:39) |
| About this PC, the speed | **Works.** 4 cores, 3.11 GHz (19:29:39) |
| About this PC, More details | Opens KDE's Info Center, with the old ghost, "Framewraith 45" and "NVIDIA Edition" on it (19:30:12). Fixed, not tried yet |
| KDE's System Monitor | "This page is missing some sensors" at the top (19:31:32). It has no graphics card to measure in VMware. To check on a real PC |
| Repair, Is my drive failing? | **Works.** Both drives "working as expected" (19:33:42) |
| Second update through the Updates page | **Works.** "A newer build of Framewraith 0.7.4 is available" (19:18:21), ready at 7:25 PM |
| Network on the desktop | **Works.** It opens Shared Folders, Google Drive, Bluetooth and phones (19:24) |
| Welcome page at every sign-in | **Works.** It came up by itself, in the middle and above the taskbar, with its switch (19:28:02) |
| Our own picture for the app store | **Shows** in the taskbar right after the update (19:28:02) |
| About this PC | **Works** (19:04:24). Processor, 4 cores, 12 GB, 105 GB, PC name. Sam missed the speed of the processor. Added, not tried by him yet |
| Updates, the options | **Work so far** (19:04:58): "Framewraith 0.7.3 is still on this PC" under Go back. No button tried yet |
| Streaming | Shows, with our own picture on most rows (19:05:15) |
| Bazaar, the app store | **Opens** and shows apps (19:06:13) |
| Resizing the Hub | It could not get narrower than 1142 pixels (Sam, 19:01). **Fixed:** "it does resize fine now" (19:33) |
| Network, Recycle Bin and This PC after an update | **Work,** they came by themselves next to his own files (18:54:06) |
| Welcome page after the update | Did not come up, because it only showed on the first sign-in. Sam expects it every time. Changed, not tried by him yet |
| First start after the update | **Works,** version 0.7.4 (18:49:40). The green name was there at 18:46:33 |
| The Hub right after signing in, in a small window (1282 x 800) | **Too low.** Its last centimeter sat behind the taskbar, and Repair was cut off. The Hub opens before the taskbar is there. Fixed, not tried by Sam yet |

## 0.7.4, first start on a real PC, Sam's desktop, December 28

AMD Ryzen 9 3900X with a Radeon card, started from a USB stick made with Rufus in DD mode. Nothing installed yet.

- [x] The PC starts from the stick. The first time Framewraith ran outside a virtual machine
- [x] The loading screen went away much quicker than in VMware (not timed)
- [x] The desktop comes up, much quicker than in VMware (not timed)
- [ ] A warning says another Linux is on the first drive. There is none: it's HackBGRT, a program for the Windows boot logo. On the 0.8 list
- [x] The panel knows the processor and the Radeon RX 400/500 card, shows the heat of both, and all of the 64 GB of memory
- [x] Wi-Fi works without adding a driver: it lists the networks around it
- [x] Both monitors show a picture
- [x] The installer opens
- [x] The page with the drives: six drives, two of them the same model. It named the one with Windows
- [ ] "Share disk" is the choice from the start, and it leads to a "Reclaim space" window that asks you to delete things by hand. "Use entire disk" was the right one
- [x] Review and install said which drive gets erased and that Windows stays
- [x] **Installed in 2:54.** Preparing 0:20, copying 1:07 (13.0 GB at 193 MB a second), startup and account 0:35, apps and finishing 0:52. The same PC took 5:41 in VMware
- [x] Secure Boot: the blue screen came up, and Enroll MOK worked
- [x] **It starts from its own drive.** Sam signed in, and the welcome page and the side panel came up
- [x] The first start doesn't show Windows in the startup menu yet. That's how 0.7.4 works: it looks for Windows during that start
- [x] The panel said 0% for the processor in every picture, but it moves: 1% while opening Firefox, then 3 and 4, and back to 0. It was right. With 24 threads, one busy app is only about 4%
- [x] **Wi-Fi connects** and websites open, without adding a driver
- [x] **Sound works,** over the optical port on the back
- [x] A YouTube video plays in Firefox, with sound
- [ ] Bluetooth is there and on. No device has been connected yet
- [x] The desktop is "very snappy and responsive" (Sam). The car wallpaper and the Windows 10 style work too
- [x] About this PC: the right processor, speed, drive and mainboard (ASUS ROG Crosshair VIII Hero)
- [ ] It says 66 GB of memory, and the PC has 64. Fixed for 0.8
- [ ] The graphics card's name lists seven cards. Fixed for 0.8
- [x] "Your PC" found Windows on the other drive by itself: "Found, and it's in the startup menu"
- [x] **Restart into Windows works on a real PC.** One click in Framewraith Hub, and Windows started like always. BitLocker is off on this PC
- [x] Windows is as it was: the same desktop, programs and drives
- [ ] Leaving Windows took about 8 minutes on "Restarting". Sam has seen that before on this PC. The cause isn't known
- [x] **The startup menu comes up after Windows,** with Framewraith first and Start Windows in it
- [ ] The logo in the startup menu looks stretched on his wide monitor
- [x] **Start Windows from the menu works too.** It started and Sam signed in, with Secure Boot on
- [x] Windows doesn't list the old V: drive anymore. That's expected: Framewraith is on it, and Windows can't read Linux drives. The other eight are still there. Sam thinks the slow restart came from Windows still looking for V:. Possible, not checked: time the next restart
- [x] Steam opens and shows its sign-in window. Lutris opens and sets itself up. No game yet
- [x] The side panel follows a download: 9.4 MB a second
- [x] Two monitors side by side, one wide and one tall, each with the wallpaper
- [ ] The wallpaper's logo is cut off at the top of the wide monitor. Fixed for 0.8
- [x] Moving the desktop icons by hand works: Sam put This PC on top
- [x] **OpenRGB works on the real PC.** It found four memory sticks, the ASUS ROG Crosshair VIII Hero, a Gladius II mouse and a Strix Flare keyboard. Found through the Hub's search
- [ ] Installing it opened a terminal, and then Gear Lever with two more clicks to do. On the 0.9 list
- [x] The PC goes to sleep (19:50)
- [ ] Waking up: Wi-Fi, sound and both monitors come back
- [x] Sam's first evening on it: "very snappy and fast", and faster than his Windows on the same PC. That's how it feels, not a measurement

## 0.8, automatic test on GitHub, December 28

No person has tried this one yet. It ran in a virtual machine with a pretend Windows drive.

| What | Result |
|---|---|
| Windows in the startup menu | **There from the very first start.** Before, it took until the second one |
| Start Windows from the menu, and with the button | **Work,** with a pretend Windows |
| The Windows drive after the install | Exactly as it was before |
| Second start without the Windows drive | Works, and the menu line is gone |
| Install | 8 minutes 12 seconds. The same test took between 4 and 12 minutes for earlier versions, so this says nothing about 0.8 being slower |
| Desktop | Welcome page, Files, Apps, Streaming and Lockdown open. Network, Recycle Bin and This PC are at the top left |
| Not in any picture | The page where you choose a drive, with "Use entire disk" picked and the plainer words. The test installs without clicking through the pages, so a person has to look |
| Updating a real PC from 0.7.4 to 0.8 | Not tried yet. Sam's desktop is first |

## First automatic weekly build, December 29

Started by itself at 6:57 AM Eastern, planned for 6:17. Built and sent out as `latest` by 7:04 AM. It's 0.7.4 built again from the newest Bazzite, and the kernel is still 7.3.9. Nobody started it before it went out: that check comes with 0.8.

## Sam's desktop, 0.7.4, morning of December 29

| What | Result |
|---|---|
| Waking up after a night asleep | **Works.** One mouse click |
| Wi-Fi after waking up | Connected by itself |
| Date and time | Right |
| Both monitors | Both came back |
| Sound after waking up | **Works,** on YouTube in Firefox. Clear |
| YouTube in Firefox | Signed in. Sam says it's faster than on Windows (his impression, not measured) |
| 1Password from the Apps page | **Works.** Installed, signed in, his items are there |
| "Global Shortcuts Requested" | 1Password asks for a keyboard shortcut the first time. Sam didn't know what to do with it. OK or Cancel are both fine, but the window doesn't explain itself |
| Copy from the 1Password app | **Doesn't work,** for usernames and passwords. A known bug in the app from Flathub: [issue 20](https://github.com/flathub/com.onepassword.OnePassword/issues/20). It may not use X11, and it needs that to copy. The known fix can make typing less private, so the browser extension comes first |
| 1Password extension in Firefox | Copying from it **works.** Autofill was offered but filled in nothing. Cause unknown, not tried again yet after reloading the page |
| `ujust install-claude` | **Installs** without an error, the first time on a real PC. About 3 minutes. The search in the start menu then shows seven entries for it, which is confusing. Opening it, signing in through the browser and sending a message with a screenshot all **work** |
| Google sign-in with a passkey in Firefox | Doesn't work. Firefox on Linux only takes a physical key, not the one on a phone. "Try another way" and the password is the way around it |
| Switching to 0.8 with one command | Downloaded and ready in about 2 minutes, without an error |
| Startup menu after that | Shows Framewraith 0.8 and 0.7.4, UEFI Firmware Settings and Start Windows, with 0.8 picked. The logo looks stretched on the wide monitor |

## Sam's desktop, 0.8, December 29

The first upgrade on a real PC, from 0.7.4 to 0.8. Switched with one command, because 0.8 isn't public yet. In the panel at 10:16 AM Eastern.

| What | Result |
|---|---|
| Upgrade and restart | **Works.** Both monitors, Wi-Fi, icons and wallpaper are back |
| Logo on the wide monitor | **Fixed,** not cut off anymore |
| Panel | Says AMD Radeon RX 580, Heat (CPU), Heat (GPU) and the processor's speed. Free space in GB |
| Icons | Still in Sam's order |
| Memory after signing in | 2.28 of 62.7 GB in the panel, with the welcome window open |
| Still signed in to Firefox and Claude | Not checked yet |
| Steam | **Works.** Signed in, and the store opens. Right after a password change, the first sign-in said "There was an error communicating with the Steam servers". A later try worked. Cause unknown |
| Dark area next to the panel | Still too wide. Planned for 0.8.1 |
| Side panel | Solid, and it should be 35% see-through. Fixed for 0.8.1 |

### The first game: Shadow of the Tomb Raider, December 29

The game's own Linux version (v1.0 build 296.0_64), from Steam, on Framewraith 0.8. Ryzen 9 3900X, Radeon RX 580 with 8 GB. 1920 x 1080, fullscreen, 75 Hz, VSync off, TAA, FidelityFX CAS off, preset Highest. Processor on its normal power setting. Not compared with Windows yet.

| Run | Average | Graphics card, lowest / average | CPU Render, lowest / average / 95% | GPU bound |
|---|---|---|---|---|
| 1, OBS open but not recording | 55 | 50 / 68 | 24 / 105 / 38 | 85% |
| 2, nothing changed | 53 | 48 / 68 | 31 / 86 / 39 | 74% |
| 3, power setting on performance, game restarted | **62** | 50 / 67 | **53 / 196 / 107** | 99% |
| 4, performance, preset **High** | **72** | 57 / 73 | 168 / 264 / 180 | 99% |
| 5, the same as 4, recorded with OBS (1080p, 60, x264) | 69 | 58 / 74 | 155 / 235 / 162 | 99% |
| 6, the same as 4, nothing recorded | **73** | 58 / 74 | 173 / 268 / 180 | 99% |

- Alt + Tab gets out of the game and back. OBS records the screen with "Screen Capture (PipeWire)"

- It starts, and picture and frame rate display work. Sam saw some chop, with dips to about 30. They match spikes on the processor's side, not the card. It wasn't the first run: the second has more of the spikes. With the performance power setting (`throughput-performance-bazzite` in tuned, before that `balanced-bazzite`) the spikes were gone. One run so far. What's left comes from the card, which is at its limit on Highest. On High, Sam saw no chop at all, and the picture still looks good to him
- The game shows three windows first: usage statistics, "Unsupported Linux distribution" and "Current CPU governor may impact performance". It runs after them
- "The Tomb Raider servers are currently unavailable" shows up at the start. The menu says the old Square Enix membership services are switched off

### Shadow of the Tomb Raider again, on 0.8.1, December 30

Same PC, same settings, preset High. 0.8 and 0.8.1 have the same Bazzite and the same kernel underneath, so a difference comes from our own parts or from what's open.

| Run | Average | Graphics card, lowest / average | CPU Render, lowest / average / 95% | How it looked |
|---|---|---|---|---|
| 1, two monitors, other apps open | 67 | 57 / 74 | 41 / 194 / 112 | Choppy, most of all the first scene |
| 2, nothing changed | 68 | 58 / 74 | 15 / 213 / 103 | Choppy |
| 3, after a restart, only Steam open | 70 | 57 / 73 | 110 / 234 / 155 | First scene a little choppy, last scene choppy |
| 4, nothing changed | 71 | 56 / 73 | 85 / 241 / 139 | Last scene choppy |
| 5, second monitor unplugged | **73** | 58 / 74 | 173 / 268 / 181 | Smooth, uneven in some places |
| 6, nothing changed | **73** | 58 / 74 | 167 / 268 / 185 | The same |
| 7, second monitor back in, its clock without seconds | **73** | 58 / 74 | 171 / 266 / 179 | Not said |
| 8, nothing changed | **72** | 57 / 74 | 170 / 265 / 179 | Not said |

- **The clock on the second taskbar was the cause.** It shows seconds, so that monitor was redrawn every second while the game ran. Without them, two monitors are as fast as one. Fixed for 0.8.2
- In runs 1 and 2 other apps were open too, and that cost more than the clock
- Power went to Performance by itself when the game started, and back to Balanced after it was closed
- The second monitor was found right away when it was plugged back in. The message about it comes from "KDED", and its wallpaper showed the wide picture instead of the tall one

### The rest of 0.8.1 on the desktop, December 30

| Test | Result |
|---|---|
| Print Screen three times in a row, also across both monitors | **Works** |
| Annotate on the small message | **Works** |
| Num Lock at the sign-in screen | **On** |
| Holidays in the clock | There, but Sam had turned them on himself in 0.8. The virtual machine has to show it |
| Claude and ChatGPT in the start menu | One each. Claude's small text still said "(on claude)", fixed for 0.8.2 |
| Title bars | "Files" and "Terminal" |
| Power page | Opens from the start menu, Automatic is picked |
| Wallpaper on the monitor that stands upright | **No.** It got the wide picture. Fixed for 0.8.2, not seen yet |
| PCMark 10, a Windows benchmark, with Proton | Opens and starts, then stands still at Video Conferencing. Power went up and back down by itself |
| The message about drives with the Windows format | Right words, but it only showed after the message center was cleared. The script waits for an answer to the first one, and says nothing about the next drive until then. From 0.8.2 on it shows once, and the drive's picture says it instead |
| Fingerprint reader (ElanTech, by swiping) | **Unreliable.** 9 of 14 swipes didn't count, and the check after a fresh setup failed. Turned off, and passwords are taken right away |
| Opening an inside drive | Asks for a password, and waits for the fingerprint reader first. A typed password does nothing until the reader gives up. It opened on the next try |

### 0.8.1 in the virtual machine, December 30

VMware Workstation on Sam's laptop, 4 cores, 12 GB. From 0.7.3 straight to 0.8.1, nothing set by hand before.

| Test | Result |
|---|---|
| Update through the Updates page | **Works.** 1.3 GB in 16 minutes 38 seconds, without an error. Earlier ones there took 6 to 8 minutes and were smaller |
| What the page says meanwhile | **Wrong.** "Looking at what's new" for 16 minutes, then 96% at once. The download had been complete for a while. Changed for 0.8.2: it goes by the network card too |
| First start | 0.8.1 on top, 0.7.3 and Windows under it. Still the old menu, as expected |
| Second start | The menu with our logo |
| Holidays in the clock | **On by themselves.** Nobody had touched them |
| Hub and side panel | 0.8.1, Power shows Balanced, "Go back" offers 0.7.3 |
| Restart into Windows, and back | **Works** in the virtual machine (its Windows drive isn't encrypted). After Windows' normal Shut down, powering it on starts Framewraith by itself. On the desktop, going to Windows works too. Windows' own restart takes long there. Sam's guess: it's still looking for V:, the drive that Framewraith is on now |
| Num Lock | On in the virtual machine. VMware passes it on to the laptop when the mouse goes in and takes it back when it goes out |
| The green name on a real PC | Sam's desktop shows it for 5 to 7 seconds, with the TPM measuring on |

### The second game: DOOM (2016), December 29

A Windows game without a Linux version, run by Steam's Proton on Framewraith 0.8. Same PC, processor on the performance setting.

- Installs from Steam and starts. The menu runs at 60 with OpenGL, the graphics method it picked by itself
- Vulkan, preset High, 1920 x 1080, vertical sync off, TSSAA: **between 99 and 176 frames a second** while playing and recording, most of the time above 110. Read from the recording, one number per second for 2 minutes and two per second for the fight. The story scenes stay at 60
- Vulkan had to be picked by hand, and the game had to restart
- Both games were recorded with OBS at 1080p60, with picture and sound. Clips are on the Gaming page

## Framewraith 0.8.1 on the desktop, December 30

The same PC as the day before. From 0.8, through the Updates page in the Hub.

- **The update went through the Updates page, without a command.** 317 MB. Ready at 8:52 AM, a few minutes after the click. The message came by itself
- The restart was fast, in Sam's words "super fast"
- The side panel says 0.8.1. It's see-through, with the logo on top and Power under Speed
- **The second monitor has its taskbar**
- Found: the moon on the welcome page is cut off in a window narrower than 1200, "Screenshot of an area" shows up as a button in the taskbar while taking one, and Network in the side panel doesn't read well. The first two are fixed for 0.8.2
- **Screenshots work:** drag a box, let go, no window, and pasted into a chat. Sam: "it works so much better". The power icon is by the clock
- The small message says "Spectacle", "Rectangular Region" and the whole path of the folder. Plainer words are for later
- **The ChatGPT app works,** the first time on a real PC: it opens, stays signed in and takes pictures. It runs in its own box, see `install-chatgpt`

## Framewraith 0.8.2 in the virtual machine, evening of December 30

Updated from 0.8.1 through the Updates page, without a command. From Sam's first screenshot:

- The panel says 0.8.2. The wallpaper and his own text file on the desktop are still there
- Our own icons are on the desktop and in the taskbar. "Look at those nice icons"
- The Power button is by the clock
- The clock kept 24 hours, which he had before. Only new installs in the US start with AM and PM
- This PC opens as its own window, with six folders and both drives under the right names. "Wow, look at that"
- The Windows drive waited for a click, opened without a password, and the message about the Windows format came
- Not tested: a paused Windows. This one had been shut down for real, there's no `hiberfil.sys` on its drive

| Found | Cause | Fixed for |
|---|---|---|
| Your PC says "0.8.2 is available", on 0.8.2 | It remembered the look from before the update | 0.9 |
| Files calls the Windows drive "Basic data partition" | KDE doesn't use the name it gets | 0.9 |
| Public and Templates have KDE's flat pictures, Desktop has no sign | Two weren't drawn, and an older step ran after ours | 0.9 |

The Power button: the menu opens with Auto, Cruise, Street and Track. On Auto it says "Street, picked by Auto". After a click on Track the gauge goes into the red, the menu says "picked by you", and the side panel says Track. It works.

Print Screen: a box around part of the screen was saved in Pictures, Screenshots, and the message had its Annotate button. Num Lock isn't clear yet: a white message showed, and that looks like the laptop's own one. Ours is dark. Test it on the desktop.

Properties of this PC's drive: the ring, the numbers and both buttons are right. Sam looked for it on the desktop icon first and got KDE's window about the file. This PC takes a moment to open there. "Drive properties" in the right-click menu opens ours, he only hadn't seen it.

## Framewraith 0.8.2 on the desktop, evening of December 30

Updated from 0.8.1 through the Updates page and restarted.

- This PC shows all six drives under their own names. The three inside drives with files opened by themselves, each with its bar. None asked for a password, also not the one that did on 0.8.1
- The Windows drive and the USB drive wait for a click, as planned
- The message that the update is ready still had KDE's yellow picture. It came from 0.8.1. The green one shows with the update after 0.8.2
- Found: a 2 TB USB drive gets the picture of a small stick
- The upright monitor still had the wide picture, because both monitors use a picture Sam downloaded himself, an early draft of ours. The new step leaves other people's pictures alone, so that's right. After Command Center on the Appearance page, the upright one got the tall picture with the whole car. It works
- Num Lock on the desktop: a dark "Num Lock is on" in the middle of the screen, ours. It works. Print Screen caught it
- Printing: the Brother HL-L2325DW showed up under Printers by itself, over the network. Added with IPP Everywhere, and the test page came out. A PDF then came out on both sides, front and back, exactly like on the screen

### Shadow of the Tomb Raider on 0.8.2, evening of December 30

Same PC, two monitors, High, 1080p. This morning's best on 0.8.1 was 72 and 73.

| Run | Average | Graphics card, lowest / average | CPU Render, lowest / average / 95% | How it looked |
|---|---|---|---|---|
| 1, Claude and Steam's moving store page open | 62 | 56 / 74 | 38 / 155 / 84 | Very choppy, dips to 30 |
| 2, Steam minimized, Claude's window closed but still by the clock | 71 | 57 / 74 | 82 / 240 / 150 | First scene choppy, the others better |
| 3, nothing changed | 71 | 58 / 74 | 78 / 236 / 141 | First scene choppy |
| 4, nothing changed | **72** | 58 / 73 | 174 / 270 / 184 | Not said |
| 5, Claude quit by the clock too, FidelityFX CAS on | **72** | 57 / 73 | 172 / 271 / 180 | Sharper, richer. "It made it look better" |
| 6, Resolution Modifier one step lower, CAS on | **73** | 59 / 74 | 172 / 267 / 184 | First scene very smooth |

- Auto went to Track when the game started, and back to Street after it. That works
- **0.8.2 is as fast as 0.8.1.** Runs 4 and 5 match this morning's best in every number. Compare 0.9 with run 4: CAS off, two monitors, nothing else open
- What held back runs 2 and 3 isn't known. In the photo of run 2 the taskbar was on top of the game, and its clock has seconds. Claude's icon by the clock wasn't it, it was still there in run 4

### Restart into Windows, with the drives opened by 0.8.2

From the desktop, evening of December 30. Windows started, and the drives that Framewraith had opened by itself open there too. Sam didn't mention any check or repair of a drive.

## Framewraith 0.9 in the virtual machine, evening of December 30

From 0.8.2, through the Updates page. Sam started with the virtual machine, not the desktop.

- **The page says Downloading while it downloads,** with 50% and a bar that fits it, at 8:55 PM. On 0.8.1 it said "Looking at what's new" for 16 minutes and then 96% at once. Sam: "that looks better than this morning update"
- **"Putting it together. This can take a few minutes" came at the right time,** at 90%, 33 seconds after the 50%. The network was at 0 by then, so the download was really done
- The message at the end and the restart aren't in yet

## Framewraith 0.9 on the desktop, evening of December 30

Updated from 0.8.2 and restarted. The side panel says 0.9.

- **The new side panel goes to the second monitor, the upright one, and fits there.** When it's complete, everything is right: two gauges, heat in C and F, all five cards. Sam: "it looks really good"
- **It flickers: most of the time only the gauges show, then the whole panel comes and goes.** Sam's first guess was the second monitor. The cause is ours: his processor says its heat in fractions, like 51.875, and one line in the drawing only takes whole numbers. It stopped there, every time the number wasn't whole. His two pictures fit: 31 C drew everything. The virtual machine on GitHub has no heat sensor, so its test couldn't see it
- Fixed for the second round. A broken reading now only leaves out its own card, and a new test draws the panel with a heat of 51.875
- **The 2 TB USB drive has the picture of a drive with the USB sign.** On 0.8.2 it was a small stick
- About this PC says 0.9, build 12302026, and "Not checked for a newer version yet". It doesn't offer 0.9 on 0.9 anymore. The tile on Your PC wasn't in the picture
- This PC shows all six drives, and the Properties window has the ring and the right numbers. Which way Sam opened it isn't known yet. Sam: "That looks good"
- The right-click menu of This PC has Open and "Properties of this PC's drive". The first line is still "Open with Kate", which would open the icon's file in a text editor
- The PDF app's window still says "Okular". Expected: PDF Reader isn't in a build yet
- **Properties on the This PC icon works on the desktop,** with Alt + Enter. Sam: "alt+return or enter did work. nice". Asked if it was our window with the ring or KDE's, so this is read as ours. The automatic test failed because it opens the window with another program, which puts its own name behind the title. The second round changes the script, so try it again there
- **Files has "This PC (Framewraith)" at the left, and calls the Windows drive "Windows (C:)".** On 0.8.2 it was "Basic data partition". The title when that drive is open wasn't in the picture
- Found: the 2 TB USB drive still has KDE's small USB picture in that list. In the This PC window it's right
- **The new terminal opens with its two lines, then Home and an arrow.** No user name, no PC name. The window's title is "~ : bash — Terminal". Sam wanted it to say only Terminal (December 29)
- **`space` works on the desktop:** all six drives with their names, green bars and free space. The two closed ones say how to see how full they are. Sam: "wow look at that"
- In the same picture, Tab on an empty line lists names like "localhost". That comes from bash itself
- **A mistyped word gets an error in plain words and a tip.** It was tried with a typo of `ipconfig` that was too far off to guess, so it pointed to `commands`
- **`ipconfig` only said what it's called here.** That was the plan, but not what someone from Windows expects. Sam: "ipconfig did not work". Changed for the second round
- `switchkit panel main` ran without an error

## Framewraith 0.9.1 on the desktop, morning of December 31

- The side panel is steady and complete on the main monitor. The flicker of 0.9 is gone
- **Shadow of the Tomb Raider, first run after the restart: 72.** High, 1080p, two monitors, Resolution Modifier one step lower, CAS on, so it compares with run 6 of the evening before (73)

| | Average | Graphics card, lowest / average / 95% | CPU Render, lowest / average / 95% | Waiting for the graphics card |
|---|---|---|---|---|
| 0.8.2, run 6 | 73 | 59 / 74 / not noted | 172 / 267 / 184 | not noted |
| 0.9.1 | 72 | 56 / 73 / 63 | 157 / 263 / 176 | 99% |

- One run only. The numbers are a little lower, inside what runs differed by on December 30 (71 to 73 without other programs). The graphics card sets the limit, not the processor that draws the panel
- The Updates page repeated an old answer while the automatic update ran. See `docs/test-0.9.md`
- Office files: opening, changing and saving a Word file works in ONLYOFFICE. A double-click opened ChatGPT first, set right by hand, and 0.9.3 does it for everyone
- Drawing on a screenshot works: arrows, boxes, text, blur. Sam: "this is exactly what I do with Snagit"

## Framewraith 0.9.2, December 31

- The update went through on the laptop and on the desktop, both around 11 AM. The panel says 0.9.2
- Side panel on the desktop: processor before graphics, 64 GB, and the card with the read and write speed of the drives. Sam: "looking great. much better"
- The wallpaper on the second monitor is right after the restart
- `ipconfig` in the new layout on the desktop: Wi-Fi with its name, address, router and DNS, the two cable plugs as not connected, and "The internet works". Seen in a picture from Sam
- Sam asked for the MAC address in `ipconfig /all`. It was in already, as "Hardware (MAC)". From 0.9.3 on the line is called "MAC address"
- Clean up: 561 MB of temporary files, picked by hand, and gone after. The second look said the drive is tidy

## Framewraith 0.9.3 on the desktop, December 31

- Updated from 0.9.2 through the Updates page, around 1:15 PM. After the restart it says "You're up to date", and 0.9.2 is there to go back to
- The new window buttons are in Files, the Hub, This PC and the Claude app. The PDF icon stands next to the office files. Clean up has our own bar. About this PC shows only the PC's own name
- The update to 0.9.3 said the right thing the whole way, without repeating itself. Windows can still be resized by their edges, and the X turns red. Firefox took over the new buttons by itself
- Going back from 0.9.3 to 0.9.2 works: Files and the terminal keep their bar and the new buttons (the copy in the personal folder), the PDF shows its first page again, the Hub has its old arrows
- Coming forward again works too: on 0.9.2 the Updates page offered 0.9.3, it was ready in under a minute because it was still on the PC, and after the restart everything is as before
- Shadow of the Tomb Raider on High, both monitors on, 0.9.3: 72 average, 11380 frames, GPU 55 / 73 / 63, GPU bound 99%. Same as on 0.9.1 this morning (72, GPU 56 / 73 / 63). It fills the whole screen, without a window bar. The new window frame costs nothing here

## Fresh install of 0.9.3 in VMware on the laptop, December 31

A full clone of the snapshot "Windows only": Windows 11 without BitLocker, and an empty drive.

- The startup menu of the ISO and the live desktop work. The welcome window can't be moved, and covers the side panel when VMware's window is small
- The page with the drives: "Windows is on this drive" under the 86 GB one, "Empty" under the 107 GB one
- Install started at 2:14:55 PM
- The install finished in 12 minutes: 0:24 to prepare the disk, 7:06 to copy 13.0 GB (31 MB a second on average), 1:40 for the startup and the account. The last screen says version 0.9.3 (build 12312026) and explains the blue screen for Secure Boot. The restart comes next
- The last of the four steps, copying the apps and finishing up, took 2:51
- The blue screen for Secure Boot came up once, and Enroll MOK worked
- The startup menu shows "Framewraith 0.9.3", "UEFI Firmware Settings" and "Start Windows", on the very first start after the install
- Signing in works. The first desktop is complete: the welcome page, the icons, the taskbar, and the side panel with 0.9.3 on it
- "Start Windows" in the menu starts Windows, and its drive is as before. After a normal restart from Windows, the Framewraith menu comes back by itself. From the second start on, the first line says only "Framewraith"
- **The fresh install of 0.9.3 passed.** Next: the update from an older version straight to 0.9.3, in the 0.7.1 machine with BitLocker on

## From 0.7.4 straight to 0.9.3, in VMware on the laptop, December 31

The 0.7.1 machine, next to Windows 11 with BitLocker on. It has the Mac layout and the world map as wallpaper, and both have to be there after the update.

- It starts from 0.7.4, seen on the side panel. It follows the `test` image, a downloaded one follows `latest`
- The Updates page of 0.7.4 finds it: "Framewraith 0.9.3 is available, you have 0.7.4, 1.3 GB to download"
- What's new shows only the four changes of 0.9.3 itself. Someone who comes from 0.7.4 should see what's new since then
- The automatic update started by itself at 2:42:55 PM. Sam clicked Update now at 2:51, so his click waits behind it. The button is gray, and the old page doesn't say why. That's the bug from his desktop, fixed in 0.9.2, but everyone on 0.7.4 can see it once more on this update
- Read from the system's own log: the download of 1.29 GB was done at 3:07:15 (24 minutes), and building the new system from it at 3:22:43 (15 minutes and a half). Nothing gets written during that second step, so it looks as if it stands still
- The page said "Restart to start using 0.9.3, ready since today at 3:38 PM", after closing the Hub and opening it again. Before that it still offered 0.9.3 with a green Update now button. In all 55 minutes, from 2:43 to 3:38. An older machine with a slower drive or connection can take longer
- **0.9.3 runs after the jump from 0.7.4,** seen at 3:52 PM. The Mac layout, the dock, the world map and the file on the desktop are still there. The side panel has the new look and the new icons are in. The Hub knows that Windows is still on this PC
- **The first start showed text instead of the startup screen.** The program that draws it (plymouth, from Fedora) crashed at about 3:47:40. The system went on starting without it, and every line in the pictures says OK. Fedora has an open report of this program crashing after someone presses Escape during startup (bug 2370979). If that's the cause here isn't known yet. Next: one more start without touching a key
- That first start took more than 3 minutes and 47 seconds. The pictures show jobs that belong to a first start after an update: certificates, the list of system libraries, and the check that the new version is healthy
- **More about that crash, from the PC's own log.** Sam pressed no key, so Escape isn't the cause. The program stopped itself in the part that sets its timers (`ply_event_loop_watch_for_timeout`), the same place as in Fedora's reports 1836828 and 2458714, where the check "seconds > 0.0" failed. It also ended early once before, at 3:46:45, in the first part of the startup. It's version 26.134.222-6, the same one that was in the public build on December 28, so it isn't new in 0.9.3. What set it off isn't known. Most likely the very slow first start, but that's a guess
- Sam: the Mac layout has no start menu, so he opened the terminal with a right-click on the desktop. The logo in the top left corner should be the start menu. It does open when you click it. He hadn't seen that it's a button
- **The second start on 0.9.3:** no wall of text, the logo came up. But the program behind it crashed again at 4:04:56 PM, so it wasn't a one-time thing. The list on this machine has two crashes, both from today on 0.9.3, and none from 0.7.4. That doesn't prove 0.9.3 is the cause: the version of that program is the same, and this machine is very slow today
- Sam: it's very slow to load in VMware, not like his desktop at all. The menu was there at 4:02:51 and the logo with the bar was still there at 4:04:07. This machine has five snapshots on top of each other, which could be part of it. Not known yet. Next: the fresh 0.9.3 machine, same version and without that chain
- The startup menu is right for this machine: "Framewraith", "Framewraith, the version before", and "Windows: start it from the Hub", because BitLocker is on there
- **The same version in the fresh machine: clean.** No crash of the startup screen in its whole history, three starts so far. Startup menu at 4:13:59 PM, sign-in screen there at 4:15:55, so under 2 minutes. After signing in the processor is at 2.4%. The laptop was plugged in
- So the crashes were only seen in the old machine, with its five snapshots and its very slow starts. Why they happen isn't known. It only takes the logo away, the system starts anyway
- Still slow in VMware: at 4:15:09, more than a minute after the menu, the bar under the logo had only just begun. On December 26 the logo was there after 16 seconds. To look at after the release
- **The update from 0.7.4 straight to 0.9.3 passed**

## 0.9.3 goes public, December 31

- The public ISO installed and started in the automatic test. It's on the download server since 6:53 PM, and the checksum there is the same as the one from the build
- The website says 0.9.3 since 7:07 PM, seen on the live page: the download page with the new file names and checksums, the note for people on 0.7.4, History and the home page
- Not done: nobody has downloaded the public file from the website and installed it on a PC yet. New screenshots are still to come

## The update from 0.9.3 to 0.9.4 in VMware on the laptop, January 1

The fresh 0.9.3 machine from December 31, next to Windows 11.

- The automatic update had already started. The Updates page said so: "Your PC is already updating by itself. It's getting Framewraith 0.9.4". Seen at 10:31:55 AM, and "Restart to start using 0.9.4" at 10:36:36. When it began isn't known
- The start after it: our loading text at 10:39:19, the logo at 10:41:13, the sign-in screen at 10:42:29, the desktop with 0.9.4 on the side panel at 10:43:10. So about 3 minutes from the loading text to the sign-in screen. It was the first start after an update. The startup screen showed the logo and the bar, no wall of text
- Sam: it's not snappy, and he doesn't know if that's this machine or the laptop. He doesn't want to focus on it, because Framewraith is meant for real PCs, not for VMware
- The Security page opens and looks as drawn: six buttons in one row, the check, the firewall on, Lockdown (10:45 AM)
- **Sam clicked Firewall: the page moves to the right part, but the six buttons scroll away with it.** You have to scroll back up to use them again. Fixed in the code for 0.9.5, not in a build yet. The other five buttons aren't confirmed yet
- **Open at the Kali Linux tools works, with the real download.** The base system was there and the box was being set up at 10:49:51, and the list of tools was on the screen with a line to type in at 10:52:34. Free space went from 90 to 88 GB. No error
- To tidy up: "To enter, run: distrobox enter security-lab" and "Done. Open it with..." look as if you have to do something, and Kali's own message under our list says to install more tools
- The second time, Open goes straight to the list, without installing anything. Typing exit closes the window (10:59 AM)
- **0.9.4 passed in the virtual machine,** with one thing to fix: the buttons that scroll away. Next: his desktop

## 0.9.4 on Sam's desktop, January 1

- The update went through, and the startup menu came up at 11:16 AM with "Framewraith", "Framewraith, the version before", "UEFI Firmware Settings" and "Start Windows". The laptop had version numbers in those lines. Most likely that was the one start before our names are written, not seen a second time yet
- The Security page is there. It knows that 1Password is already installed
- The Kali Linux tools installed in about 2 minutes (11:18 to 11:20), without an error
- **nmap didn't run:** "Couldn't open a raw socket. Error: (1) Operation not permitted". It isn't the firewall: a box without administrator rights can't make its own network packets. `nmap --unprivileged localhost` works, in 0.05 seconds. Only one port is open, 631, for printing. Fixed in the code for 0.9.5, not in a build yet
- Lesson: the test only looked if the tools were there, not if they run. tcpdump has the same problem, and no other way: "You don't have permission to perform this capture on that device". It comes off the list and out of the install in 0.9.5
- The other eight tools start in the box: nikto 2.6.1, gobuster 3.8.2, sqlmap 1.10.12, hydra 9.9, john (its own speed test ran), hashcat 8.1.0, whois 5.6.6 and dig 9.20.32. hashcat found a driver (PoCL), which uses the processor. Only started, not used on anything (11:25 AM)
- **0.9.4 passed on his desktop,** with two things to fix, both in the code for 0.9.5: the buttons that scroll away, and nmap

## Is Sam's desktop ready for Fortnite? January 1

- The check in the Hub asks for the password first, which the card doesn't say
- 7 of 10 pass: Secure Boot, the keys, TPM 2.0, measured boot, the signed kernel, all 129 modules, BPF
- 3 fail, and all three are startup settings of the system, not of the BIOS: IOMMU passthrough, kernel lockdown, kexec
- `ujust check-anticheat --set-kargs` set the four startup settings in about a minute, after a y and the password. The PC started normally after it
- **10 of 10 after the restart (11:54 AM):** "All 10 checks passed. This system meets the EAC Linux v2 requirements". Nothing had to change in the BIOS
- Epic's launcher as an AppImage, from launcher.epicgames.com (168 MB). That's the one Bazzite recommends. The Flatpak needs extra steps for the anti-cheat
- A double-click on it asks two things: if it should launch, and if he trusts it. After that it opens. It says "P 0.139.0 (Framewraith 45)"
- Signing in works, and his library shows his Steam games too. Ubisoft's games say "Not compatible", because Ubisoft Connect isn't available there
- Fortnite: 29.2 GB to download, 31.9 GB on the drive. The download started at 11:59 AM and was done by 12:12 PM. Fortnite puts its own icon on the desktop
- The first Launch asks for a one-time setup for Windows games, then to install the Easy Anti-Cheat service
- **Fortnite runs on Framewraith 0.9.4 (12:15 PM),** with sound, on the main monitor's full width. At 12:18 PM it was in a live match with 99 players, so the anti-cheat let it in. Sam: very smooth. No frame rate measured yet
- Right Shift and F12 shows nothing in it. MangoHud isn't started with Epic's launcher. Fortnite has its own counter, Show FPS

**0.9.5 on Sam's desktop, January 1, about 3:15 PM**

- The Updates page showed 0.9.5 with four clear lines and 317 MB. The update and the restart worked
- **The six buttons on the Security page stay in place, and the green one follows:** Firewall, Antivirus and VPN each in a picture. Works
- The startup menu had version numbers on this start. Sam likes that. It's the second time on the first start after an update, so our plain names most likely come back on the next one
- Resizable BAR is off on his RX 580: "Detected VRAM RAM=8192M, BAR=256M". Above 4G Decoding in the BIOS comes later, with the Tomb Raider test before and after
- **The Fortnite window works for real (3:20 PM):** the password, then "This PC is ready for Fortnite" and the checks, in our own window. Sam: looks really good, but the window can't be resized. Fixed in the code for 0.9.6
- The RGB lights card says Install although OpenRGB is installed. The card never looked. Fixed in the code for 0.9.6
- Installing OpenRGB again hung on "Installing..." in Gear Lever, and Launch did nothing. The downloaded file was gone, and there was no Applications folder. It's a normal app from Flathub in the code for 0.9.6
- **OpenRGB from Flathub works on the desktop (3:29 PM), with the Fortnite settings on.** It finds the four memory sticks and the ASUS ROG Crosshair VIII Hero. The list goes on below them, mouse and keyboard not seen in the picture yet. The Effects and Visual Map parts come with it
- **Every light in Sam's PC turns red with OpenRGB (3:43 PM):** memory, board, mouse, keyboard, the LED bars and the front fans. The bars and fans hang on the board's two Addressable RGB Headers, and OpenRGB starts with 0 lights there. 60 on header 1 woke the bars, and the same on header 2 the fans
- The Effects tab is hard to understand: each effect has its own small switch, and speed can start at zero. Sam: "I don't know how to apply these effects"
- **With Minimize on Close on, the effect goes on after OpenRGB's window is closed (3:52 PM).** Without it, the effect was gone, and Sam had to add it again
- **After a restart the lights come back by themselves (4:03 PM):** the saved profile with the Starry Night effect, without opening anything. The profile window had nothing ticked at first, so he had to select everything
- **Opening OpenRGB from the start menu while it waits near the clock starts a second one (4:05 PM).** Two rings, the lights flicker, and the second one only found two of the four memory sticks. Fixed in the code for 0.9.6
- His water cooler, the first ASUS ROG Ryujin (0b05:18ae), isn't in OpenRGB's list. OpenRGB 1.1 knows it, but Fedora's permission list is from 1.0 rc2 and doesn't have it
- **With OpenRGB's own newer list in /etc, the water cooler shows up (4:13 PM),** as ASUS ROG Ryujin AIO, next to the four memory sticks
- The cooler's lights follow the effect (4:15 PM). Its small screen stands still on the VRM temperature
- **Epic's launcher from the Hub gets the real file from Epic (4:20 PM)** and shows how far it is, but in a terminal. A bar on the card instead is in the code for 0.9.6
- **The launcher opened by itself after it, and Fortnite starts with a double-click on its desktop icon (4:31 PM),** without installing anything again. Sam: "as if it was running on windows"
- With its shortcut on the Hub's copy of the launcher, the game still starts (4:34 PM). Only the game opens, and the launcher waits near the clock. `-silent` opened the launcher's window, but that says nothing yet: a launcher was most likely still running, and it only came to the front
- **After a restart with the launcher's own switch on, Epic waits near the clock without opening its window (4:49 PM).** OpenRGB warns about two rule files at that start, as expected with the one made by hand
- After the same restart: Fortnite starts from its desktop icon with the Hub's copy of the launcher, and the lights come back by themselves, the water cooler too (4:50 PM). The startup menu wasn't looked at
- **Resizable BAR on, January 1, 5 PM.** In the BIOS of his ASUS board (5302), the Resize BAR button set to ON changed two things: Above 4G Decoding to Enabled and Resize BAR Support to Auto. After it: "Detected VRAM RAM=8192M, BAR=8192M"
- **Shadow of the Tomb Raider with it: 74 and 74.** High, 1080p, 0.9.5, same settings as on 0.9.3 the day before (72)

| | Average | Frames | Graphics card, lowest / average / 95% | CPU Render, lowest / average / 95% |
|---|---|---|---|---|
| Off, 0.9.3, December 31 | 72 | 11380 | 55 / 73 / 63 | |
| On, 0.9.5, run 1 | 74 | 11738 | 59 / 76 / 65 | 175 / 273 / 184 |
| On, 0.9.5, run 2 | 74 | 11732 | 59 / 75 / 65 | 175 / 273 / 186 |

- About 3% more. There's no run with it off on 0.9.5, so the update could have a part in it
- The startup menu has no version on a normal start of 0.9.5, only on the first one after the update. As expected
- After the game was closed, the panel still said Track (5:10 PM), and a bit later it was back. He tested it again at 5:17 PM: it works right
- **Internet speed on his desktop, 0.9.5 (6:27 PM):** 365 Mbps down and 366 while the upload ran, ping 18. Over Wi-Fi, in Firefox, with the power mode on Cruise. His plan is 300 down and 300 up. A second, finished test at 6:48 PM: 361.79 down, 368.95 up, ping 17, and 23 and 43 under load
- **The Mac layout on a real PC, 0.9.5 (6:19 PM):** the bar on top with our logo and "Menu", the clock at the right, the dock at the bottom, and round icons on the desktop. The Windows 10 and 11 layouts look right too, and every page of the Hub opens. Window buttons at the left weren't in the pictures
- The launcher's Library also lists his Steam games, and it calls the system "Framewraith 45"

## 0.9.6 on Sam's desktop, January 2, 2027

- [x] **The update came by itself** and was ready when he opened the Updates page. 0.9.5 to 0.9.6, one restart, no command
- [x] **The startup menu has the version numbers,** on the second start after the update: "Framewraith 0.9.6", "Framewraith 0.9.5, the version before", UEFI Firmware Settings, Start Windows
- The page said "Looking for updates" for a few minutes before that. Changed in the code for 0.9.7
- [x] **The water cooler is found with our own list.** He deleted his `60-openrgb.rules`, restarted, and OpenRGB lists the ASUS ROG Ryujin AIO with everything else. The folder `/etc/udev/rules.d` is empty. His own profile, Daily-Lights, is the active one
- [x] **An older version of a file comes back.** The switch on, saved at 08:47. Then he changed test-word.docx in ONLYOFFICE and saved it at 08:50. Previous versions showed the one from before, Put back said "Done", and the text he had added was gone. The changed one is in the list too, so both ways work. First time on a real PC
- After Put back, the Look button is green because the keyboard is on it. Close should have that. Changed in the code for 0.9.7
- **Found by Sam: Empty Trash on the desktop's Recycle Bin is gray, with a folder and two files in it** (9:01 AM). Fixed in the code for 0.9.7
  - The menu on Trash in the Files window was gray too, the button at the top of it worked. The cause is confirmed: he deleted one more file in Files, and Empty Trash could be clicked right away (9:04 AM)
- [x] **A deleted file comes back, also after the Trash was emptied.** test-powerpoint.pptx deleted in Files, Trash emptied, on the list of deleted files at 9:07 AM, Put back at 9:08. Files opened with it selected, and all three slides are there. First time on a real PC
  - It wasn't on the list until the hourly check, which he started by hand. Changed in the code for 0.9.7
- [x] The Games page has Epic's and Fortnite's own pictures, Open and Uninstall (9:14 AM). The Hub and the launcher both said that Epic starts with the PC, which he had turned on
- [ ] "Start Epic with the PC" in the Hub didn't change the launcher's own switch, the other way round worked. Fixed in the code for 0.9.7, tried with stand-ins only, not with the real launcher
- [x] Repair > Restart into the BIOS went straight into the BIOS (about 9:44 AM)
- [x] The Fortnite window can be made bigger, all ten checks are green and fit without scrolling (9:46 AM)
- [x] "How protected am I?" opens and reads clean (9:47 AM). Two things to look at, both true: the disk isn't encrypted and privacy mode is off. He didn't say if he made it bigger, it is the same kind of window as the Fortnite one
- [x] All six website links at the bottom of Help open the right page (9:51 AM)
- [x] **Shadow of the Tomb Raider with earlier versions of files on: 74** (9:56 AM). High, 1080p, 11646 frames, GPU 59 / 75 / 65 (min, average, 95%), GPU bound 99%. The same as the two runs on 0.9.5 without it, so it costs nothing in the game. Sam: very smooth, no choppiness
- **0.9.6 passes on his desktop.** Everything on `docs/test-0.9.6.md` is done. Found: Epic's startup switch and the gray Empty Trash, both fixed in the code for 0.9.7
- **Turned off in the Hub, the launcher's own switch stayed on** while the launcher was open (9:27 AM)
- **All apps are up to date, says the Hub, and the Claude app has an update.** The Hub doesn't look at apps in a box
