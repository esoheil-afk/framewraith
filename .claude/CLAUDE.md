# Notes for Claude

A custom Bazzite (bootc, Fedora, KDE Plasma 6) image. GitHub Actions builds it; there is no local build step.

- `distro.env` is the only place the distro's name lives. File paths and commands use the neutral name `switchkit`.
- `build_files/build.sh` runs in the image build. `system_files/` is copied over `/`.
- Keep `ID=bazzite` in os-release. Third-party repos and upstream scripts depend on it.
- Prefer Flatpak or a distrobox over adding RPMs. Every RPM can block a Fedora upgrade.
- The welcome page is inserted into upstream's `yafti.yml` at build time. Don't copy the whole file here.
- The ISO reuses Bazzite's live installer at a pinned commit, renamed by `installer/prepare.sh`. It also turns on their Nvidia handling, because our one image has every driver.
- `framewraith` is what people install (AMD, Intel and Nvidia drivers, based on `bazzite-nvidia-open`). `framewraith-live` is only the live session on the ISO.
- **Start with the issue "Tracker" (label `tracker`), not with logs.** `tools/tracker.py` updates it every morning and after every build: the newest ISO with its link, size, checksum and test results, failed jobs with the reason, reminders and the checklist (the owner asked for this on 2026-12-25). It runs from `main` and reads `docs/` from `next`. Dates to remember go in `docs/reminders.json` on `next`.
- **More that runs by itself since 2026-12-25:** `upstream.yml` checks every morning that Bazzite's images, the projects we use and every Flathub app still exist under the same name. It changes apps that Flathub renamed on `next`, never on `main`. It only reports a system or project that moved: check the new owner before changing a name. `rehearsal.yml` builds `main` every Sunday without saving it, two days before the real one. After a test ISO passes, the Tracker opens a test sheet (label `test-sheet`) from `docs/test-plan.md` and the checklist's finished lines: check a line there when the owner has seen it work. `docs/quality.md` says who does what. Keep it true, also the part about what isn't covered.
- **`security.yml` (since 2026-12-28) writes `site/security.html` and `docs/security-build.json` on `main` every morning,** between the "found" markers, by `tools/security.py`. So fetch before you push `main`, and merge `main` into `next` before copying `site/` anywhere: an old copy puts old results back. Its text never says "no known vulnerabilities". Kernels are compared by version with the CVE record, everything else with Fedora's security updates. A famous one gets plain words in `KNOWN`
- When a new dependency comes in (a project, an image, a website), add it to `tools/upstream.py`.
- Don't poll builds. Schedule one check about 45 minutes later.
- **Naming, settled by the owner on 2026-12-24. Never change it without asking him:** `framewraith-VERSION-MMDDYYYY.iso`, like `framewraith-0.4-12242026.iso`. No "build 04", no dashes or dots in the date. Every build a PC can get has a new version, with or without an ISO (raise `DISTRO_VERSION`). The screen says "Version 0.4 (build 12242026)". File name, screen, GitHub, website and what you tell him must all match.
- `docs/builds.md` lists every build, what worked, what didn't, and the lessons. Read it before planning a build. Every build gets a row before it's made and its result after, failed tries too (the owner asked for this).
- The project is Framewraith. Paddock OS and Umbrapex were earlier names: Paddock OS belongs to another distro, so never bring it back. The repo was renamed from `paddock-os` to `framewraith` on 2026-12-22; an old session may still need the old name for git and API calls.
- `README.md` is the short front page (since 2026-12-28, the owner's yes): keep it under about 900 words. Long parts go in `docs/more.md`. With a new version, update the picture and version in both.
- `site/` is the plain HTML website for framewraith.com. Cloudflare publishes it from `main` using `wrangler.jsonc`. Change it, push, and it updates. Never put `[skip ci]` in a commit that changes `site/`: Cloudflare skips it too. System builds already ignore that folder.
- Videos live in `site/video/`, under 25 MB each. Cloudflare's file hosting can't send a file in parts, and iPhones need that, so `site/_video.js` does it for `/video/` only (since 2026-12-29). `site/.assetsignore` keeps that file off the public site
- www.framewraith.com goes to framewraith.com by a Redirect Rule in Cloudflare that Sam made on 2026-12-28. It isn't in `wrangler.jsonc`
- After every website push, check that "Workers Builds: framewraith" says success (it was called paddock-os until 2026-12-28). On 2026-12-24 it said failure twice while the new text was live anyway, so read the live page before deciding. Cause unknown: Cloudflare's log can't be read from a session. Both times `main` and `next` were pushed together, so push `main` first and wait. The home page has version numbers in several places: the status line, the speed section, "Where it's going" and the picture captions.
- Website rules: keep the logo, the Arteon photo, the fonts and the green and red corner borders. `site/download.html` holds the version, date, size, file name and SHA-256 as plain text: update them with every published ISO. The ISO's name is written inside `site/files/framewraith-vm-*.zip`, so make a new one too (`tools/make-vmware-folder.sh`, on `next`) and update its SHA-256, which is on the page twice for each file. The two file names are in the `certutil` lines as well. `site/_headers` blocks inline styles, inline scripts and every outside host, so nothing on the site can call one. App claims in `site/apps.html` need checking before they change. The same goes for the games in `site/gaming.html` (`#games`): look the ratings up again with each public version and change the date in the text.
- **Every test ISO comes with its ready VMware folder** (`framewraith-vm-VERSION.zip`), from 0.7 on made by the ISO build. Give the owner both. It only goes on the website with a published version.
- Test ISOs: run "Build installer ISO" with publish off. They stay on GitHub as an artifact (free, 90 days) and never use the Cloudflare storage. Publish only versions the owner has tested.
- The website and README say "under development", final version planned for February 1, 2027, current version is a beta for testing only. No big download buttons until the final release. The beta page and README explain trying it in VMware Workstation Pro, which is free (the owner asked for this).
- Commits: author is the owner, `Sam <368064158+esoheil-afk@users.noreply.github.com>`, and every commit Claude helped with ends with `Assisted-by: Claude` (Fedora's convention). Never drop that line, never rewrite old history, and never claim testing that hasn't happened.
- Tone: lead with the owner and what Framewraith does. AI is disclosed calmly in README "Who makes this" and CONTRIBUTING, and nowhere claims AI did less than it did. This repo is public: never write security to-dos or private details in it.
- **The license is GPL-3.0-or-later since January 1, 2027 (Sam's yes).** Up to 0.9.6 it was Apache 2.0, and that stays available. `NOTICE` has three extra terms (credit, mark changes, no right to the name). `LICENSE` and `NOTICE` are also in `system_files/usr/share/licenses/switchkit`, change them together. Check that a new piece of someone else's code fits the GPL 3
- No AI by default, ever: no assistant, no suggestions, nothing preinstalled or running. Claude and ChatGPT stay opt-in. Check what upstream Bazzite adds.
- Run `bash tests/run.sh` before every push.
- **When the owner asks for a feature or a fix, write it in `docs/next-build.md` (the checklist) and ROADMAP.md right away,** because a chat can get lost (he asked for this on 2026-12-24). Before a build, go through every line of that checklist and tell him what's in and what isn't. The ISO job stops at any open line under a heading without "Moved to" in it, so later lists need those words (0.7.2 stopped on this). If something he was promised has to move to a later version, say so clearly at that moment.

## Start here: Sam tests 0.9, from the evening of December 30

Newer than everything below. Keep this part true at the end of every chat.

- **The plan until February 1 is in ROADMAP.md, with Sam's yes (December 31, 4:58 PM).** **0.9.4 is the Security page alone, passed (run 53074076746) and out as `test` since 9:43 PM on December 31.** The automatic check doesn't open that page. Three website fixes went online on January 1 at 12:38 AM with his yes (`7531593`): the dead link to the two-drive folder in `site/dual-boot.html`, what's next on the home page, and 0.9.3 next to Windows. With each public version, look for the old file name in all of `site/`, not only the download page. Sam tests it first: update, then Hub > Security, each of the six buttons at the top, and Open at the Kali Linux tools. His virtual machine has 0.9.4 since January 1, 10:42 AM. The Kali Linux tools installed there without an error at 10:52. The second time it opens straight away. So 0.9.4 passed in the virtual machine. His desktop has it since 11:16 AM on January 1. nmap failed there in the Kali box and has a fix in the code. tcpdump can't work there and is out. The other eight tools start. So 0.9.4 passed on his desktop too. **Fortnite runs on his desktop since 12:15 PM on January 1, in a live match.** The window for it and Epic's launcher are in the code for 0.9.5 (`fortnite`, `open-epic`). His clip (21 seconds, his yes on January 1, 2:18 PM, voices are fine with him) is on the website's gaming page since 2:26 PM (`f4466e4`). When 0.9.5 or later is public, change the lines there and in the home page's FAQ that say it takes a command. **0.9.5 passed (run 53186910793) and is out as `test` since 2:51 PM on January 1.** Its test ISO passed (run 53190637744). His desktop has 0.9.5 since about 3:15 PM: the update, the Security buttons and the Fortnite window passed. Resizable BAR is on there since January 1, 5 PM: Tomb Raider went from 72 to 74, two times. It's on the website under Shortcuts and tips. What he found is fixed in the code for 0.9.6 (`docs/next-build.md`): that window's size, OpenRGB as a normal app that keeps the lights on, never runs twice and finds newer devices. **0.9.6 was pushed on the evening of January 1 with his yes (6:03 PM), so he can test it on January 2. It passed (run 53214522734) and is out as `test` since 6:44 PM. Bringing a file back wasn't tried in the virtual machine, so he's the first. `docs/test-0.9.6.md` has his tests.** Not in it: the Installed apps page, something in place of ClamTk, copy and paste with VMware, putting system settings back. After his update to 0.9.6 he deletes `/etc/udev/rules.d/60-openrgb.rules`, which he made by hand, and then the cooler has to be found with our own list. **Epic's launcher from the Hub passed on January 1:** it installs, starts Fortnite from the desktop icon, and waits near the clock after a restart. Its bar, pictures and startup switch are in the code for 0.9.6. Next for him, whenever he likes: pick Mac style again (bar, Menu, clock, window buttons on all windows), Go back (cancel it), nmap in the Kali box. Then the ISO in VMware. Next is 0.9.6. Undo a mistake is 0.9.6, everyday use is 0.9.7 and backup is 0.9.8 (Sam's yes, January 1, 9:32 PM), because every build has its own number. He tests 0.9.6 from January 2, first the update and a picture of the startup menu. The bigger wishes are 0.9.9, with January 20 as the cutoff, then the release candidate (Sam's yes, January 1, 9:46 PM). The slow start in VMware isn't a priority for him. He finds what's missing by using it every day, so ask him first what he found
- **0.9.3 is public, all of it:** system (4:50 PM), ISO (6:53 PM) and website (7:07 PM) on December 31. His video goes online by itself on January 1 at 11:05 AM on Facebook and Instagram. Screenshots from his PC with 0.9.5 are on the website and on GitHub since January 1, and the README's banner has the new words. Only Welcome and the startup menu are still 0.7.4
- He looks for a tester with an Nvidia card. The date for that is January 15 (`docs/reminders.json`)
- **Where it stands:** 0.8.2 passed on his desktop and in his virtual machine (`docs/test-log.md`, issue #10): the update, This PC, the drives, the Power button, the wallpapers, Num Lock, the game, printing. 0.9 is in its first round on `next`, without an ISO. Public is 0.9.3 since December 31
- **The first round of 0.9 passed the check before release** (run 52874998375) and is out as `test` since 8:33 PM on December 30. The issue "Test 0.9" is open. Sam starts with the Updates page, desktop first
- **On his desktop the panel flickered** (a heat with a fraction, `panel/draw.lua`). **The second round of 0.9 has the fix, passed (run 52884994008) and is out as `test` since 9:49 PM on December 30.** Also in it: the panel back on the main monitor, `ipconfig`, Properties on the This PC icon. OpenSCAP, Lynis, PDF Reader and the ISO move to the round after it
- **He goes on on December 31:** update the desktop to 0.9.1 through the Updates page, see if the panel stays steady and complete on the main monitor, Properties on This PC once more, `ipconfig`, `memory`. Then the game. After that he wants to record a short fun video for Facebook, not before the panel is fixed. Remind him that `space` and This PC show his drive names
- **Every build that a PC can get has its own number (Sam's decision, 10:09 PM on December 30), also without an ISO.** Raise `DISTRO_VERSION` before every push to `next` that builds. 0.9 was built twice by mistake. **0.9.1 is the second round of 0.9 with its own number,** passed (run 52891799632) and out as `test` since 10:50 PM on December 30. The release candidate takes the last number before 1.0
- **Website, evening of December 30:** new home page (Framewraith OS, "Familiar desktop. Your rules.", the mission), Shortcuts and tips, new pictures with moving lights for Under the hood and Switching, History up to 0.9.1. The home page says "On my own PC: 0.9". Make it 0.9.1 when he has updated
- **"See it run" is online since December 31** with his 28 second video. The full length, with private parts blurred, is for Facebook and Instagram, and he posts it himself. A clip of a game is still to come. He built his PC in the spring of 2020
- **His rule: an update never changes a setting that someone picked.** The website promises it now. `docs/next-build.md` has what still breaks it
- **Framewraith Shield, a project of its own for after 1.0:** the website blocker, in the private repository `esoheil-afk/framewraith-shield` (attach it with add_repo). Its `docs/plan.md` says what's tested. Next is a first try in a virtual machine, never on his desktop first. No AI in the program
- His virtual machine and his desktop have 0.9.1 since the morning of December 31. The panel is steady and complete, and Tomb Raider gives 72. **0.9.2 passed (run 52984534963) and is out as `test` since 10:25 AM on December 31. His laptop and his desktop have it since 11 AM, and the panel looks right.** In it: the Updates page while the automatic update runs, processor first in the panel, 64 GB, read and write speed of the drives, plain names in `memory`, and a clear `ipconfig` (`network`). See `docs/test-0.9.md`
- **0.9.3 passed (run 53007923795) and is out as `test` since 12:50 PM on December 31. Its test ISO is run 53011734852. His desktop has it since 1:15 PM, and seven pictures of it look right. Going back to 0.9.2 and forward again passed. Tomb Raider gives 72 again. **The fresh install next to Windows passed too, on December 31. The update from 0.7.4 straight to 0.9.3 passed as well. His clear yes came at 4:19 PM. The public build is run 53040161394 on `main` (`32c2748`): the tested code plus the new `whats-new.txt`. After it, the ISO with publish on, then the website. `docs/builds.md` says how far it is.** Sam wants it as the next public beta,** and posts his video after it's out. `docs/builds.md` says if it passed. His tests first: update the desktop, a fresh install in the virtual machine next to Windows, go back one version and come back (the window frame), a game. Then his clear yes, then "How to publish a version" below. Not in it: OpenSCAP and Lynis, the PDF Reader name, the edge in the wide car wallpaper, something in place of ClamTk
- Not answered yet: which picture the "is ready" message had
- Push code with `[skip ci]` while he tests, or his PCs get a new build
- Never seen on a real screen, so look there first when he sends a picture: the drawn side panel (`panel/draw.lua`, falls back to `panel.conf`), where it goes with two monitors (the main one since 9:12 PM on December 30, Sam's choice. A switch on the Appearance page puts it on the second), the redirect of Properties (`kwin/scripts/switchkit-properties`), "Windows (C:)" in Files, the terminal
- Not settled yet: whether his 2 TB USB drive is a disk in a case (0.9 draws it as one), if Adaptive Sync is on for his main monitor (it could help with choppy scenes), and why two of the game runs on December 30 were a bit slower
- **Next: his tests of 0.9.** The list is `docs/test-0.9.md`, one test per message. First the game: compare with run 4 of December 30 (72, CPU Render 174 / 270 / 184), because the side panel is new and moves
- What was left of `docs/test-0.8.2.md` moved to 0.9: Office files, the easy commands, Help, Clean up, unplugging the second monitor
- Then the second round: OpenSCAP and Lynis, PDF Reader, an ISO and a fresh install in the virtual machine. He decides when 0.9 goes public and what word replaces beta
- He sometimes uses a second chat, like the one for the printer. Fetch before every push
- **A game with both monitors on:** 72 or 73 in Shadow of the Tomb Raider on High is what it should be. Anything that moves on a monitor all the time has to be measured with it
- The website has its search, the privacy page and Under the hood. He likes the car's headlights as they are now: leave them alone. The AI wording stays as it is too
- **Updates go through the Updates page in the Hub, without any command.** If that fails, the version isn't done
- **A website push must only change files in `site/`.** `tools/site-search.py` is outside it, so on December 30 a new page also started a build of the public 0.7.4. It was cancelled before release. Push a change to `tools/` on `main` first, by itself, with `[skip ci]`
- All pages of the website have the same top bar and menu, change them together. The Menu shows on every width since January 1 (Sam's wish), with only four links next to it. Every page has to be in the Menu
- A click on a picture opens it on the page itself since January 1 (`site/menu.js`, `.viewer`): a second click shows full size, and X, Escape, Back or a click next to it close it
- Double usage ends on January 3 at 7 PM Eastern. Save usage: several steps in one command, one check about 45 minutes after a push, no polling, short answers
- **How to talk to him:** call him Sam. Plain words, short paragraphs, no em dashes, one test per message. Say when something is a guess. He often dictates, so "frame rate" can mean Framewraith and "OSP" OBS
- Never "no account", always "no online account". No contest with Windows on the website. Say how old his PC is next to the numbers
- **His screenshots are private until cropped:** account names, drive names, chats on the second monitor. Nothing of that on the website or in this repo
- The website has `privacy.html` and `under-the-hood.html` since December 29. A new thing in the system that contacts a server goes on the privacy page too. `site/feed.xml` is written by hand: add an entry with each public version. New pages go in `NAMES` in `tools/site-search.py` and in `sitemap.xml`
- Website clips keep their sound. Test a change to `site/_video.js` or `wrangler.jsonc` with `npx wrangler dev` first
- Conky 1.24.2 is what the image has. Settings it calls old don't work anymore, and it only says so in its log: `journalctl --user -u switchkit-panel`
- `powerprofilesctl` isn't in the image, `tuned-adm` is. Look in the image's own files before giving him a command
- Later: a short message to the YouTuber with the DOOM clip, about a week into January. Sam sends it himself

## Status, evening of 2026-12-24

- **Work happens on the branch `next`** (images tagged `test`). `main` holds the live website and the published 0.7.4. To change the site, commit to `main`. Never merge `next` into `main` before the owner approves the version.
- A push to `next` builds the system image. Add `[iso]` to the head commit message to also build a test ISO and run the automatic install test (about 45 minutes in all). It is never published.
- **0.5 is the public beta since the evening of 2026-12-24.** The owner approved it. What was left out is under 0.6 in ROADMAP.md. No person has tried the new parts of 0.5 yet; the owner tests it on December 25.
- **0.6 is the small-fixes build (December 25), a test build until he approves it.** 0.7 gets the big ones, dual boot first, and is the one for his desktop. `docs/next-build.md` has both lists. He tests one thing at a time: give him one test per message.
- 0.2.1, 0.2.2 and 0.3 were test builds, all called "0.3" at the time. Results and links are in `docs/builds.md` and `docs/test-log.md`.
- 0.4 was tested on the owner's laptop on December 24 (`docs/test-log.md`). Still to do on real hardware: his desktop's second NVMe drive (Ryzen 3900X, AMD card), heat, Fortnite, one game measured.
- **0.5 is the security build (the owner decided on 2026-12-24), and it can't cost performance:** no always-on virus scanner, no changed kernel, nothing running during a game. Measure 0.4 first (startup, idle memory, frame rate in a real game), then 0.5 on the same PC. The one Update window moves to 0.7 (Sam agreed on December 25).
- The welcome window's icons come from `tools/make-welcome-art.py`. Its design came from ChatGPT; code changes are made here only.
- Never publish a test ISO file as it is: PCs installed from one update from the `test` image. Publishing means merging `next` into `main` and building there.
- Test pictures are in the `try` job's log as base64, between `PICTURES ... BEGIN` and `END`.
- Publish only after the owner says so. Tell him the ISO size and storage cost first if it goes over 10 GB. The publish code that removes the old ISO first ran for real with 0.5 and worked: about 6 minutes, and the download link is dead for part of that time. A public build takes about 2 hours in all.
- `AUTO_RELEASE` in `distro.env` stays "no" until the owner has approved an install. Then "yes" turns on the monthly ISO.
- Website changes, issues and code are fine from a Claude session. Editing releases, repo settings, packages and secrets isn't: ask the owner.
- Claims about Windows need a source and exact wording. Copilot can be uninstalled since April 2026, so don't write that it can't.
- The hardware monitor (HWiNFO-style) is worked on in a separate chat.
- **Sam's ideas, decisions and test findings go in `docs/sams-notes.md`, by date, the moment he says them** (he asked for this on December 27, so people can see what's his). The checklist still gets the work itself. Only write down what he really said
- **Design files: no names of other design tools in the notes from December 27 on** (his wish). Say "the new design". What's in there from before stays. Don't write that Claude or Sam drew them either: `docs/quality.md` says the drafts are made with AI tools, and that stays true

- The ISO's installer is anaconda-webui 90. Check selectors and class names against that tag, not its main branch.

## 0.8, since the afternoon of December 28

- **Sam said yes to building the parts of 0.8, but no ISO** until he has installed 0.7.4 on his real desktop. Never put `[iso]` in a commit before that
- A build is now pushed as `latest-waiting` or `test-waiting`, started in a virtual machine (`tests/weekly`), and only then named `latest` or `test`. On `next` first. `main` gets it together with 0.8
- His desktop will follow `latest`, like everyone's. To test 0.8 on it before it's public, it has to be switched to `test`, and back afterwards

## Next, from the evening of December 27

- Sam tested 0.7.4 in his virtual machine, with four updates through the Updates page. Everything he found is fixed. `docs/test-log.md` has it all
- **0.7.4 is the public beta since the evening of December 27,** with Sam's clear yes. Next is his test on the desktop on December 28: the public ISO in VMware, steps in `docs/next-build.md`. One test per message
- An email to a YouTuber waits in his Gmail drafts, and he sends it himself. The Gmail connector turns every web address into a Google link
- `dl.framewraith.com` can't be reached from a session's shell. The checksum is in the log of "Publish single ISO"
- Then 0.8: "Moved to 0.8" in `docs/next-build.md`. A startup menu change shows on the second start after an update, not the first

## Where things stand, late on 2026-12-25

- **The owner approved the split for 0.7 and 0.8 on the evening of December 25.** `docs/next-build.md` on `next` has both lists. 0.8 needs its own yes before it starts
- **0.7 failed the automatic test (Windows from the startup menu), 0.7.1 has the fix.** `docs/builds.md` says if its ISO passed. Next is the owner's test: Windows 11 and Framewraith on two disks in VMware, then his desktop. `docs/dual-boot.md` is the guide
- 0.6 was tested in VMware on December 25 and was never published
- **Sam updates his virtual machine to new builds (since December 26).** From scratch only when the installer changed, before a version goes public, and before February 1. He uses the snapshot "Windows only" for that. Details in `docs/next-build.md`
- **0.7.3 was built on the night of December 26 with Sam's yes.** `docs/builds.md` says if it passed. His encryption test on 0.7.2 passed first. His next steps: snapshot "Encryption on", update the virtual machine from 0.7.2, then install from the ISO in a clone of "Windows only". A push to `next` without `[skip ci]` reaches his virtual machine
- To see the Hub without a PC: `python3.12` with GTK 4 and Adwaita under Xvfb, with `SWITCHKIT_SHARE`, `SWITCHKIT_TOOLS`, `SWITCHKIT_SETS` and `SWITCHKIT_UPDATES` pointing at the repo and at made-up answers
- Give him one test per message. Log each result, and check the line on the test sheet when he has seen it work. The Tracker puts unchecked "New in" lines on the next sheet by itself
- `libexec/switchkit/windows` finds Windows, writes the menu line in `/boot/grub2/custom.cfg` and only ever reads Windows drives. The startup menu needs `connectefi pciroot` and then `sleep 3` before it can see a second drive (its cache keeps the old drive numbers for 2 seconds): many PCs and VMware only wake the one they start from
- "Tools and tests only" changes on `main` need `[skip ci]`, or PCs get a new build

Also never tested: Mac layout with real apps, `switchkit layout undo`, the Claude and ChatGPT containers, WinBoat, `setup-vms`, disk encryption, Secure Boot, real hardware, Nvidia cards and real games.

## Where Sam goes on, evening of December 26

- **0.7.2 passed the automatic test.** His virtual machine has 0.7.1. It can update to 0.7.2 from inside (the `test` image), and then the first start is still slow: the line that leaves the TPM out is written during that start. The one after it should be fast. The installer's fixes need the ISO
- One test per message, in this order: Windows, Shift + Shut down, snapshot "Both work" (ask if he already took it). Then update, start twice and time the black screen. Then Restart into Windows again: the first time Windows stood still on its logo, cause unknown
- **Evening of December 26: updating to 0.7.2 works, the black screen went from over 3 minutes to about 16 seconds in VMware, and Restart into Windows worked the second time.** The freezes on Windows' logo came from VMware's guest type (Fedora 64-bit). On Windows 11 it worked six times in a row, so leave it there
- **Never leave out the TPM measurements on a real PC** (`rmmod tpm`): Fortnite's anti-cheat asks for measured boot. From the next build on it's only for virtual machines. The code is on `next`, not in a build yet. Don't put 0.7.2 on his desktop
- Then round two: device encryption on in Windows, recovery key saved first
- **His order (December 26): dual boot and a faster start first, in small builds. No looks before that works.** The new design and the name Framewraith Hub (approved) come after, see `docs/next-build.md`

## To do soon

- Check the first automatic weekly build on Tuesday, December 29. It goes to every PC without being started first, so testing it before release is on the roadmap
- `stay-on.yml` switches the weekly build on every Friday. CodeQL is on (default setup, 0 findings on December 24)
- Plan B for updates has its own section in ROADMAP.md. It's tested in a separate project later. Don't build it into Framewraith now
- The owner wants no big additions after 1.0. It should stay stable and keep updating

## How to publish a version

1. The test ISO passes, and the owner says yes
2. Bring `next` and `main` together, push, wait for "Build image" on `main`
3. Run "Build installer ISO" on `main` with publish on. About 1 hour 40. "Publish single ISO" then swaps the file on Cloudflare
4. Right after: `site/download.html` (version, date, size, file name, both checksums), a new VMware folder, `site/history.html`, the version numbers on the home page, README, `docs/builds.md` and `docs/test-log.md`
5. Read the live page and `dl.framewraith.com/framewraith.iso.sha256`. Add `?v=` and the version, or you may get an old copy

## Next

See ROADMAP.md.
