# Test list for 0.9 and 0.9.1

One line for each change. A check means that Sam has seen it work on a real screen. Bring the result of each one, also when it's "no".

## First

- [x] Update from 0.8.2 with the Updates page. The page says Downloading and Putting it together at the right time
- [x] Shadow of the Tomb Raider with both monitors on: 72 or 73 on High, with the new side panel. 72 on 0.9.1

## The side panel

- [ ] All gaming: two gauges that move, heat in C and F, and every bar matches its number
- [ ] Light and Work look like the design. Switch between them on the Start page
- [ ] Words are easy to read on the wallpaper, also on the bright part
- [ ] Firefox shows up once in "Using the most"
- [ ] During a game, the power mode says Track
- [ ] In the virtual machine: no sensors, and it says so instead of showing 0

- [ ] It's on the main monitor, also after a restart. "Show it on the second monitor" on the Appearance page moves it there, and back
- [x] It stays complete and doesn't flicker (0.9.1, desktop)
- [ ] It looks right on an upright monitor

## Found on 0.8.2

- [ ] The message "is ready" has the Framewraith arrow, not the yellow one
- [x] After the update, Your PC doesn't say that 0.9 is available. 0.9.3 says it's up to date
- [ ] Files calls the Windows drive "Windows (C:)", at the left and in the title
- [x] (0.9.1, desktop: "it comes up right away") Properties on the This PC icon opens the window with the ring. KDE's own window doesn't flash. Expected "no" in the first round: it failed in the automatic test, and the fix is in the second round
- [x] "This PC" is still at the left in Files. It was missing in the automatic test
- [ ] The right-click menu of This PC has Open. A double-click shows that it's opening
- [ ] Public, Templates and Desktop in Files have green folders with a sign
- [x] The 2 TB USB drive has the picture of a drive, not of a stick

## The terminal

- [x] A new window: two lines, then Home and an arrow. No user name, no PC name
- [x] `ipconfig` shows the addresses (0.9.1, desktop: "it works great"), and `space` looks like the design (0.9)
- [ ] `spcae` gets a tip
- [ ] Two tabs next to each other, and PowerShell with the same colors

## The Mac layout

- [ ] Pick it on the Appearance page: rounded icons on the desktop and in the dock
- [ ] Back to Windows 11: the icons from before are back

## With the ISO

- [ ] A fresh install in the virtual machine, next to Windows

## Moved here from 0.8.2

- [x] ONLYOFFICE from the Apps page opens, with a new empty document, in the dark look (0.9.1, desktop, December 31)
- [x] ONLYOFFICE shows a Word, an Excel and a PowerPoint file right, with pictures, table, chart and notes. The PDF opens in Okular, with its contents at the left (0.9.1, desktop, December 31)
- [x] A Word file changed in ONLYOFFICE, saved with Ctrl + S, closed and opened again: the change is there and the rest looks the same (0.9.1, desktop, December 31)
- [ ] The same files after a change: save, close, open again
- [ ] **A double-click on an Excel or PowerPoint file opened ChatGPT** (Sam). The app says it can open them, and nothing of ours said who goes first. In the code for 0.9.3: office files go to ONLYOFFICE, or LibreOffice if that's the one that's there, and PDF files to the PDF app. What someone picks by hand still counts first. The apps in a box, ChatGPT and Claude, keep only their own links when they're installed. His own settings only have ChatGPT's sign-in link, so the fix should be enough there too
- [ ] **No app can make itself the default** (found by the way): `xdg-mime` needs a program called `qtpaths`, and Fedora with only Qt 6 doesn't have it. That also hits "make this my browser". A small one of our own is in the code for 0.9.3, only when the real one is missing. Test: `xdg-mime default` in the terminal, and the question a new browser asks. On his desktop the office files were set another way on December 31: Word and PowerPoint open in ONLYOFFICE now
- [x] **A PDF looks like a PDF** (Sam's idea, for 0.9.3): a red sheet that says PDF, next to the green, orange and blue office files. Files showed the first page instead, now it shows the icon. Files > Configure > Previews turns the pages on again. Test: `test-pdf.pdf` in large icons and in the list. Seen on 0.9.3, desktop, December 31
- The empty white previews of the Word and PowerPoint file came from the test files themselves, not from us. Fixed in the files
- [ ] **Window buttons like people know them from Windows** (Sam): a line, a square and an X instead of two arrows and an X. **For 0.9.3. Sam said yes to the picture on December 31**
  - KDE's own look (Breeze) can't change its signs. Its theme engine Aurorae is in the image already: a window frame of our own with our own drawings. Only the default changes, whoever picked another frame keeps it. The Mac layout keeps its own
  - Apps that draw their own title bar (our Hub, probably ONLYOFFICE) take the signs from the icon theme: replace them there while building, like our folders
  - Drawn and tried in KDE's window manager (version 5.27, the one that was at hand): the buttons, the red Close, the two squares, maximized. `tools/make-window-frame.py` makes it. In the code for 0.9.3 it's on for the two Windows layouts, also for PCs that have Framewraith already, and our Hub has the same signs. A copy of the frame goes in the person's own folder, or going back to an older version would leave windows without a title bar. **Test that too: go back one version, look at the windows, and come back**. Seen on 0.9.3 on the desktop: a line, a square and an X in Files, the Hub, This PC and the Claude app. Clean up has our own bar, without the yellow W
  - Look at: shadow, round corners, resizing at the edges, maximized windows, sharpness at 125 and 150%, a game in fullscreen
- [ ] ONLYOFFICE has a tab "AI Tools", seen in Sam's picture. Its makers put it in since version 10, switched on. It does nothing until someone adds an AI service with their own key. Our rule is no AI by default, so: say it on the card, and see if the app can come with the tab off when it's installed from our Apps page. By hand: Plugins, Background plugins, AI Tools
- [x] `memory` in the terminal (0.9.1, desktop: "works too, and looks great"). For 0.9.2 it says 64 GB instead of 62.7, uses the plain names of the side panel, and adds up programs of the same app
- [x] `ipconfig` in a clear layout, for 0.9.2 (Sam: "see if the networking can look even better"). It says if the internet works, then the connection in use with its name, address, subnet mask, router and DNS server. Cards that aren't connected get one line each. `ipconfig /all` shows more. Also as `network`. Tested with made-up cards, not on a real PC yet. Seen on 0.9.2, desktop, December 31
- [x] `specs` and `commands` in the terminal (0.9.1, desktop: "great"). The headings of `commands` stood beside their columns, fixed for 0.9.2
- [ ] PowerShell from the Apps page
- [ ] Help in the Hub: "What does this icon mean?" and "Windows commands and the ones here". The page itself looks good to him (0.9.2). The two windows behind "Show me" weren't in his picture yet
- [x] Clean up shows sizes, and removes only what you picked (0.9.2, desktop, December 31: 561 MB gone, then "nothing to clean up")
  - Seen on 0.9.2: it opens, with a size and nothing picked. The small window had KDE's bar with a strange yellow W instead of ours. All our small windows get our own bar in the code for 0.9.3. Look at Clean up, Rename this PC and Uninstall
- [x] Unplug the second monitor: the wallpaper was cut off at first and then fixed itself, with the full image (0.9.1, desktop, December 31). Sam: "I call that a fix"
- [ ] The same test, what he didn't mention: the taskbar, the side panel, and whether the message says Framewraith
- [x] Drawing on a screenshot: arrows, boxes, text and a blurred word (0.9.1, desktop, December 31). Sam: "this is exactly what I do with Snagit". The numbers for steps weren't in his pictures
- [ ] The box starts as a solid red block that hides what's under it (KDE's own start value). In the code for 0.9.3 it's a red line. Look at it on a PC where nobody picked a color yet, like a fresh install

## Found in the virtual machine, December 31

- [ ] After the update, VMware shows a 1024x768 part of a bigger desktop: the taskbar and the right side are cut off. Cause unknown. Nothing of ours that sets the screen size changed after 0.8. It fixed itself within two minutes after sign-in, before Sam had to do anything as far as he said. If it comes back, look at how long it takes
- [x] The update to 0.9.1 through the Updates page works. The panel says 0.9.1 and shows every card
- [ ] The small text of Steam in the taskbar stayed on the screen for more than two minutes, also after the Hub was closed. Maybe only because the mouse left VMware while it was over the icon. It was gone a few minutes later. See if it happens on the desktop too
- [x] The panel with the two gauges and the car wallpaper, both picked by Sam after the update: complete, nothing cut off. "It looks great." The graphics gauge says "No reading" in a virtual machine, as it should

## Found on the desktop, December 31

- [x] The update to 0.9.1 arrived. The automatic update got it at 9:18 AM, while Sam was clicking. It took 2 minutes and 22 seconds, with the apps
- [ ] **The Updates page went back to "0.9.1 is available" after he clicked Update now, more than once, and the apps came back too.** The cause is known from his PC's log: after the sleep the automatic update was already at work. Our own waited for it, found "No upgrade available" three times, and the page showed its old answer
  - Fixed in the code for 0.9.2, not in a build yet: the page says "Your PC is already updating by itself", without buttons. When that's over it looks again and says "Restart to start using 0.9.1". Tried with the same order of events: the old page fails, the new one is right
  - To test: open Updates right after the PC wakes up
- [x] **The side panel no longer flickers.** 0.9.1 on Sam's desktop at 9:25 AM: "the side bar is fixed". Complete, on the main monitor, with both heats
- [ ] The processor's gauge comes first, before graphics (Sam). Changed in the code for 0.9.2: processor, then graphics. Under it: processor speed, memory, graphics memory
- [ ] The panel said "of 63 GB" where About this PC says 64. Changed in the code for 0.9.2, both say 64
- [ ] **Read and write speed of the drives in the side panel** (Sam's idea). "Disk activity" with a percent was easy to take for how full the drive is. In the code for 0.9.2: a card "Drives" with read, write, a small line for each and the free space. Tried with a real panel and a pretend drive. No extra program and no extra cost to speak of: the panel read the same system file before
- [x] The panel on 0.9.2: processor first, 64 GB, the Drives card with read and write, the new order (desktop, December 31). "Looking great. Much better"
- [x] "Using the most" called the Hub `python3`, and About this PC showed the PC's name with the router's ending behind it. Both seen in Sam's pictures of 0.9.2, both fixed in the code for 0.9.3. Test: open the Hub and look at both. The name is right on 0.9.3. The Hub in "Using the most" not seen yet
- [ ] Seen in the pictures of the check on 0.9.3: a PC that has a newer version than the one that's out is offered the older one as "available". Only happens to our test machine before a release, and maybe after a version was taken back. Say "You have a newer one" there
- [ ] The car wallpaper on his wide monitor: to the right of the car, the added part of the city has a visible edge, like a pasted strip. Paint it better
- [ ] ClamTk, the virus scanner's window, isn't maintained anymore, says Flathub on his PC. Find out what else there is, and what we do with it on our pages
