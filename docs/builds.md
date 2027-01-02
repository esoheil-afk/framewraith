# Every build

One row for every ISO we made, including the ones that failed. The [test log](test-log.md) has the details, and the [changelog](../CHANGELOG.md) says what's new for people who download it.

## How builds are named

`framewraith-0.4-12242026.iso` is Framewraith, version 0.4, built on 12/24/2026.

- Every build that a PC can get has its own version number, also without an ISO, so no two are ever the same (Sam's rule since December 30, 2026, after 0.9 was built twice).
- The date is the day it was built, month first, without dashes.
- The installer shows the same thing: "Version 0.4 (build 12242026)".
- A test build isn't for download. When one passes, that version goes on the website.

## The list

The Code link opens the project exactly as it was for that build.

| Version | Built | Code | Published | Result |
|---|---|---|---|---|
| 0.1 | 12/22/2026 | [`c09664d`](https://github.com/esoheil-afk/framewraith/tree/c09664d12cd1ef74574de136567fe9d74efc1e68) | No | The ISO was made. Never tested by a person. Under an earlier name |
| 0.2 | 12/23/2026 | [`1d3823b`](https://github.com/esoheil-afk/framewraith/tree/1d3823b1355cea2edfbe2b1e086b135ff7c851d4) | **Yes** | Works in VMware. Slow: about 1 hour 30 to install |
| 0.2.1 | 12/23/2026 | [`333ad02`](https://github.com/esoheil-afk/framewraith/tree/333ad025f9009325c02ac75563faa40c4962df41) | No | Installs in the automatic test. No person tried it |
| 0.2.2 | 12/23/2026 | [`d0ef99b`](https://github.com/esoheil-afk/framewraith/tree/d0ef99b1f994701cbfc9e4e2b90d5387e89bcd98) | No | Works in VMware. About 12 minutes to install. Clock wrong during the install |
| 0.3 | 12/24/2026 | [`6f3abd5`](https://github.com/esoheil-afk/framewraith/tree/6f3abd5134b70f84dbd4e41f8cdfcb2ee7f37f52) | No | Works in VMware. About 7 minutes to install. Clock still wrong in the installer |
| 0.4 | 12/24/2026 | [`5f3f52b`](https://github.com/esoheil-afk/framewraith/tree/5f3f52b1d6e969e6a991037917af4f70baf8c4f2) | No | Passed the automatic test. Installs in 5 minutes 50 seconds in VMware on Sam's laptop, with the clock right all the way. Sam is still testing the installed system. Updates from 0.3 and goes back. Known bugs: an updated PC loses its old wallpaper and doesn't get the Welcome icon, the privacy shield is blank, and Update Now on the Manage page mentions Bazzite Updater. Lockdown's shortcut changed after this build. A first try ([`40b06c5`](https://github.com/esoheil-afk/framewraith/tree/40b06c5c094577a8348700968c2d312489527938)) passed the automatic test, but still said 0.3 in its name and on its screen, so it was replaced. The next try stopped because Fedora's server didn't answer. A third was stopped on purpose to add the Help page. The fourth was stopped by our own no-AI check, because "claude" was a search word in the start menu |
| 0.5 | 12/24/2026 | [`57cac74`](https://github.com/esoheil-afk/framewraith/tree/57cac74) | **Yes** | Passed the automatic test on the first try: installed in 5 minutes 1 second, nothing failed at startup, firewall closed, 1.8 GB of memory in use. No person has tried it yet. Sam approved it as a public beta. The public ISO was built again from `main`, because the test ISO gets its updates from the test channel. Same name, different checksum |
| 0.6 | 12/25/2026 | [`76affc5`](https://github.com/esoheil-afk/framewraith/tree/76affc5) | No | Passed the automatic test on the first try: installed in 4 minutes 12 seconds, nothing failed at startup, 1.8 GB of memory in use, and Lockdown's shortcut works. The pictures show the pulsing logo, the name on the black screen, the name at the top right of the login screen and the desktop icons down the side. Sam tested it in VMware the same day: most of it works, and what didn't is in the [test log](test-log.md) and on the list for 0.7 |
| 0.7 | 12/25/2026 | [`5d726ec`](https://github.com/esoheil-afk/framewraith/tree/5d726ec) | No | Failed the automatic test, and was never given to a person. The install works in 4 minutes 12 seconds and leaves the Windows drive unchanged, and Windows starts from the button. **Windows didn't start from the startup menu.** A first run of the test never began, because the test's own virtual PC had two drives on one slot |
| 0.7.1 | 12/25/2026 | [`9b46594`](https://github.com/esoheil-afk/framewraith/tree/9b46594) | No | Passed the automatic test. Windows starts from the startup menu and from the button, and its drive is unchanged after the install. 8 minutes 52 seconds to install, on a slower GitHub machine than the one that took 4:12. Still open: WhatsApp's logo is missing again. Sam tested it on December 26 with a real Windows 11 in VMware: about 16 minutes from the start of the install to the desktop, Windows from the startup menu works, the clock is right in both. The black screen takes 3 to 5 minutes with a TPM, and Windows stood still once after Restart into Windows |
| 0.7.2 | 12/26/2026 | [`5c8a174`](https://github.com/esoheil-afk/framewraith/tree/5c8a174) | No | Passed the automatic test, which has a TPM from now on. The startup file isn't measured anymore, on the ISO and on the installed system: "rmmod tpm" is the last thing in the TPM's list. Windows starts from the menu and the button, and its drive is unchanged. Installed in 7 minutes 13 seconds. How long the black screen takes in VMware is for Sam to see. No person has tried it yet. The first try stopped before the ISO, because later lists in the checklist didn't say "Moved to" |
| 0.7.3 | 12/26/2026 | [`fba839a`](https://github.com/esoheil-afk/framewraith/tree/fba839a) | No | Passed the automatic test on the first try. Framewraith Hub in its new look, the hello page, Updates, search and the dual boot fixes. Windows starts from the menu and from the button, its drive is unchanged, and its line leaves the menu when the drive is taken out. Installed in 6 minutes 52 seconds, 1.9 GB of memory in use. No person has tried it yet. Not tested: a real update through the new Updates page, because that needs a version after this one |
| 0.7.4 | 12/27/2026 | [`4b5e485`](https://github.com/esoheil-afk/framewraith/tree/4b5e485) | **Yes** | Passed the automatic test on the first try. The startup menu with our logo on the ISO and on the installed system, the corners on the sign-in page, the installer next to the side panel, the Restarting screen, Updates with its options and the new desktop icons all came up. Installed in 5 minutes 2 seconds. The pictures don't show About this PC, Update history and Streaming. Two small faults found in it and fixed the same evening: the menu called a command GRUB doesn't have (nothing visible went wrong), and one line on the ISO's menu was too long and got cut off. Sam tested it that evening in his virtual machine, with BitLocker on, and updated it four times from the Updates page. Everything he found is fixed, and he approved it as the public beta. The public ISO was built again from `main` ([`54667e9`](https://github.com/esoheil-afk/framewraith/tree/54667e9)) and passed the automatic test too. That one took 12 minutes 3 seconds to install, the slowest so far. The ISO build was slower the same evening, so a slow GitHub machine is likely, but not proven. No person has installed the public ISO yet |
| 0.8 | 12/28/2026 | [`d21d631`](https://github.com/esoheil-afk/framewraith/tree/d21d631) | No | Passed the automatic test on the first try, in a virtual machine. Nobody has tried it yet. Installed in 8 minutes 12 seconds on GitHub's computers, where the same test has taken between 4 and 12 minutes. The first one with what the real PC showed: the right numbers, plainer drives in the installer, "Use entire disk" from the start, and Windows in the menu from the first start |
| 0.8.1 | 12/29/2026 | next | No, and no ISO | A test build for PCs that are on 0.8. Everything Sam ran into on his first day on the real desktop. The first try was held back by the check before release: the system itself was fine, but a new test for two monitors waited forever. No PC got it. The second try, the same evening, passed and is out as `test`. In the virtual machine these worked: the title bars, the power icon, the holidays, full speed during a pretend game and back, power by hand, the wallpaper package, and two screenshots with real keys. Not known: two monitors and the copy on the clipboard. Both tests were wrong, not the system, and are fixed for the next build. Sam tests both on his desktop |
| 0.8.2 | 12/30/2026 | next | No, and no ISO | A test build for PCs that follow `test`. This PC with drive properties and Clean up, drives that open at sign-in, the Power button, our own icons, easy commands, the cheat sheet, PowerShell, and what Sam found on 0.8.1: the clock on the second monitor, the wallpaper on the upright one, the Updates page, AM and PM, the version on About this PC. It passed the check before release and is out as `test` since 1:10 PM (run 52804180601). The Power button, the drives, This PC and the wallpapers worked in the virtual machine. One thing to look at: the first press of Print Screen saved nothing there, the second one did. On 0.8.1 both worked. Cause unknown |
| 0.9 | 12/30/2026 | next | No, and no ISO | A test build for PCs that follow `test`, the first round of 0.9. The side panel with gauges, on the second monitor if there is one, the new terminal, rounded icons for the Mac layout, Homebrew's statistics off, and what Sam found on 0.8.2: the wrong "is available", the name of the Windows drive in Files, Properties on the This PC icon, three folder pictures, a picture for external drives. It passed the check before release and is out as `test` since 8:33 PM (run 52874998375). In the pictures the new side panel, the terminal, This PC and the green folders look right. Two things don't work there: Properties on the This PC icon still shows KDE's window, because KDE puts the program's name behind the title (changed for the next round, not tried yet), and Files had no "This PC" at the left (cause unknown, on 0.8.2 it was there). Print Screen saved nothing, but the pictures show a locked screen, so that says nothing about 0.9. The test turns the lock off from now on On Sam's desktop the side panel flickered: a heat with a fraction, like 51.875, stopped the drawing |
| 0.9, second round | 12/30/2026 | next | No, and no ISO | The same number for a different build, which was a mistake: on the screen nobody can tell the two apart. Replaced by 0.9.1 the same night. The side panel draws every heat, and one bad reading can't take the rest along. It's on the main monitor again (Sam's choice), and a switch on the Appearance page puts it on the second one. The first push was replaced by a newer one within minutes, before its check. Properties on the This PC icon knows KDE's longer title. `ipconfig`, `systeminfo`, `tasklist` and `cls` just work in the terminal. The automatic test doesn't lock its screen anymore. It passed the check before release and is out as `test` since 9:49 PM (run 52884994008). Properties on the This PC icon, "This PC" in Files and both Print Screen presses worked there this time. The side panel's fix can only be seen on a PC with a heat sensor |
| 0.9.1 | 12/30/2026 | next | No, and no ISO | Exactly the second round of 0.9 with its own number, because Sam wants every build to have one. Only the number and the text of What's new are different. It passed the check before release and is out as `test` since 10:50 PM (run 52891799632), with the same good results as the second round. On Sam's desktop and virtual machine on December 31: the panel is steady, Properties and `ipconfig` work, Tomb Raider gives 72. What didn't: the Updates page kept offering 0.9.1 after the automatic update had already got it |
| 0.9.2 | 12/31/2026 | [`b3ac4ae`](https://github.com/esoheil-afk/framewraith/tree/b3ac4ae) | No, and no ISO | What Sam found on 0.9.1. The Updates page says when the automatic update is at work, and looks again when it's over. In the side panel: processor before graphics, 64 GB instead of 63, and a card with the read and write speed of the drives (his idea). `memory` with plain names and 64 GB, a clear layout for `ipconfig` (also as `network`), and the headings of `commands` above their columns. Passed the check before release (run 52984534963), out as `test` since 10:25 AM. Sam updated his laptop and his desktop, and the new panel looks right |
| 0.9.3 | 12/31/2026 | [`1452730`](https://github.com/esoheil-afk/framewraith/tree/1452730) | Test ISO | Meant as the next public beta, if Sam's tests pass. Our own window frame with a line, a square and an X (his idea), also for the title bars of our own apps. Office files open in ONLYOFFICE and not in ChatGPT. A PDF icon that says PDF (his idea). Apps can become the default again (`qtpaths`). Small windows have our own bar. The box on a screenshot starts as a line. `ipconfig /all` says MAC address. The side panel says The Hub, not python3. Passed the check before release (run 53007923795), out as `test` since 12:50 PM. The window buttons look right in the check's pictures. Test ISO `framewraith-0.9.3-12312026.iso`, 8.7 GB, SHA-256 `d8bf312472bbf019688d5d0e54163a5e133f9eb37a578488f962242822c68313` (run 53011734852). It passed the automatic install next to a pretend Windows, in 6 minutes 42 seconds |
| 0.9.3, public | 12/31/2026 | [`32c2748`](https://github.com/esoheil-afk/framewraith/tree/32c2748) | Public beta | Sam's yes at 4:19 PM on December 31. The tested code (`1452730`) with a new What's new for people who come from 0.7.4. Build run 53040161394 passed, and it's out as `latest` since 4:50 PM. The ISO is run 53044907647 (8.2 GB), it passed the install test, and it's on the download server since 6:53 PM. The website followed at 7:07 PM. **Result: public** |
| 0.9.4 | 12/31/2026 | [`59e92c9`](https://github.com/esoheil-afk/framewraith/tree/59e92c9) | Test build, no ISO | The Security page in the Hub: firewall, antivirus, VPN, privacy, passwords and the Kali Linux tools in one place, with a button for each at the top. Seen in a drawn window only, not on a real PC yet. The Kali button was tested with stand-ins, not with the real download. Run 53074076746 passed, with the start in a virtual machine, and it's out as `test` since 9:43 PM. That check opens the Hub on the Updates page, so it didn't open the Security page. On January 1 it passed in Sam's virtual machine and on his desktop. Lesson: look if a tool runs, not only if it's installed. nmap stopped and tcpdump can't work in a box without administrator rights. **Result: passed, for `test` PCs only** |
| 0.9.5 | 01/01/2027 | on `next` | Test build, with a test ISO | A window that checks a PC for Fortnite, sets what's missing and can undo it, and Epic's launcher on the Games page. The Mac layout with a Menu button and our window frame, the Go back questions in our own look and with the version number, buttons that stay in place on the Security page, nmap without an extra word, VSCodium and Visual Studio Code, and on the ISO a welcome window you can move, our greeting in the terminal and Track mode while it installs. Windows seen as drawn pictures. The Mac bar, the ISO and the launcher's real download not seen yet. A first try (run 53167060176) was stopped before any PC got it, until Fortnite ran on Sam's desktop. **Result: passed** (run 53186910793), out as `test` since 2:51 PM on January 1. **Its test ISO passed the install test too** (run 53190637744, 8.7 GB). In its pictures the welcome window no longer covers the side panel, the panel shows 0.9.5, and the power mode goes to Track while it installs |
| 0.9.6 | 01/01/2027 | on `next` | Test build, no ISO | Undo a mistake: every hour the PC keeps earlier versions of someone's own files, and a right-click in Files or a page in the Hub brings them back. Tried here on a real Btrfs drive with 30,000 files: 3 seconds the first time, half a second after that, and it makes room by itself on a full drive. Also the version in the startup menu on every start, Restart into the BIOS, Epic's launcher with a progress bar, its own picture and a startup switch, OpenRGB as a normal app that keeps the lights on, windows you can make bigger, and links from Help to our website. Seen in drawn windows, not on a real PC. **Result: passed (run 53214522734), out as `test` since 6:44 PM on January 1.** Undo a mistake is on for a new account and its clock runs. Bringing a file back wasn't tried in the virtual machine: the check itself had a mistake in it, which is fixed for the next build. So Sam's test of that is the first one on a real system Sam tested it on his desktop on January 2: everything on the list passed, with two findings for 0.9.7 |
| 0.9.7 | 01/02/2027 | on `next` | Test build, no ISO | The Restore page: a file, restore points, system settings one at a time, or the version before. A restore point is made before apps from the Hub or the store and before updates. What Sam found in 0.9.6: Epic's startup switch changes the launcher's own setting too, and Empty Trash isn't gray with files in it. The Updates page says when this PC updated by itself. New accounts hear that earlier versions of files are kept. Geekbench on the Apps page, ONLYOFFICE with our window buttons, the license files. Not in it: the security score, and the backup to a USB drive tried for real. Seen in drawn windows, not on a real PC. **Result: passed (run 53313984319), out as `test` since January 2, 10:28 AM.** Every page of the Hub opens, and system settings, restore points and the store's hook work in the virtual machine. Two findings, neither held it back. System settings lists three files that the PC changes by itself (two from the Power button, one list of devices). And a file that's put back and then deleted within the same hour comes back as the version with the mistake. That one is in 0.9.6 too, where the check never ran because of a mistake in the test. Both are fixed in the code for the next build |

### Why there's a 0.2.1 and a 0.2.2

We made four test builds in two days and called all of them 0.3. Two and two even had the same file name. They were given their own numbers on 12/24/2026, in the order they were made. The files were renamed, but 0.2.1 and 0.2.2 still say "0.3" on their own screens, because that's baked in. From 0.4 on, the name and the screen always match.

The dates up to here follow GitHub's clock, which runs 5 hours ahead of New York. From 0.4 on they follow New York.

## What changed, what worked, what didn't

### 0.1

- **New:** three desktop styles, help with `.exe` files, virtual machines, a live ISO.
- **Didn't work:** the first try used `bootc-image-builder`. It refused our system, because it has no package list for `bazzite-45`.
- **Fix:** use Bazzite's own live installer.

### 0.2

- **New:** the Framewraith name, one ISO for AMD, Intel and Nvidia, privacy tools, the `how` command.
- **Worked:** starts, installs, all three desktop styles.
- **Didn't work:** 1 hour 30 to install with nothing moving on the screen, an extra restart, Bazzite's name and blank icons in places. VMware needs UEFI and 3D graphics off.

### 0.2.1

- **New:** a new way to install that copies a ready system instead of unpacking 258 layers.
- **Worked:** installs in 4 minutes 12 seconds in the automatic test.
- **Didn't work:** the automatic test installed without a window, so the system started to a text login. The test was wrong, not the system. Run the way a person does it, it reached the desktop.

### 0.2.2

- **New:** our own Welcome window, login screen and live panel.
- **Worked:** about 12 minutes to install on Sam's laptop, and no extra restart.
- **Didn't work:** the clock jumped 5 hours during the install, a green bar hid our logo, and a black screen said nothing.

### 0.3

- **New:** progress bar, time left, step list, "Done in 12 minutes" page.
- **Tries:** three. The first was stopped after 3 minutes to add Sam's install times. The second froze for 47 minutes on a download from Fedora. The third worked.
- **Worked:** about 7 minutes to install, starts in 27 seconds, apps, sound, video and privacy mode.
- **Didn't work:** the clock went 5 hours back when the installer opened, the green bar crossed the logo, app icons inside a folder opened as text, and privacy mode asked for a password without showing it was on.

### 0.4

- **New:** Kdenlive in the Welcome window, a searchable Help page, a shortcut for Lockdown (Windows key + Shift + L), and the new file names. Also a new Welcome window with three ways to use the PC, new wallpapers and panel, Lockdown, file backup, privacy switch without a password.
- **Worked in the automatic test:** the clock is right all the way through, the green bar is clear of the logo, the name is the same everywhere, and nothing fails at startup.
- **To test by a person:** everything new, updating from 0.3, and going back.

### 0.5

- **New:** a firewall closed to the network, going back that sticks, one Updates page, app installs with a progress bar, password managers, drive health and speed, three more desktop icons, a Heat line in the side panel, and shorter installer slides.
- **Worked in the automatic test:** all of the install, the name everywhere, the clock, the new firewall, the check that decides about background updates, and all five desktop icons.
- **To test by a person:** the Updates page and going back, installing apps on the card, opening and closing the firewall, the privacy shield, Lockdown's new shortcut, and copying a file from Windows in VMware.

### 0.6

- **New:** one pulsing logo while starting, the name on the black screen, a time-left estimate that holds, Secure Boot steps, a firewall like Windows, the protection check as a window, Uninstall on the cards, real app icons, tools out of Apps, desktop icons down the side, and shortcuts where KDE looks for them.
- **Left out on purpose:** dual boot, copy and paste with VMware, the new start menu. They're in [the list for 0.7](next-build.md).

### 0.7

- **New:** Windows found by itself and put in the startup menu, a button that restarts into it, a safe way for drives locked with BitLocker, an installer that says which drive has Windows and what gets erased, an on/off switch for the firewall with its own icon, messages when a setting changes, Lockdown's own window, addresses in the side panel as a choice, logos for websites, a tidier list of drives, and a better guess of the minutes left.
- **Found before the build:** the startup menu can't see a second drive on many PCs. The pretend Windows in our own test showed it.
- **Worked in the automatic test:** the install, the unchanged Windows drive, the button into Windows, the clock, the firewall's switch in every position, our disk's name, the hidden line in Files, and six of seven website logos.
- **Didn't work:** "Start Windows" in the startup menu said it couldn't find Windows. Waking the second drive gives the drives other numbers, and the menu still remembered what it had read under the old ones.

### 0.7.1

- **Fix:** the menu waits 3 seconds after waking the drives, until it has forgotten the old numbers. If Windows still isn't there, the PC restarts, because the menu's other lines may not work then either. Tried with a copy of Fedora's code on a SATA and an NVMe drive before this build, and it works in the automatic test.

### 0.7.2

- **New:** a startup menu that leaves the TPM out of it, no error line before Windows starts, the drives shown on the installer's page, an erase button that is always orange, and clearer words on the black screen and for the blue one.
- **Tried before the build:** in a virtual PC with a TPM, a copy of the startup menu measured each of ten files. With the new line it measured none. Fedora's own signed one and VMware's speed can only be seen in the real test.

### 0.7.3

- **New:** Framewraith Hub on every page, a page that says hello, updates that look first and ask, search, real numbers on Your PC, a Faster start switch, and an installer window that can be moved and minimized.
- **Changed:** Restart into Windows lets the desktop close the normal way. The test clicks it like a person who is signed in, with windows open, and its message is on the screen 2 seconds later. The TPM is only left out of the startup menu in a virtual machine.
- **Seen in the test's pictures:** the installer has a title bar without a close button. The taskbar still shows it under Firefox's icon. On Tweaks, the long line under the title runs over the northern lights and is hard to read there.
- **Before the build:** Windows' encryption with the button passed on 0.7.2 in VMware, see the test log.

## Checksums

| Version | SHA-256 of the ISO |
|---|---|
| 0.1 | `7a93265884d99c65ae43ad229ad3ad2d442cf3ab08f0daf11251fe53457a09ac` |
| 0.2 | `a95d95c0dfa6734ca57f2ee30913af6b74c85ebc7cba27ba8842f9a0cff09c2e` |
| 0.2.1 | `f93cc14ea5f6dae588cfb045b611e9274403003b05168c734763b8c84ba42932` |
| 0.2.2 | `55eb7b87e7278d6a066e6aaba268aed4c8e8e9a7f54d20f79cb53dc3be85fbf5` |
| 0.3 | `da34dc9937c78247484ae6838a4a03e04a0b97805e63831650f06fdffb481b8a` |
| 0.4 | `515c64490329f9f08f53ab7e80294f7f2388ce7c355f014977ffed665e793c0a` |
| 0.5, the public one | `f4de95029242b4cb0c766c733ec18bb27edada3df8d4934602da860661f818d3` |
| 0.5, test ISO | `a0f7651140a9ca5421d543ab1259ada589ea1908cf2d8e59de9ad17462c2f877` |
| 0.6, test ISO | `efa01efbdee9c7d08c2cf380b0abfffa2c637c558d241697583f4b8ad4d7de55` |
| 0.7, failed | `b2265986afea9d3256ad8d7ca482e6da518c8b38e99dc8d1ff441a219cb32bf5` |
| 0.7.1, test ISO | `778195edb05430559a7dc061ec808e922933ae31f6541ec846bfba992d1452c0` |
| 0.7.2, test ISO | `31356660851c33ee2684d5d6b985d6587267aa21f97220f727af2187871da652` |
| 0.7.3, test ISO | `b67938b2ab0adbb0071721c28bf414f94aef85e9fc5816db803ff9e5383fba85` |
| 0.7.4, the public one | `ab28d884a778f52077f8d9bc73c4c7c3aad140eef2af1282a105c687504a8bc7` |
| 0.7.4, test ISO | `9b9fc743e2325d1e4eeeada5d1872e8334024acd9c61c336cdf3266d88cab299` |
| 0.8, test ISO | `bfc4be55470e16aa0beb356f1b99a404472af5b3fefbf2939d4cf0efd57a0d95` |
| 0.7.2, test ISO | `31356660851c33ee2684d5d6b985d6587267aa21f97220f727af2187871da652` |
| 0.7.3, test ISO | `b67938b2ab0adbb0071721c28bf414f94aef85e9fc5816db803ff9e5383fba85` |
| 0.9.3, the public one | `a3cbafba26bd34098211e7d256a6fd3b001d6103c504108e8172a4dba02c3788` |

## Test downloads

For testing only. You need to be signed in to GitHub, and it deletes them on March 24, 2027.

| Version | File |
|---|---|
| 0.2.1 | [framewraith-0.2.1-12232026.iso](https://github.com/esoheil-afk/framewraith/actions/runs/51644731697/artifacts/17792751071) |
| 0.2.2 | [framewraith-0.2.2-12232026.iso](https://github.com/esoheil-afk/framewraith/actions/runs/51644731697/artifacts/17791877079) |
| 0.3 | [framewraith-0.3-12242026.iso](https://github.com/esoheil-afk/framewraith/actions/runs/51644731697/artifacts/17791434318) |
| 0.4 | [framewraith-0.4-12242026.iso](https://github.com/esoheil-afk/framewraith/actions/runs/51652129442/artifacts/17797297212) |
| 0.5 | [framewraith-0.5-12242026.iso](https://github.com/esoheil-afk/framewraith/actions/runs/51685515453/artifacts/17810051721) |
| 0.6 | [framewraith-0.6-12252026.iso](https://github.com/esoheil-afk/framewraith/actions/runs/51827160490/artifacts/17865503890), deleted on March 25 |
| 0.7.1 | [framewraith-0.7.1-12252026.iso](https://github.com/esoheil-afk/framewraith/actions/runs/51898606875/artifacts/17893333593) and its [VMware folder](https://github.com/esoheil-afk/framewraith/actions/runs/51898606875/artifacts/17893399107), deleted on March 26 |
| 0.7.2 | [framewraith-0.7.2-12262026.iso](https://github.com/esoheil-afk/framewraith/actions/runs/51982738474/artifacts/17926127609), its [VMware folder](https://github.com/esoheil-afk/framewraith/actions/runs/51982738474/artifacts/17925923669) and the one [with two drives](https://github.com/esoheil-afk/framewraith/actions/runs/51982738474/artifacts/17925414466), deleted on March 26 |
| 0.7.3 | [framewraith-0.7.3-12262026.iso](https://github.com/esoheil-afk/framewraith/actions/runs/52053604532/artifacts/17953834927), its [VMware folder](https://github.com/esoheil-afk/framewraith/actions/runs/52053604532/artifacts/17954169851) and the one [with two drives](https://github.com/esoheil-afk/framewraith/actions/runs/52053604532/artifacts/17954587719), deleted on March 27 |
| 0.8 | [framewraith-0.8-12282026.iso](https://github.com/esoheil-afk/framewraith/actions/runs/52424119218/artifacts/18105383168), its [VMware folder](https://github.com/esoheil-afk/framewraith/actions/runs/52424119218/artifacts/18106006753) and the one [with two drives](https://github.com/esoheil-afk/framewraith/actions/runs/52424119218/artifacts/18104139512), deleted on March 28 |

## Lessons, also for the next project

1. **Settle the naming on day one, and don't change it.** Name, version, date. One version per build, the same in the file name, on the screen, on GitHub and on the website.
2. **Copy a ready system, don't unpack layers.** That took the install from 1 hour 30 to about 7 minutes.
3. **Test the way a person does it.** An automatic test that skips the window can fail when the system is fine, or pass when a page is broken.
4. **An automatic pass isn't a finished test.** Most of the problems in 0.2.2 and 0.3 were found by a person looking at the screen.
5. **Anything that takes longer than a few seconds has to say so.** A still screen looks broken.
6. **Expect the PC's clock to be in local time.** Windows and VMware keep it that way. Get the time zone right before the installer opens.
7. **Downloads freeze.** Give every long step a time limit and let it start over.
8. **Check names against the version you ship.** The dark bar failed once because we used a name from another version of it.
9. **Keep the upstream ID.** Scripts and app sources look for `bazzite`. Change only what people see.
10. **Look up an app before listing it.** Two we picked weren't on Flathub.
11. **Icons go on the desktop, not in a folder there.** KDE asks whether to open or edit icons inside a folder.
12. **In VMware:** UEFI on, 3D graphics off, outside OneDrive.
13. **After adding icons, make the icon list again.** Files on an installed system all have the same date, so a stale list is never noticed and new icons stay blank.
14. **Never take out a file that people's settings point to,** like a wallpaper. A fresh install looks fine without it. Only an update shows the problem, so test one before every release.
15. **Test the whole way, not the pieces.** The menu line was correct, the command existed and ran without an error, and Windows still didn't start. Only a test that really picks the line showed it.

## Rules for the next build

1. Raise `DISTRO_VERSION` in `distro.env`.
2. Add its row to the table above. The build stops if the row is missing or the name was used.
3. After the test, write down the result, the checksum, the download link, what worked and what didn't.
