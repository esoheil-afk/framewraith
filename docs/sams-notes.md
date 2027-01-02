# Sam's notes

Framewraith is Sam's project. These are his ideas, decisions and test findings, by date. What became of each one is in the [checklist](next-build.md), the [list of builds](builds.md) and the [test log](test-log.md).

The code is written with Claude from these notes. [Using AI](../CONTRIBUTING.md#using-ai) says how.

## January 1, 2027

- His idea: the lights of the car on the gaming page pulse, and the neon controller next to it moves too
- His idea: a light starts at one point of the sign's border, runs all the way around it and leaves it lit
- After seeing it: the sign shouldn't go dark, the light should just keep going around
- He saw joints in the light up close: one smooth line, a brighter glow, and the sign doesn't dim
- His idea: a list of the big games that run on Linux, on the gaming page. The ratings are from ProtonDB and Are We Anti-Cheat Yet, looked up on January 1, 2027. They get old, so look them up again with each public version
- He wanted graphics for that list. It has our own neon pictures, one for each group. The games' logos and covers belong to their makers, so they aren't used
- His idea: stars next to each game, and words that make it sound interesting. 5 stars is ProtonDB's Platinum, 4 is Gold. They rate how well it runs, not the game
- He looked at how Bazzite shows games, and said yes to three big tiles from his own recordings: Fortnite, Tomb Raider and DOOM. A new game he tests gets a tile there too
- He asked for the Lord of the Rings games on the list, and if Call of Duty can be asked about Linux
- His idea: the stars in the pictures above the games shine bright and dim out
- He had another AI look at the gaming page, and wanted its four ideas in: a search for your game, a note that Fortnite needs extra setup, the star explanation below his own games, and the rating in words
- His yes to the split: everyday use is 0.9.7, backup and cloud storage is 0.9.8
- His idea: a 0.9.9 for the bigger wishes, because problems with them could delay the release: the start menu like in Windows, a calmer area by the clock, a Performance page in the task manager, a security score from a tool people know, updates that say if they're security or features, and no terminal for the rest of the Hub
- **Backup and recovery has to be in 1.0.** People who come from Windows are used to System Restore and will miss it
- Things that are only about looks, like a new start menu, taskbar and task manager, can come in 1.1. What takes the most time and testing and is graphical gets pushed back
- After 1.0 the versions go 1.1, 1.2, 1.3
- Stability first: burn-in tests, benchmarks and a check for memory leaks, so nothing makes it crash
- A restore point when someone installs an app, like in Windows, but not for games. It gives people peace of mind
- Right-click on the taskbar should offer the task manager
- OneNote and other programs that only exist for Windows, later: with Wine, packed and ready to use, like ThinApp
- He wondered if the arcade looks like a casino. Maybe later: small game scenes on the screens of the cabinets
- He saw that the website had no Menu on a big window. It should match the phone, with fewer links at the top
- The new way pictures open is much better: dark, with an X. Before, it felt like going to another website
- The license becomes the GPL, his decision. He's fine with people building on it, as long as they give credit for what's already there. And there's a lot left on the roadmap, so Framewraith stays ahead
- He wants a backup of the website that he can restore from
- Ideas for after 1.0: a website that reads less like a beta, reviews with stars from real people, a feedback page, a shop with stickers and mugs
- The code stays public. He'd like people to help with Framewraith instead of making their own copy, and he thinks it's unfair if someone charges money for one
- He took 20 new pictures on his own PC for the website
- The window buttons in ONLYOFFICE don't look like ours
- He'd like the real icons on the Streaming page
- GitHub gets the same screenshots as the website. Clicking a picture on the website went to a white page, and he asked if that could be better
- His idea: show the internet speed on the website, over Wi-Fi and on Cruise on purpose, to show what a PC gets with standard settings
- The BIOS photo and how to turn on Resizable BAR go on the website, under Shortcuts and tips, so people can find it with the search
- Track stayed on for a while after he closed the game
- A button in the Hub that restarts into the BIOS, under Tweaks or Repair
- The Epic download should have its own window or bar, like on Windows, and not a terminal
- Epic's and Fortnite's pictures on the Games page, if we may use them, and a switch to start Epic with the PC
- He asked for the Fortnite check and its settings in a window, so nobody has to run commands
- Later on the website: a picture of Epic's launcher on Framewraith, and the box that installs Fortnite
- Epic can hear about Framewraith through the launcher's own feedback button
- He found Scorpion's Rebar in a video by zackshutt, and asks if it can give more frames here. Idea: write about it on the website, say it isn't tested, and ask people with an Nvidia card to try it
- He may buy an Nvidia card himself later
- He likes the version number in the startup menu
- The lights should go on when OpenRGB is closed, like a service
- Screens on water coolers: pictures, temperatures and other numbers, like the makers' own programs for Windows
- He found that the Fortnite window can't be resized, and that RGB lights says Install when it's installed
- He likes the moving dots while rpm-ostree works, and would like them somewhere in Framewraith
- He wants the Epic Games Launcher in the Hub, on the Games page
- He picked "Menu" for the start button of the Mac layout, and said yes to building 0.9.5
- He noticed that the startup menu shows version numbers on the laptop and none on the desktop
- The buttons at the top of the Security page scroll away when you click one. He asked for something better
- Framewraith is meant to run on real PCs. How fast it is in VMware Workstation isn't something to spend much time on
- **10:22 PM: yes to the new order** (backup first, looks after 1.0, one topic per version after that)
- The security score has to be in before 1.0, and the benchmark app in 0.9.7. The results go on the website, to show what a PC that's almost 7 years old still does
- Framewraith Shield moves to after 1.0
- He tests at night and on weekends, and is slower on workdays
- The website is fine now, no big changes for a while. Maybe someone else does it later, so the builds get the time

## December 31, 2026

- He brought a new design for the website blocker, with the name Framewraith Shield on it, and a list of other names to pick from. He picked Framewraith Shield and made the repository
- Later, Framewraith Shield should also help against scams: warn when a site is a scam, and with mails like "you owe PayPal $500, please call us". Not right away, the system itself comes first
- It should come with Framewraith, and also run on other systems: Ubuntu, Debian, Mint, Kodachi. Later a download on the website
- The side panel is fixed on his desktop with 0.9.1. The processor's gauge should be the first one
- He found that a double-click on an Excel or PowerPoint file opens ChatGPT
- The buttons to minimize and maximize a window should look more like in Windows
- `ipconfig` works on his desktop. Now it should look better too, like `memory` does
- The side panel should show how fast the drive reads and writes, like it does for the network. "Disk activity" with a percent looked wrong to him
- He picked a new picture for the Updates page on the website, because it shows apps with updates too
- After the update of his virtual machine on December 31, the desktop is bigger than VMware's screen: the right side and the bottom are cut off
- The block lists of Framewraith Shield can't depend on an account that gets suspended, if it ever goes prime time
- His design for that: the lists stay on Cloudflare and never on GitHub. The app gets them from there and checks the SHA-256
- A PDF file should have an icon that says PDF, so you can tell it apart, a bit like Acrobat's but our own
- The first video is filmed with a real camera, from his own point of view with the monitor in it, and not recorded with OBS. It should look real and not generated
- He filmed it: the power button, the startup and the desktop. The full length is for Facebook. The short cut of 28 seconds can go on the website
- 0.7.4 is too old now for people to test. 0.9.3 should be the next one to download, and his video goes online after that
- People should get both code editors to choose from: Visual Studio Code and VSCodium
- The question when you go back a version should have the Framewraith logo, not a purple question mark
- The power mode could go to Track by itself when an install starts
- The terminal on the ISO should greet people as Framewraith, not as Bazzite
- The Updates page shouldn't name ChatGPT under What's new. It doesn't sound like a system that doesn't run on AI
- He didn't see the start menu in the Mac layout. It's the small logo in the top left corner, and it doesn't look like a button
- The website should tell people who have 0.7.4 what this one update is like
- **His yes to publish 0.9.3 as the new public version, at 4:19 PM**
- The plan until February 1 goes in the roadmap. He uses Framewraith himself for all of January, to find what makes it friendlier
- He looks for someone with an Nvidia card and a spare drive. If there's nobody by the middle of January, he puts one in his own PC. A final release without that test doesn't feel right to him
- **Security should have its own place in the Hub:** antivirus, VPN, the Kali tools and everything else that's about security. In 0.9.4
- Framewraith Shield could maybe come with 1.0, as another layer of security
- Get Framewraith on the websites that list Linux systems, and to Epic for Fortnite
- 0.9.3 is the best version so far
- A safeguard for people who don't know Linux: if they break a file by accident, they can go back by themselves, without asking anyone. Like the snapshots in Linux Mint, or Time Machine
- A page about backup and recovery on the website, after it's built: how people protect their files, and what the limits are. Every system has limits. That it was thought about and built in is what counts
- The Hub should have links to the pages with information on the website: known vulnerabilities, shortcuts and tips, and the others like that. Only those
- Two ways to back up, side by side: an external drive, which is cheap and keeps you in control, and Proton Drive for people who want one more copy of important files, or who are used to OneDrive. Cloud isn't what we recommend first, but people can choose it
- Cloud storage as a section of its own in the Hub, with a few to choose from, so people who are used to OneDrive or iCloud aren't lost. Nothing gets installed by itself: "giving the option is always a good thing"
- Split the big list: undo a mistake first, then backup and cloud storage. Both have to be in place
- Prices next to each other on the website: OneDrive's free and first paid step, and the other clouds. People who give up a Microsoft subscription save money. Framewraith has no license, no activation key and no subscription, and the website should say how much people can save
- The benchmark should stay on his older video card. An underdog with an honest frame rate is more realistic for people than a very expensive new card with a huge number
- In the evening he said yes to building the Security page, and to sending it out to his own PCs
- The slow start in VMware doesn't worry him. He thinks it's his old virtual machine: updated since 0.7.3, many snapshots, and Hyper-V. He doesn't expect other people to have that many snapshots

## December 30, 2026

- Our own app that blocks websites on the PC, built into Framewraith. The idea came from an ad about a Pi-hole project. After 1.0, in its own repository. No AI in it, a regular program like GlassWire, because Framewraith has no AI on the computer
- A page with videos that shows the whole thing in the real world: his desktop starting up, filmed with a camera, signing in, and then the system itself, recorded with OBS. He films and edits, the short clips go on the website
- His desktop: he bought the parts one by one, from January 25 to March 20, 2020, so it was built around the end of March 2020
- A new picture for the Switching page, with headlights that dim in and out
- **An update never changes a setting that someone picked.** What's off stays off, what's on stays on. It should be one of the key features
- The website doesn't have to say "Leave Windows". Something like Framewraith OS, a new kind of system that reminds you of Windows but isn't Windows. It should be clearer what it is
- A mission on the website: why he made it. For people who are tired of turning things off and finding them on again after an update
- Now is the time to change the words, before the final version
- He asked why the second build of 0.9 isn't called 0.9.1. He thought every change gets its own number
- His decision after that: every build gets its own number, starting with 0.9.1. The release candidate takes whatever number comes last
- Under the hood on the website needs a new picture. It still has the old one of the home page, without any movement. It should come from the engine bay of his Arteon, but show a computer, because not everyone connects with a car
- A page on the website with shortcuts, tips and tricks. Its picture is his idea: tiles like the one-tap apps in a car app, but in our own look
- History and the other pages on the website should say where we are now, with 0.9
- A short, fun video for Facebook, after the side panel is fixed. He doesn't want to rush it
- He tried `ipconfig` in the terminal and it "did not work": he got a tip, not his addresses
- He asked why This PC has "Open With" in its right-click menu
- He found that the new side panel flickers on his desktop. When it's complete, "it looks really good". He decided to put it back on the main screen and forget the second one for now
- The print window shouldn't say "Okular". It needs a name people understand. He said yes to "PDF Reader"
- He looked for double-sided printing in the printer's Properties window and found no setting for it there. It's in the print window itself, under Options, and he found it

## December 29, 2026

- Never write "no account". There is one, on your own PC. Say "no online account": nothing on someone else's web server
- YouTube from the Hub should feel like an app: its own window and icon, no address bar and no tabs, like on Windows
- The terminal is called Terminal in the start menu, and its window should say only Terminal too
- A screenshot should land on the clipboard, so he can paste it directly
- The clock shows holidays, with the USA as the default
- He likes Snagit, and wants to see if there's a better screenshot program than the one we have
- Upgrades on his desktop should be tested through Framewraith Hub
- The dark area for the side panel is far too wide on his wide monitor
- The startup menu shows two versions of Framewraith, never more
- Print Screen should let you drag a box around the part you want, like Windows 11
- The screenshot window should stay on the second monitor when he puts it there
- Num Lock should always be on. He uses the number pad a lot
- Show on the website what's really tested, so nobody installs it and is disappointed
- He likes the draft of the wide wallpaper. The side panel should be more see-through, so it blends into it
- He saw that the panel isn't see-through at all on his PC. From the three previews he picked the first
- A YouTube channel for Framewraith comes next. For now there's the website
- No comparison with Windows on the website. The point is to show that it runs games, not to make a contest out of it. A comparison can come later
- Two games in videos, maybe one of them a racing game. People could send in a video from their own PC
- An older card like his RX 580 may be the best test there is. It shows people with older hardware what to expect, more than a $1,000 card does
- Ideas for 0.8.2 or 0.9: cloud backup apps like Proton's, Canva, ready links in the browser, PowerShell, easy commands of our own with a list of them, and a cheat sheet that puts Windows and Linux commands side by side. The point of the whole system is to make things simple
- His goal: narrow the gap and get as close to Windows as possible
- `space` should show free space so that someone from Windows understands it, and then name the Linux command, so people learn by seeing both
- Older versions of a file, like Time Machine on a Mac
- A search with a magnifying glass on the website
- Let GitHub do as much as possible by itself, and look at how other systems do it
- The update to 0.8.1 goes through the Updates page, with no command. That's the rule for the next version
- Everything should run on GitHub by itself, also without Claude one day, and update the website too
- Updates should say if they're security or features, and what's in them, so people can decide
- Screen modes with one click: vivid, movie, gaming and easy on the eyes. Other systems don't have that
- Theme packs, like cyberpunk, icons included
- After 1.0 the ISO comes out by itself. He gets an email, tests it on his desktop and says if something is wrong
- Windows drives ask for a password when he opens them, and the warning about them says Bazzite
- All drives should be there after signing in, without a password for each. Windows drives get their own icon
- A help page that explains what the icons mean
- A new chat for every version
- An app like GlassWire, to see what each program does on the network
- GIMP and Blender in the Hub, for people who want them. Nothing preinstalled
- The app like GlassWire goes in 0.9
- DaVinci Resolve in the Hub too, for 0.9, if it's free and runs on Linux
- After a whole day on Framewraith on his desktop: the browser and everything else feel much faster to him than in Windows, and day and night compared to the virtual machine. His impression, not measured
- The Hub should have many useful apps, so that people from Windows see how much they can do. Not random ones
- A lot of people only do email and documents, or buy a Chromebook. Framewraith can be for them too, and the website should say so
- After 1.0: Framewraith Light for entry-level PCs, chosen in the installer. A version for Chromebooks too, on another base if Bazzite doesn't fit. He has two to test on. No Raspberry Pi. And one that runs from a USB stick, like Kali
- The name "bot" on GitHub can scare people off. A name that says what it does is better
- A Family page in the Hub, in place of Google Family Link: mainly screen time, and blocking adult and other bad sites for kids
- A separate project for later: a small Linux box that filters bad sites for the whole home, free and on GitHub
- A taskbar on the second monitor too, just like Windows
- After a screenshot no window should open in front of everything. Drag a box, it's captured, and the editor only opens when he clicks. That's how his Snagit is set up
- This PC and Properties move up to 0.8.2, with everything that fits together. OpenRGB waits for 0.9
- The power icon by the clock should always be there. Performance starts with the game, not with Steam, and goes back when the game is closed. After 4 hours without anyone at the PC, low power
- He wants the code looked at from outside: by tools, and best by people who make other systems, like Bazzite, Fedora, Debian or Ubuntu
- He doesn't hide behind the code: the idea and the decisions are his, and AI did most of the writing
- Explain on the website how Linux is different from Windows for people who don't know it: no registry, and uninstalling without a cleanup program
- The headlights on the home page: the small one never goes fully dark. Done, and he wants to leave it like that
- He brought a list of ideas for the website that he had worked on with ChatGPT, about privacy first: "remember when you just picked a name for your PC". What makes sense goes in, what leaves the plan stays out
- The parts about uninstalling and the registry on the website stay
- KDE's icons should become Framewraith ones, wherever people see them
- A side panel for each choice on the Appearance page, and a better look for Network in it
- "More apps" belongs under Apps in the Hub
- The terminal window should look better, and PowerShell should come with 0.8.2
- The power setting belongs in the taskbar, with names that gamers and car people get, in place of High performance, Balanced and Eco
- Icons that people who come from a Mac can relate to, but not copies of Apple's
- His plan for December 30: test 0.8.1 all day, with the code of 0.8.2 written and waiting. Nothing of it is built or published before his tests are done
- The orange arrow in the message about a finished update should look like Framewraith
- While a game runs, the taskbar on the second monitor could go away by itself
- The message about a new monitor should look like Framewraith, not "KDED"
- Geekbench among the apps, to measure a PC
- Linux needs a benchmark that's new and simple. A speed test in the Hub, after 1.0
- People should see whether Num Lock is on
- AM and PM for new installs in the US, after 24-hour for everyone since December 24
- 0.8.2, then everything new goes to 0.9, and 0.9 becomes the public version. Another word than beta for it
- Wants to do on Framewraith what he does on Windows: print to his Brother over Wi-Fi, Office files, screenshots like in Snagit
- Write the code of 0.9 while 0.8.2 is being built, and build it only when 0.8.2 is good
- No fresh install on his desktop for 0.9. The virtual machine is enough, as long as the installer stays the same
- The Security page should show a score from a third party, a tool that people know and that isn't ours
- Properties on the This PC icon should open our window, not KDE's. When I said KDE can't swap it: "can you put a redirect?"
- With two monitors, the side panel belongs on the second one, so you can see it while a game covers the first
- Saw that the privacy page had no picture on his phone, only black sky. He brought three and picked the locked car door with the northern lights in the window
- FidelityFX CAS made Shadow of the Tomb Raider look sharper and richer at the same frame rate. He wants that to be on
- He found the power slider in the corner by the clock
- Screenshots: the mouse should draw the box every time, like in Snagit
- Take the word Dolphin out of the file manager, and show the free space of the drive there
- The side panel gets the logo, and shows the power setting
- A small app that switches between balanced and performance, without a console
- The PC should switch to the performance power setting when Steam starts, and stay on balanced in normal use
- An idea, not a plan: Framewraith on a PS5. He saw a video of Windows 11 on one, and thinks Linux would be faster and without the bloatware

## December 28

- First 0.7.4 in VMware on his AMD desktop. Then he backs the desktop up and installs Framewraith on its second drive, on the real hardware
- For the next build: antivirus under Protection on the side panel, with a warning when it isn't up to date, and a shield for it by the clock, like Windows has
- A build of its own later, to make the whole system customizable: themes, icons, wallpapers, icon size, pinning apps
- The car on the wallpaper is only for out of the box. He doesn't want it to always be that
- Different side panels to pick from. People can add and remove parts, hide the name, and show their gamer tag, even with a glow
- Icons in groups on the desktop, like Stardock Fences, which he uses on Windows 11
- The website needs a way back to the home page that people can see
- A Security page that looks official, like the big ones have: how Framewraith handles security, what it gets from Fedora and Bazzite, known vulnerabilities and that the build has the fix, links to NIST. GitHub looks for the serious ones by itself (8.5 or 9 and up) and updates the website. A fix should reach PCs within about 30 days
- 0.8 should already have a lot of what 1.0 gets. 0.9 is the release candidate, like Microsoft, VMware and NetApp do it. 1.0 goes public on February 1
- Heavy work that needs the most testing goes in 0.8, looks and the easier things in 0.9. Smaller builds in between are fine. Don't do too much at once, so it stays right
- Combine his tests where possible, because he's the only tester and each one takes long
- The history page shows what got better in each build, not only the problems
- The website shows how many builds and how much testing it took, so people can see it isn't something random
- For February 1: say plainly that few people have tested it, and suggest a virtual machine or an older PC before the main one
- The next test with Windows has BitLocker on before Framewraith is installed, because many PCs with Windows 11 Pro come that way
- Properties and the right-click menus should look more like Windows. For 0.9. The new design has a This PC page, drive properties and short menus
- Framewraith goes on the drive he calls V: on his desktop. He moves his files off it first
- The roadmap on GitHub should be up to date
- His pictures of Rufus go on the website, also the question about DD Image mode
- A copy app like TeraCopy, as something people can install. For 0.9
- 0.8 can be built now, but no ISO yet. First he installs 0.7.4 on his real desktop, then 0.8 gets finished, and he updates the desktop to it
- Look at why the 0.2 install went from an hour and a half to minutes, and find more of that: a faster install, a faster start, faster every day. And more security
- The website gets a new look, a little like Kodachi's but not a copy. He saw the preview of the home page and liked it, so it went live the same day
- The heat in the side panel should say what it belongs to, like CPU in parentheses. For 0.8
- The installer shouldn't say "Currently installed: Windows" on drives without Windows. It should say that nothing was found there. For 0.8
- About the page that lists the drives: "This is like bulletproof. You cannot mess this up"
- The website needs a section for installing on a real PC, with his pictures from the desktop
- The side panel should show the processor's MHz too. It said 0% on his desktop and didn't move, which doesn't look right
- After the first start on the desktop: "It's really fast. Too fast, to be honest"
- Build 0.8 now, and update his desktop to it (evening of December 28)
- This PC goes on top of the desktop icons, and the wallpaper's logo a bit lower, because a big monitor cuts it off
- The graphics card should be the one in the PC, not a list
- He updates his desktop to 0.8 and doesn't install it again. A second PC with two Xeon processors can be wiped for tests
- The website should have its own pages for gaming, for work and for power users, with some movement in them, and a clip of a game running on his desktop
- GitHub gets its icon at the top of the website, not the word
- Every page gets one picture that moves, and GitHub shows what the website shows
- On the Work page the LED bar itself should pulse, from bright green to dim and back, with the light going across the car. No glow next to it. When it lights up, it should be much brighter
- On the Power page, dots travel along the lines between the continents, like data, and made-up IP addresses pop up every few seconds
- On the Security page the LED bar pulses red: green when it's dim, bright red when it lights up
- On the download page the northern lights should move across the page
- Cloudflare's Web Analytics script is off for the website since December 28, with his yes. Cloudflare still counts visits on its own servers, without a script
- On his iPhone he couldn't tap "On the home page" in the website's menu, and asked what it was. It was only a heading
- Credit for Bazzite goes at the bottom of a help page. The page itself shouldn't send people away
- The car on the home page goes from color to black and white and back, while a light runs back and forth through its LED strips, like in Knight Rider. He saw a version with a green tint first, and asked for this one instead
- What Bazzite's docs say about NTFS and dual boot belongs on our website too, for people who come from Windows
- Compare the install time with Windows. Maybe not on the website
- After his first evening on his own desktop: "everything right now yields success". Small things are left to sort out
- He wants to see frame rates in real games, and a real gamer to test it
- When 0.8 is the public beta, the website and GitHub get everything that's new in it
- Installing an app should never open a console, also not from the search. It can go in 0.9, and so can whatever he finds from here on while 0.8 is being built
- Dual boot on his real desktop: "This is major. It's working as expected"
- OpenRGB found the lights on his mainboard, memory, keyboard and mouse, and that's a big deal: many people keep Armoury Crate just for that. But setting it up feels very advanced
- He misses one-click presets: rainbow, static, pulsing, random colors and holiday themes. On Windows he has ASUS's Christmas lights on, and it can make a light show from a few words. Maybe an add-on, a change to OpenRGB or our own app. Not now, for later
- Fan control for ASUS mainboards would be useful. Overclocking matters less
- For the first game: he only had Call of Duty on Windows. It should be a known game that runs on both systems

## December 27, 2026

Decisions:

- 0.7.4 gets the whole new design and goes public. The rest of the 0.7.3 test comes first
- The Hub should look as close to Windows as possible, so people who switch know where things are
- New pictures of what stands out go on the website, so people can see how far it has come since 0.2
- A clean install every second version. In between, the virtual machine updates itself like everyone else's PC
- His own desktop waits until more is polished
- No streaming logo without permission. Our own picture until then, and he asks the services himself
- framewraith.com stays the main address. www only forwards to it

Ideas:

- A page "About this PC" like the one in Windows 11, which also opens as its own app
- Automatic updates, pause and update history on the Updates page, like Windows Update
- The real icon of each service on the Streaming page
- Network and Recycle Bin on the desktop from the start
- The dual boot guide on the website, with Shift + Shut down as a step in it
- Something that moves on the black startup screen, like dots
- The startup menu with the logo goes in 0.7.4, and the sign-in screen gets the same green and red corners
- YouTube, Disney and the others as web apps from Chrome or Brave, in place of unofficial apps
- Pictures for the website of how to start the ISO in VMware next to Windows
- The installer opens beside the side panel, so people can watch speed and heat while it installs
- The website says why to check the download (SHA-256) before installing. On the download page the same day, with the shorter `certutil` line he prefers

Found while testing 0.7.3:

- Restart into Windows works with encryption on: no freeze, no recovery key
- The new startup text shows after updating
- The first install with Secure Boot on works, in 7 minutes
- After Restart now in the installer, nothing happens on the screen for about half a minute
- The blue Secure Boot screen came up, he enrolled it, and the desktop started. Windows isn't in the startup menu on that first start
- Rufus for the USB stick on the website
- The welcome page comes up when you sign in to Framewraith, not only the first time
- The Hub sat too low after signing in, in a small window
- The Hub didn't resize right
- The processor's speed belongs on About this PC
- Konsole should be called Terminal, "this way people know what that is"
- Another icon for Bazaar, and uBlock Origin's own icon on the Browsers page
- He likes that Updates shows what's new before you click, because Windows doesn't always tell you
- For the next build: show how long an update took when it's done
- The screen should say Restarting, and the startup menu went away too fast
- Speed gets its own round in the next version or two
- Idea: a percentage next to the bar on the logo screen, from 0 to 100
- 0.7.4 stays the beta for a while, and he asks some people to try it
- The welcome page was on the home page twice. It stays in one place, with the Hub
- The VMware folder with two drives goes on the website, with simpler steps: unzip it, double-click the VMX file, and go on from there
- Say clearly that VMware Workstation is free now. Many people used VirtualBox because VMware needed a license key
- VirtualBox gets a mention as another choice, without a file and marked as not tested
- After the final version: a step-down Framewraith that runs on older PCs, or another distro built from what's in this one
- The website should say what happens with BitLocker off and on: off, Windows just starts. On, people save their key before they start and keep it handy
- His pictures from today go on the website as steps: "Our audience are not so much computer savvy. They're the people that been using Windows for years"
- The Your PC page came without the color pictures from the design
- Every row on the Streaming page had the same play sign

## December 26, 2026

Decisions:

- Dual boot and a faster start first, looks after that
- The window that welcomes people is called Framewraith Hub from now on
- One virtual machine per build, named after the build
- Windows' encryption has to be tested before dual boot goes public, because many people have it on

Ideas:

- The black startup screen talks like a movie computer: "Systems coming online"
- Faster start as a switch on the Tweaks page
- Updates should look first, say which version is there, and then ask. And say when they finished
- The installer window can be moved and minimized, and gets a Cancel button
- A VMware folder with two drives, ready for Windows and Framewraith
- Windows apps in their own windows next to Linux apps
- Drivers, Bluetooth and printers that work without looking for anything
- Framewraith from the Rescue USB, for PCs that can't be saved

Found while testing:

- The startup screen stood still for 3 to 5 minutes with a TPM in the PC. Fixed in 0.7.2: about 16 seconds in the same virtual machine
- Restart into Windows looked frozen before it restarted
- A Windows update that restarts lands in Framewraith in the middle of it

## December 25, 2026

Decisions:

- 0.7 is dual boot and fixes, 0.8 the larger pieces
- Test the new version, not the one it replaces

Ideas:

- A side panel with round gauges, like a car's instrument cluster
- A Performance page in the task manager, like the one in Windows 11. The Overview page stays as it is
- A main page for Settings in the style of Windows 11
- Right click on an app with the words Windows uses
- Every weekly system gets started and checked before PCs get it
- A picture of the task manager on the website

## December 24, 2026

Decisions:

- How builds are named: `framewraith-VERSION-MMDDYYYY.iso`. File, screen, GitHub and website always match
- Security can't cost performance: no virus scanner that always runs, no changed kernel, nothing running during a game
- Every build gets a row in the list, failed ones too
- Trying it in VMware Workstation is explained for everyone, because it's free
