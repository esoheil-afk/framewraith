# Windows and Framewraith on one PC

> Still being tested. It works on [one real desktop](https://framewraith.com/real-pc) since December 28, 2026, with BitLocker off. Not for a PC you need every day. Try it in a virtual machine first.

## Before you start, in Windows

1. **Back up your files** to a drive you can unplug.
2. **Save your BitLocker recovery key.** Many Windows 11 PCs are locked with BitLocker without anyone having turned it on. Your key is at [aka.ms/myrecoverykey](https://aka.ms/myrecoverykey) if you sign in to Windows with a Microsoft account. Write it down, or save it on your phone.
3. **Shut Windows down all the way:** hold Shift while you click Shut down.

## Which drive to pick

Pick **Use entire disk** for the second drive. "Share disk" opens a window about reclaiming space, where you'd delete things by hand.

**Two drives are safest.** Windows stays on its own, and Framewraith gets the other one. If you can, unplug the Windows drive during the install. Then nothing can happen to it.

The installer says under each drive if Windows is on it. On its last page, before anything is erased, it says what goes and what stays:

- "Windows on the 2 TB WD stays as it is. Nothing on that drive changes."
- "Everything on the 1 TB Samsung is erased."

If a line in red says that Windows is included, go back and pick the other drive.

## Every day

- **When the PC starts,** a menu shows for 10 seconds. Framewraith starts by itself if you don't pick anything. "Start Windows" is the last line.
- **Use a keyboard with a cable or its own USB receiver for that menu.** Bluetooth keyboards don't work there yet, because Bluetooth only starts with the system.
- **From Framewraith:** open Framewraith Hub, then Your PC, and click Restart into Windows. The start after that is Framewraith again.
- **Add Windows later?** It shows up by itself after a restart.

## When the Windows drive is locked with BitLocker

The menu then says "Windows: start it from the Hub", and doesn't start it itself. BitLocker notices when Windows is started from another menu, and asks for the recovery key. Restart into Windows doesn't have that problem, because your PC starts Windows the same way as always. Your PC's own startup list works too: press F8, F11 or F12 right after turning it on.

**Turning Windows' encryption on, or back on, after installing Framewraith:** take the USB stick or DVD out first. Windows refuses while one is in the PC that it could start from. Keep Secure Boot on: without it, Windows 11 hid the Device encryption page in our test. Start Windows with Restart into Windows, turn the encryption on, and save the new recovery key before the next restart.

## If something looks wrong

- **Windows asks for the recovery key:** type it in once. From then on, use Restart into Windows. In our test that was enough: it asked once, because its encryption had been turned on after a start from our menu, and not again after the key and a Windows update.
- **Windows restarts for an update and you end up in Framewraith:** go back with Restart into Windows and let it finish.
- **The PC goes straight to Windows:** pick Framewraith in your PC's own startup list, and put it first in the PC's firmware settings. A large Windows update can change that order.
- **The clock in Windows is off by a few hours:** Framewraith sets this by itself after its first start with internet. If it's still off, sync the clock once in Windows.

[Tell us how it went](https://github.com/esoheil-afk/framewraith/issues/new/choose), good or bad.

What works with your Windows drives afterwards, and why games need their own: [Your Windows drives](windows-drives.md).
