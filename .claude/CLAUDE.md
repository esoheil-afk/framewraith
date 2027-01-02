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

## Start here (keep this part true and under 25 lines at the end of every chat)

- **The plan to 1.0 and after is in ROADMAP.md, with Sam's yes (January 1, 10:22 PM).** 0.9.7 backup and recovery, plus the security score and Geekbench. 0.9.8 everyday use. 0.9.9 stability. Release candidate January 21 to 31. 1.0 on February 1. 1.1 is looks, 1.2 Windows apps. After 1.0 each version has one topic, and small fixes get numbers like 1.1.1
- **Public is 0.9.3. 0.9.6 is out as `test`,** his laptop and desktop have it (results in `docs/test-log.md`). He tests 0.9.6 from January 2, one test per message, from `docs/test-0.9.6.md`: first the update and a picture of the startup menu. Done: update, startup menu, cooler, an older version and a deleted file, the Games page, restart into the BIOS, both check windows, the links in Help. Next: Tomb Raider with earlier versions on (74), then what's left from 0.9.5
- **The next push that builds is 0.9.7.** Next: test Pika Backup to a USB drive, and the security score. In the code already: the Restore page with restore points and system settings (open lines in `docs/next-build.md`), ONLYOFFICE with our window buttons, the license files, the memory tool, the Geekbench card
- **The memory tool** (`libexec/switchkit/memory-watch`) runs on his desktop without a new build, after his tests with restarts. Then `report`. A leak in the desktop comes before new features
- He works weekdays, and tests at night and on weekends. Double usage ends on Sunday, January 3, 7 PM Eastern
- He looks for a tester with an Nvidia card, by January 15. The mail to Epic is for about January 12, if 0.9.6 or later is public. He sends it himself
- With the next website push: the home page's "Then: the last pieces" still has the old order, and what's in `docs/next-build.md` under "the next website push". Then a new backup for him

## Saving usage (Sam asked for it)

- One chat per version. A long chat reads itself again with every step
- Several steps in one command, short answers, tests on GitHub and not here when it can wait. One check about 45 minutes after a push, no polling. Then the Tracker, not the logs
- Old notes are in `docs/archive/`. Don't read them without a reason

## Working with Sam

- Call him Sam. Plain words, short paragraphs, no em dashes, one test per message. Say when something is a guess. He often dictates, so "frame rate" can mean Framewraith and "OSP" OBS
- **Nothing goes public without his clear yes.** He finds what's missing by using it, so ask him first what he found
- **His screenshots are private until cropped:** account names, drive names, chats on the second monitor. Nothing of that on the website or in this repo
- Editing releases, repo settings, packages and secrets: ask him. He sends mails and posts himself
- He likes the car's headlights, the sign and the AI wording as they are

## Rules that stay

- Work on `next` (images tagged `test`). `main` is the website and the public version. Never merge `next` into `main` before his yes
- Push code with `[skip ci]` while he tests, or his PCs get a new build. Also for tools and tests on `main`. Every build that a PC can get has its own `DISTRO_VERSION`. `[iso]` in the message also builds a test ISO
- A build is `test-waiting`, gets started in a virtual machine, and only then is `test`. The same for `latest`
- **An update never changes a setting that someone picked.** The website promises it
- **Updates go through the Updates page, without any command.** If that fails, the version isn't done
- **Never leave out the TPM measurements on a real PC** (`rmmod tpm`): Fortnite's anti-cheat asks for measured boot. Only in virtual machines
- Security can't cost performance: no virus scanner that's always on, no changed kernel, nothing running during a game
- `libexec/switchkit/windows` only ever reads Windows drives. The startup menu needs `connectefi pciroot` and then `sleep 3`. A change to that menu shows on the second start
- Never publish a test ISO: PCs installed from it update from `test`. Tell him the size and cost first if an ISO is over 10 GB
- A website push only changes files in `site/`. All pages share the same top bar and menu. New pages go in `NAMES` in `tools/site-search.py`, in `sitemap.xml` and in the Menu. `site/feed.xml` gets an entry with each public version. Something new that contacts a server goes on the privacy page
- With each public version, look for the old version number and file name in all of `site/`
- Never "no account", always "no online account". No contest with Windows. Claims about Windows need a source. Say how old his PC is next to the numbers
- Before he runs a command, look in the image's own files if the program is there. `powerprofilesctl` isn't, `tuned-adm` is. Conky is 1.24.2
- 72 or 73 in Shadow of the Tomb Raider on High with both monitors is normal, 74 with Resizable BAR. What moves on a monitor all the time has to be measured with it
- To see the Hub without a PC: `python3.12` with GTK 4 and Adwaita under Xvfb, with `SWITCHKIT_SHARE`, `SWITCHKIT_TOOLS`, `SWITCHKIT_SETS` and `SWITCHKIT_UPDATES` pointing at the repo
- The ISO's installer is anaconda-webui 90. Check selectors against that tag
- Framewraith Shield (`esoheil-afk/framewraith-shield`) comes after 1.0, first in a virtual machine. No AI in it
- `dl.framewraith.com` can't be reached from a session's shell


## How to publish a version

1. The test ISO passes, and the owner says yes
2. Bring `next` and `main` together, push, wait for "Build image" on `main`
3. Run "Build installer ISO" on `main` with publish on. About 1 hour 40. "Publish single ISO" then swaps the file on Cloudflare
4. Right after: `site/download.html` (version, date, size, file name, both checksums), a new VMware folder, `site/history.html`, the version numbers on the home page, README, `docs/builds.md` and `docs/test-log.md`
5. Read the live page and `dl.framewraith.com/framewraith.iso.sha256`. Add `?v=` and the version, or you may get an old copy

## Next

See ROADMAP.md.
