# Notes for Claude

A custom Bazzite (bootc, Fedora, KDE Plasma 6) image. GitHub Actions builds it; there is no local build step.

- `distro.env` is the only place the distro's name lives. File paths and commands use the neutral name `switchkit`.
- `build_files/build.sh` runs in the image build. `system_files/` is copied over `/`.
- Keep `ID=bazzite` in os-release. Third-party repos and upstream scripts depend on it.
- Prefer Flatpak or a distrobox over adding RPMs. Every RPM can block a Fedora upgrade.
- The welcome page is inserted into upstream's `yafti.yml` at build time. Don't copy the whole file here.
- Run `bash tests/run.sh` before every push.

## Not verified yet

- Full image build, ISO build, install, boot, update and rollback
- `kglobalshortcutsrc` and `kde-mimeapps.list` defaults on a fresh account
- `switchkit layout undo` (needs a systemd user session)
- Global menu in the Mac layout with real apps
- The Claude and ChatGPT containers, WinBoat with Podman, `setup-vms`

## Next

1. Green image build, then ISO, then a VMware boot test
2. Own wallpaper, logo, boot splash and login screen
3. Signed images (cosign), before anyone else installs it
4. A live ISO like Bazzite's, so people can try it without installing
5. Windows 11 VM wizard, and importing files and bookmarks from a Windows partition
