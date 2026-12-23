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
- Test ISOs: run "Build installer ISO" with publish off. They stay on GitHub as an artifact (free, 90 days) and never use the Cloudflare storage. Publish only versions the owner has tested.
- The website and README say "under development", final version planned for February 1, 2027, current version is a beta for testing only. No big download buttons until the final release. The beta page and README explain trying it in VMware Workstation Pro, which is free (the owner asked for this).
- Commits: author is the owner, `Sam <368064158+esoheil-afk@users.noreply.github.com>`, and every commit Claude helped with ends with `Assisted-by: Claude` (Fedora's convention). Never drop that line, never rewrite old history, and never claim testing that hasn't happened.
- Tone: lead with the owner and what Framewraith does. AI is disclosed calmly in README "Who makes this" and CONTRIBUTING, and nowhere claims AI did less than it did. This repo is public: never write security to-dos or private details in it.
- No AI by default, ever: no assistant, no suggestions, nothing preinstalled or running. Claude and ChatGPT stay opt-in. Check what upstream Bazzite adds.
- Run `bash tests/run.sh` before every push.

## Status, end of 2026-12-22

- 0.2 beta (2026.12.23) is online as one ISO at dl.framewraith.com/framewraith.iso. Nobody has booted it yet.
- Next: the owner tests it in VMware Workstation on 2026-12-23. Fix what breaks first.
- If it passes: build 0.3 from ROADMAP.md, make a test ISO with publish off, let the owner test it, then publish. Publishing replaces the ISO on Cloudflare by itself. The code that removes the old one first hasn't run for real yet, so watch the first time.
- `AUTO_RELEASE` in `distro.env` stays "no" until the owner has approved an install. Then "yes" turns on the monthly ISO.
- Wanted from the owner: specs of his AMD desktop.
- Website changes, issues and code are fine from a Claude session. Editing releases, repo settings and secrets isn't: ask the owner.

## Not verified yet

- Install, boot, update and rollback
- `kglobalshortcutsrc` and `kde-mimeapps.list` defaults on a fresh account
- `switchkit layout undo` (needs a systemd user session)
- Global menu in the Mac layout with real apps
- The Claude and ChatGPT containers, WinBoat with Podman, `setup-vms`

## Next

See ROADMAP.md.
