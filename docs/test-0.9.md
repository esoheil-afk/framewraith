# Test list for 0.9 and 0.9.1

One line for each change. A check means that Sam has seen it work on a real screen. Bring the result of each one, also when it's "no".

## First

- [ ] Update from 0.8.2 with the Updates page. The page says Downloading and Putting it together at the right time
- [ ] Shadow of the Tomb Raider with both monitors on: 72 or 73 on High, with the new side panel

## The side panel

- [ ] All gaming: two gauges that move, heat in C and F, and every bar matches its number
- [ ] Light and Work look like the design. Switch between them on the Start page
- [ ] Words are easy to read on the wallpaper, also on the bright part
- [ ] Firefox shows up once in "Using the most"
- [ ] During a game, the power mode says Track
- [ ] In the virtual machine: no sensors, and it says so instead of showing 0

- [ ] It's on the main monitor, also after a restart. "Show it on the second monitor" on the Appearance page moves it there, and back
- [ ] It stays complete and doesn't flicker
- [ ] It looks right on an upright monitor

## Found on 0.8.2

- [ ] The message "is ready" has the Framewraith arrow, not the yellow one
- [ ] After the update, Your PC doesn't say that 0.9 is available
- [ ] Files calls the Windows drive "Windows (C:)", at the left and in the title
- [ ] Properties on the This PC icon opens the window with the ring. KDE's own window doesn't flash. Expected "no" in the first round: it failed in the automatic test, and the fix is in the second round
- [x] "This PC" is still at the left in Files. It was missing in the automatic test
- [ ] The right-click menu of This PC has Open. A double-click shows that it's opening
- [ ] Public, Templates and Desktop in Files have green folders with a sign
- [x] The 2 TB USB drive has the picture of a drive, not of a stick

## The terminal

- [x] A new window: two lines, then Home and an arrow. No user name, no PC name
- [ ] `space` looks like the design, `spcae` gets a tip, `ipconfig` shows the addresses
- [ ] Two tabs next to each other, and PowerShell with the same colors

## The Mac layout

- [ ] Pick it on the Appearance page: rounded icons on the desktop and in the dock
- [ ] Back to Windows 11: the icons from before are back

## With the ISO

- [ ] A fresh install in the virtual machine, next to Windows

## Moved here from 0.8.2

- [ ] ONLYOFFICE from the Apps page: open a Word and an Excel file, change something, save it, open it again
- [ ] `space`, `memory`, `specs` and `commands` in the terminal. PowerShell from the Apps page
- [ ] Help in the Hub: "What does this icon mean?" and "Windows commands and the ones here"
- [ ] Clean up shows sizes, and removes only what you picked
- [ ] Unplug the second monitor and plug it back in: the message says Framewraith, and the taskbar and the wallpaper are right
- [ ] Annotate on a screenshot: an arrow, a box, numbers for steps, and something blurred

## Found in the virtual machine, December 31

- [ ] After the update, VMware shows a 1024x768 part of a bigger desktop: the taskbar and the right side are cut off. Cause unknown. Nothing of ours that sets the screen size changed after 0.8. It fixed itself within two minutes after sign-in, before Sam had to do anything as far as he said. If it comes back, look at how long it takes
- [x] The update to 0.9.1 through the Updates page works. The panel says 0.9.1 and shows every card
- [ ] The small text of Steam in the taskbar stayed on the screen for more than two minutes, also after the Hub was closed. Maybe only because the mouse left VMware while it was over the icon. It was gone a few minutes later. See if it happens on the desktop too
- [x] The panel with the two gauges and the car wallpaper, both picked by Sam after the update: complete, nothing cut off. "It looks great." The graphics gauge says "No reading" in a virtual machine, as it should

## Found on the desktop, December 31

- [ ] **The Updates page went back to "0.9.1 is available" after Sam clicked Update now, more than once, and the apps he updated came back too.** The PC had been asleep. The button was gray with no progress bar in his first picture (9:17), and at 9:21 it was green again with no reason given. Cause not known yet
  - Seen in the code: our update waits for the automatic one (`After=uupd.service`), and the page doesn't say that it's waiting. A sleep is likely to make the automatic one start late (a guess)
  - Seen in the code: when the system says "No upgrade available", we write "none", and the page falls back to its old answer, "is available". The log isn't shown under Show details either
  - Seen in the code: a failure disappears from the page as soon as it looks again
  - Whatever the cause is, the page has to say what's happening: "waiting for the automatic update", and look again by itself when an update is over
