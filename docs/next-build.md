# Checklist for 0.6

What Sam asked for, in one place. The details are in the [roadmap](../ROADMAP.md).

**Before the build starts,** every line here is either checked off, or marked "moved" with the version it moved to, and Sam has seen the list. New findings from the 0.5 test get added at the bottom.

## Asked for

- [ ] Starting screen: one logo that pulses, no spinning circle. Was meant for 0.5, so it comes first
- [ ] The black screen before it: our name big and in green, with "Loading" under it, in place of the small white line (Sam asked on December 25). See below
- [ ] Copy and paste with VMware, both ways, files too
- [ ] Start menu organized like Windows: pinned apps, search, All apps from A to Z. Preview picture first
- [ ] One Help: ours. KDE's Help Center leaves the menu
- [ ] Go through every installed app: keep, hide or change
- [ ] Motherboard tools: ASUS and MSI laptops, lights, fans
- [ ] No terminal for the rest: privacy check, Fortnite check, RGB lights, WinBoat, security lab, More apps, Streaming, Manage, Tweaks, Repair
- [ ] An installer window that can be moved and minimized
- [ ] Get deleted files back
- [ ] USB protection, and "Scan this drive?"
- [ ] A fix button next to each item in "How protected am I?"
- [ ] A lock icon on Lockdown's question
- [ ] A start menu that's less see-through
- [ ] Music and video studio group
- [ ] German for our own parts
- [ ] Faster: startup, memory and install (below)

## The black screen at startup

It belongs to the startup menu (GRUB), before Linux runs. Nothing can move there: it does one thing at a time, and that's loading the system. So the pulsing logo starts on the next screen.

1. **Safe, for 0.6:** the name drawn with plain characters in green, and "Loading" under it. Needs nothing extra, and works with Secure Boot
2. **Make it shorter:** 23 seconds in VMware on Sam's laptop, 46 on the first start. The startup file (153 MB) is what loads. How long it takes on a real PC isn't measured
3. **Real picture of the logo:** only after a test with Secure Boot on. People report that pictures and themes there were ignored, and some that the PC hung after an update. A PC that doesn't start is worse than a plain screen

## Copy and paste with VMware

The plan: [ovt-wayland](https://github.com/goproslowyo/ovt-wayland), a rebuilt open-vm-tools with builds for Fedora 45 and Bazzite. It says text, pictures, files and dragging work both ways on KDE.

- No cost on a real PC: the VMware service only starts inside VMware
- One person keeps it up, and the changes are large. Use one fixed version, check its checksum, and never download "latest"
- If it doesn't fit a newer Fedora, the build uses Fedora's own version again instead of stopping
- Our own clipboard helper goes away when this works, so two things don't fight over the clipboard
- Test: text and a file both ways, dragging, after suspending, and that nothing else changed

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

Nothing yet. Testing starts December 25.
