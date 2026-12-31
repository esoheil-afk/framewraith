# Test list for 0.8.2

One line for each change. A check means that Sam has seen it work on a real screen. Bring the result of each one, also when it's "no".

## First

- [ ] Update from 0.8.1 with the Updates page in Framewraith Hub. No command. Then restart
- [ ] The Hub says 0.8.2, and everything you had is still there
- [ ] Print Screen works at the first press after the restart. In the automatic test only the second press saved a picture

- [ ] The message "is ready" has the Framewraith arrow, not the orange one. It shows with the update after 0.8.2

## This PC

- [ ] "This PC" on the desktop opens the new page, with six folders and your drives
- [ ] Names and free space are right. No "Windows RE tools" or other system parts
- [ ] A click on a folder or a drive opens it in Files
- [ ] Right click on a drive: Open, Rename, Properties. Eject only on a USB stick
- [ ] Properties: the ring and the numbers are right
- [ ] Clean up shows sizes, and removes only what you picked
- [ ] Eject a USB stick, wait for the message, pull it out
- [ ] Give a USB stick a new name, then look at it in Windows

## Power

- [ ] A rev counter in the taskbar, next to the icons by the clock. A click opens Auto, Cruise, Street and Track
- [ ] Pick each one. The needle moves, and the side panel says the same name
- [ ] Back on Auto: start a game, and it goes to Track by itself. Quit, and it goes back to Street
- [ ] After changing the layout on the Appearance page, there's still exactly one of it

## Looks

- [ ] Our icons on the desktop, in the taskbar and in Files: This PC, Documents, Network, Settings, Recycle Bin (empty and full), Files, Terminal, Screenshot, folders and drives
- [ ] "More apps" is on the Apps page in the Hub, and no longer a line of its own in the menu
- [ ] The moon on the welcome page is whole
- [ ] The tall monitor shows the whole car, and the wide one is full
- [ ] A new account in the virtual machine gets AM and PM. The accounts that were there keep 24-hour, also after picking another layout
- [ ] The clock on the second monitor has no seconds, the main one does
- [ ] Shadow of the Tomb Raider with both monitors on: 72 or 73 on High, nothing set by hand
- [ ] Unplug the second monitor and plug it back in: the message says Framewraith, and the taskbar and the wallpaper are right
- [ ] Press Num Lock and Caps Lock: each one says on the screen if it's on or off, and goes away by itself. Nothing shows while signing in
- [ ] About this PC: the version is under Device specifications, with when it was last checked
- [ ] Windows + Pause opens About this PC
- [ ] While taking a screenshot, no button for it shows up in the taskbar

## Drives

- [ ] After signing in, the other inside drives are open, without a password and without a warning
- [ ] The Windows drive doesn't open by itself. A click opens it, or shows that it's locked
- [ ] In Files, at the left: Windows, the other drives and the USB stick look different
- [ ] "This PC (Framewraith)" in Files opens your own files, and has no Unmount
- [ ] After Shut down in Windows with Fast Startup on: its drives open to look at, not to change
- [ ] Restart into Windows still works, and Windows doesn't want to check a drive

## Easy commands and Help

- [ ] Install PowerShell on the Apps page, then open it from the start menu. `Get-Date` answers
- [ ] `space`, `memory`, `specs` and `commands` in the terminal
- [ ] Help in the Hub: "What does this icon mean?" shows a picture on every line
- [ ] Help: "Windows commands and the ones here"

## Real life, for the first time (Sam, December 30)

- [x] Printing over Wi-Fi: the Brother HL-L2325DW shows up under Printers by itself, and a page comes out
- [ ] ONLYOFFICE from the Apps page: open a Word and an Excel file, change something, save it, open it again
- [ ] Annotate on a screenshot: an arrow, a box, numbers for steps, and something blurred

## Known limits

- The list at the left in Files and the desktop icons keep KDE's own menus, and KDE's own Properties. Changing those means changing KDE itself
- "Open in new tab" isn't in the menu: Files decides that itself, in its own settings
- Rename changes the name on the drive. Apps like Steam may need to be shown the folder again
