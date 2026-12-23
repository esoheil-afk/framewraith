# Test log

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
| Installs and restarts | Not tested yet |
| Welcome page after login | Not tested yet on an installed system |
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
