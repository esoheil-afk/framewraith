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
- The project is Framewraith. Paddock OS and Umbrapex were earlier names: Paddock OS belongs to another distro, so never bring it back. The repo was renamed from `paddock-os` to `framewraith` on 2026-12-22; an old session may still need the old name for git and API calls.
- `site/` is the plain HTML website for framewraith.com. Cloudflare publishes it from `main` using `wrangler.jsonc`. Change it, push, and it updates. Never put `[skip ci]` in a commit that changes `site/`: Cloudflare skips it too. System builds already ignore that folder.
- Website rules: keep the logo, the Arteon photo, the fonts and the green and red corner borders. `site/download.html` holds the version, date, size, file name and SHA-256 as plain text: update them with every published ISO. The ISO's name is written inside `site/files/framewraith-vm-*.zip`, so make a new one too (`tools/make-vmware-folder.sh`, on `next`) and update its SHA-256, which is on the page twice for each file. `site/_headers` blocks inline styles, inline scripts and every outside host, so nothing on the site can call one. App claims in `site/apps.html` need checking before they change.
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
- 0.3 test build 2 (Actions run 51439528886, commit d0ef99b) passed the automatic test. The owner is installing it in VMware now. Copying the 13 GB system took about 5 minutes, against 45 in 0.2. Total time, first start and his findings are still to come.
- After that build, on `next` but in no ISO yet: dark installer bar, Copilot and "no account" slides, Welcome window icon, Fedora's install counter and Firefox reports off. None of it has been seen running.
- Still to write: "Before the next test ISO" in ROADMAP.md. Collect the owner's findings first, then one build with everything.
- Test pictures are in the `try` job's log as base64, between `PICTURES ... BEGIN` and `END`.
- Publish only after the owner says so. Tell him the ISO size and storage cost first if it goes over 10 GB. The publish code that removes the old ISO first hasn't run for real yet, so watch it.
- `AUTO_RELEASE` in `distro.env` stays "no" until the owner has approved an install. Then "yes" turns on the monthly ISO.
- Website changes, issues and code are fine from a Claude session. Editing releases, repo settings, packages and secrets isn't: ask the owner.
- Claims about Windows need a source and exact wording. Copilot can be uninstalled since April 2026, so don't write that it can't.
- The hardware monitor (HWiNFO-style) is worked on in a separate chat.

## Not verified yet

- 0.3 on the owner's laptop: total install time, first start, Welcome window, every button in it
- The installer's own pages in the automatic test, which skips them
- Update and rollback
- `kglobalshortcutsrc` and `kde-mimeapps.list` defaults on a fresh account
- `switchkit layout undo` (needs a systemd user session)
- Global menu in the Mac layout with real apps
- The Claude and ChatGPT containers, WinBoat with Podman, `setup-vms`
- Real hardware, Nvidia cards and real games

## Next

See ROADMAP.md.
