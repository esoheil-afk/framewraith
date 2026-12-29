# Your Windows drives

**The short answer:** you can copy your files over from a Windows drive. Don't run your games from one. This is also [on the website](https://framewraith.com/windows-drives).

## What each kind of drive is good for

| Format | Good for | Games on Framewraith |
|---|---|---|
| **NTFS**, your Windows drives | Copying your files over | **No.** Some won't start, and it can damage the files on that drive in time |
| **exFAT**, most USB sticks | Moving files between both systems | **No.** Don't keep your only copy of anything on it |
| **Btrfs**, what Framewraith uses | The system, your files, and games on an SSD | **Yes.** Windows can't read it by itself |
| **Ext4** | Games on an older hard disk | **Yes.** Windows can't read it by itself |

A guide on [Valve's wiki](https://github.com/ValveSoftware/Proton/wiki/Using-a-NTFS-disk-with-Linux-and-Windows) says the same about Steam and NTFS: not recommended, and not officially supported.

## Your games

1. **Install them again on the Framewraith drive.** Don't point Steam at your Windows library
2. **Check your saves first.** Many games keep them in the Steam Cloud, but not all of them
3. **Keep Windows' copy** if you still play there

Giving a whole drive to Framewraith means formatting it as Btrfs or Ext4, and **that erases it**. Copy everything off first.

## Turn off Fast Startup in Windows

With it on, Shut down leaves part of Windows asleep, and it holds on to your drives and sometimes your network. That's a common reason when Wi-Fi works in Windows and not in Linux.

Control Panel > Hardware and Sound > Power Options > **Change what the power buttons do** > **Change settings that are currently unavailable**. Untick **Turn on fast startup** and save.

## Two systems, two drives

- **Give each one its own drive.** It's the safest way, and the only one that's been tested here. [The steps](dual-boot.md)
- **Windows doesn't show the Framewraith drive.** That's normal. If it offers to format or initialize that disk, click **Cancel**
- **Installing Windows again later?** Unplug the Framewraith drive first
- **Framewraith doesn't start after that?** Start from the Framewraith stick and choose **Repair the startup menu of an installed system**

## Credit

Much of this comes from the people behind [Bazzite](https://bazzite.gg), who worked it out and [wrote it down](https://docs.bazzite.gg/Gaming/Hardware_compatibility_for_gaming/). Not every step has been tried on Framewraith yet. What has is in the [test log](test-log.md).
