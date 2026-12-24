# Notes for Claude

A custom Bazzite (bootc, Fedora, KDE Plasma 6) image. GitHub Actions builds it; there is no local build step.

- `distro.env` is the only place the distro's name lives. File paths and commands use the neutral name `switchkit`.
- `build_files/build.sh` runs in the image build. `system_files/` is copied over `/`.
- Keep `ID=bazzite` in os-release. Third-party repos and upstream scripts depend on it.
- Prefer Flatpak or a distrobox over adding RPMs. Every RPM can block a Fedora upgrade.
- The welcome page is inserted into upstream's `yafti.yml` at build time. Don't copy the whole file here.
- The ISO reuses Bazzite's live installer at a pinned commit, renamed by `installer/prepare.sh`. It also turns on their Nvidia handling, because our one image has every driver.
- `framewraith` is what people install (AMD, Intel and Nvidia drivers, based on `bazzite-nvidia-open`). `framewraith-live` is only the live session on the ISO.
- Don't poll builds. Schedule one check about 45 minutes later.
- `docs/builds.md` lists every build, what worked, what didn't, and the lessons. Read it before planning a build. Every build gets a row before it's made and its result after, failed tries too (the owner asked for this).
- Raise `TEST_BUILD` in `distro.env` before every `[iso]` commit. Builds 3 and 4 had the same file name and the owner couldn't tell them apart. Use that number when you talk about a build.
- The project is Framewraith. Paddock OS and Umbrapex were earlier names: Paddock OS belongs to another distro, so never bring it back. The repo was renamed from `paddock-os` to `framewraith` on 2026-12-22; an old session may still need the old name for git and API calls.
- `site/` is the plain HTML website for framewraith.com. Cloudflare publishes it from `main` using `wrangler.jsonc`. Change it, push, and it updates. Never put `[skip ci]` in a commit that changes `site/`: Cloudflare skips it too. System builds already ignore that folder.
- Test ISOs: run "Build installer ISO" with publish off. They stay on GitHub as an artifact (free, 90 days) and never use the Cloudflare storage. Publish only versions the owner has tested.
- The website and README say "under development", final version planned for February 1, 2027, current version is a beta for testing only. No big download buttons until the final release. The beta page and README explain trying it in VMware Workstation Pro, which is free (the owner asked for this).
- Commits: author is the owner, `Sam <368064158+esoheil-afk@users.noreply.github.com>`, and every commit Claude helped with ends with `Assisted-by: Claude` (Fedora's convention). Never drop that line, never rewrite old history, and never claim testing that hasn't happened.
- Tone: lead with the owner and what Framewraith does. AI is disclosed calmly in README "Who makes this" and CONTRIBUTING, and nowhere claims AI did less than it did. This repo is public: never write security to-dos or private details in it.
- No AI by default, ever: no assistant, no suggestions, nothing preinstalled or running. Claude and ChatGPT stay opt-in. Check what upstream Bazzite adds.
- Run `bash tests/run.sh` before every push.

## Status, evening of 2026-12-23

- **Work on 0.3 happens on the branch `next`** (images tagged `test`). `main` holds the live website and the published 0.2. To change the site, commit to `main`. Never merge `next` into `main` before the owner approves 0.3.
- A push to `next` builds the system image. Add `[iso]` to the head commit message to also build a test ISO and run the automatic install test (about 40 minutes in all). It is never published.
- The download is still 0.2. The owner tested it in VMware: works, but installs in about 1 hour 30.
- 0.3 test build 2 (Actions run 51439528886, commit d0ef99b) passed the automatic test. The owner installed it in VMware in about 12 minutes, against 1 hour 30 for 0.2, and accepts that. First start: 1 min 56 s from Linux starting, no extra restart. He likes it and wants to publish 0.3.
- After that build, on `next` but in no ISO yet: dark installer bar, Copilot and "no account" slides, Welcome window icon, Fedora's install counter and Firefox reports off. None of it has been seen running.
- Test build 3 (`[iso]`, evening of December 23) holds everything under "Before the next test ISO" plus his findings. It passed the automatic test (run 51507338785, commit 6f3abd5). Next: the owner tests it in VMware, then installs it on his desktop's second NVMe drive (Ryzen 3900X, AMD card) and tries Fortnite with `ujust check-anticheat`. Later commits on `next` are in no build yet.
- Test build 3 was tested by the owner in VMware on December 24: installs in about 7 minutes, starts in 27 seconds. Findings in `docs/test-log.md`.
- Test build 4 (`[iso]`, December 24) adds the clock fix, the new Welcome window, "How will you use this PC?" (`switchkit use`), new wallpapers and panel, privacy switch and shield, Lockdown and Pika Backup. Next: the owner tests it in VMware, also updates his build 3 machine to it and goes back, then the desktop's second drive.
- The welcome window's icons come from `tools/make-welcome-art.py`. Its design came from ChatGPT; code changes are made here only.
- Never publish a test ISO file as it is: PCs installed from one update from the `test` image. Publishing means merging `next` into `main` and building there.
- Test pictures are in the `try` job's log as base64, between `PICTURES ... BEGIN` and `END`.
- Publish only after the owner says so. Tell him the ISO size and storage cost first if it goes over 10 GB. The publish code that removes the old ISO first hasn't run for real yet, so watch it.
- `AUTO_RELEASE` in `distro.env` stays "no" until the owner has approved an install. Then "yes" turns on the monthly ISO.
- Website changes, issues and code are fine from a Claude session. Editing releases, repo settings, packages and secrets isn't: ask the owner.
- Claims about Windows need a source and exact wording. Copilot can be uninstalled since April 2026, so don't write that it can't.
- The hardware monitor (HWiNFO-style) is worked on in a separate chat.

- The ISO's installer is anaconda-webui 90. Check selectors and class names against that tag, not its main branch.

## Not verified yet

- 0.3 on the owner's laptop: first start, Welcome window, every button in it
- The installer's own pages in the automatic test, which skips them
- Update and rollback
- `kglobalshortcutsrc` and `kde-mimeapps.list` defaults on a fresh account
- `switchkit layout undo` (needs a systemd user session)
- Global menu in the Mac layout with real apps
- The Claude and ChatGPT containers, WinBoat with Podman, `setup-vms`
- Real hardware, Nvidia cards and real games

## Next

See ROADMAP.md.
