#!/usr/bin/env bash
# Runs inside the image build. Everything we add on top of Bazzite starts here.
set -xeuo pipefail

# shellcheck source=/dev/null
source /ctx/distro.env

# --- Virtualization, installed out of the box ------------------------------
# Packages the base already has are skipped by dnf.
dnf5 install -y \
    libvirt \
    libvirt-daemon-kvm \
    qemu-kvm \
    virt-manager \
    virt-viewer \
    edk2-ovmf \
    swtpm \
    swtpm-tools \
    virtiofsd \
    podman-compose \
    freerdp \
    openssh-clients \
    inxi \
    conky \
    wl-clipboard \
    rsms-inter-fonts \
    xclip \
    open-vm-tools-desktop \
    qemu-guest-agent \
    spice-vdagent \
    lm_sensors \
    smartmontools \
    plasma-disks

# Puts "Bazzite Portal Actions" in the start menu's search, and opens Bazzite's
# own window from there. Our Welcome window has the same tools.
if rpm -q krunner-yafti > /dev/null; then dnf5 remove -y krunner-yafti; fi

# Socket activation: libvirt uses no resources until someone opens a VM.
systemctl enable libvirtd.socket

# Tools for running inside VMware or KVM come along on every PC, but only start
# when the system finds itself in a virtual machine.
systemctl enable vmtoolsd.service
systemctl cat vmtoolsd.service | grep ConditionVirtualization=vmware

# Nothing reports in. Fedora counts its installs once a week, without names. It
# is harmless, but "we don't collect anything" should be true without a footnote.
for unit in rpm-ostree-countme.timer rpm-ostree-countme.service; do
    if systemctl cat "$unit" > /dev/null 2>&1; then systemctl mask "$unit"; fi
done
sed -i 's/^countme=1/countme=0/' /etc/yum.repos.d/*.repo

# --- Our files -------------------------------------------------------------
# Our easy commands may never cover up a real one.
# Without qtpaths, no app can become the default for a file or for links.
if ! command -v qtpaths > /dev/null; then ln -s /usr/libexec/switchkit/qtpaths /usr/bin/qtpaths; fi
for easy in space memory specs network commands; do
    if command -v "$easy"; then echo "There's a real command called $easy now. Ours needs another name." >&2; exit 1; fi
done
cp -a /ctx/system_files/. /
# Our window is called after the distro.
sed -i "s/@DISTRO@/$DISTRO_NAME/g" /usr/share/applications/{switchkit-welcome,io.github.switchkit.Welcome}.desktop /etc/xdg/autostart/switchkit-welcome.desktop
chmod 0755 /usr/bin/how /usr/bin/space /usr/bin/switchkit /usr/bin/switchkit-pc /usr/bin/switchkit-info /usr/bin/switchkit-welcome /usr/bin/switchkit-open-exe /usr/libexec/switchkit/*

# Lets people find our wallpapers in the wallpaper settings too.
# The two with the car come in three shapes, so nothing is cut off on a wide or tall monitor.
for w in gaming work; do
    package="/usr/share/wallpapers/switchkit-$w"
    mkdir -p "$package/contents/images"
    ln -s "/usr/share/switchkit/art/wallpaper-$w.jpg" "$package/contents/images/3840x2160.jpg"
    ln -s "/usr/share/switchkit/art/wallpaper-$w-wide.jpg" "$package/contents/images/5120x2160.jpg"
    ln -s "/usr/share/switchkit/art/wallpaper-$w-tall.jpg" "$package/contents/images/2160x3840.jpg"
    jq -n --arg id "switchkit-$w" --arg name "$DISTRO_NAME ${w^}" \
        '{KPlugin: {Id: $id, Name: $name, Authors: [{Name: "Sam"}]}}' > "$package/metadata.json"
done
for w in light map arcade; do
    ln -s "/usr/share/switchkit/art/wallpaper-$w.jpg" "/usr/share/wallpapers/$DISTRO_NAME-$w.jpg"
done

# The privacy shield, and plain words when a password is needed.
systemctl --global enable switchkit-privacy-icon.path switchkit-firewall-icon.service switchkit-update-done.path switchkit-desk.service switchkit-versions.timer switchkit-trash.path switchkit-trash.service
systemctl enable switchkit-numlock.service
chmod 0440 /etc/sudoers.d/60-switchkit
visudo -c
python3 -c 'from gi.repository import Gio, GLib'

# The firewall is on in Fedora, but its desktop zone leaves every port from 1025
# up open to the network. Ours doesn't.
while read -r service; do
    test -f "/usr/lib/firewalld/services/$service.xml"
done < <(grep -oP '(?<=<service name=")[^"]+' /usr/lib/firewalld/zones/switchkit.xml)
sed -i --follow-symlinks 's/^DefaultZone=.*/DefaultZone=switchkit/' /etc/firewalld/firewalld.conf
grep -qx DefaultZone=switchkit /etc/firewalld/firewalld.conf
systemctl is-enabled firewalld.service
# Going back to an older version has to stick. See the file in uupd.service.d.
systemctl cat uupd.service | grep '^ExecStart=/usr/bin/uupd' > /dev/null
command -v skopeo
fc-list : family | grep -w Inter > /dev/null   # the Hub's letters

# Windows on the same PC. Our own service puts it in the startup menu, and leaves it
# out when its drive is locked. Fedora's finder doesn't know about that, so it skips
# Windows from now on. It still finds other Linux systems.
finder=/etc/grub.d/30_os-prober
[[ "$(grep -c 'os-prober | tr' "$finder")" == 1 ]] || { echo "The finder for other systems looks different. Upstream changed." >&2; exit 1; }
sed -i "s,os-prober | tr,os-prober | grep -vi /EFI/Microsoft/ | tr," "$finder"
bash -n "$finder"
systemctl enable switchkit-windows.service switchkit-update-history.service

# The index of help pages is made in the background, see the file in its .service.d.
# That only works for a service with one command.
index=fedora-atomic-desktop-mandb-update.service
systemctl cat "$index"
[[ "$(systemctl cat "$index" | grep -c '^ExecStart=')" == 1 ]] || { echo "$index looks different. Upstream changed." >&2; exit 1; }
systemd-analyze verify "$index"
# What starts by itself, to see what most people never need.
systemctl list-unit-files --state=enabled --no-pager --no-legend | awk '{print $1}' | paste -sd ' '
systemctl --global list-unit-files --state=enabled --no-pager --no-legend | awk '{print $1}' | paste -sd ' '
ls /etc/xdg/autostart

# ujust commands
JUSTFILE=/usr/share/ublue-os/justfile
JUST_IMPORT='import "/usr/share/ublue-os/just/70-switchkit.just"'
grep -qxF "$JUST_IMPORT" "$JUSTFILE" || echo "$JUST_IMPORT" >> "$JUSTFILE"

# New accounts start on the Windows-style layout. Plasma builds the first
# desktop from this template.
cp /usr/share/switchkit/layouts/windows.js \
    /usr/share/plasma/layout-templates/org.kde.plasma.desktop.defaultPanel/contents/layout.js

# The first desktop also gets our wallpaper. Kept out of the layout files so that
# switching styles later never replaces a wallpaper someone picked.
WALLPAPER=/usr/share/switchkit/art/wallpaper-light.jpg
cat >> /usr/share/plasma/layout-templates/org.kde.plasma.desktop.defaultPanel/contents/layout.js <<JS

desktops().forEach(function (d) {
    d.wallpaperPlugin = "org.kde.image"
    d.currentConfigGroup = ["Wallpaper", "org.kde.image", "General"]
    d.writeConfig("Image", "file://$WALLPAPER")
    // Icons go down the left side, like in Windows.
    d.currentConfigGroup = ["General"]
    d.writeConfig("arrangement", 1)
    // By date, the oldest first. switchkit-welcome gives our icons dates in Sam's order, and
    // new files come after them. Moving an icon by hand turns the sorting off.
    d.writeConfig("sortMode", 2)
})
JS
kwriteconfig6 --file /etc/xdg/kscreenlockerrc --group Greeter --group Wallpaper \
    --group org.kde.image --group General --key Image "file://$WALLPAPER"
# The login screen. Bazzite points it at this shared default picture.
login=/usr/lib/plasmalogin/defaults.conf
grep -q /usr/share/backgrounds/default.jxl "$login"
sed -i "s#/usr/share/backgrounds/default.jxl#/usr/share/switchkit/art/wallpaper-login.jpg#" "$login"
kwriteconfig6 --file /etc/xdg/kscreenlockerrc --group Greeter --group Wallpaper \
    --group org.kde.image --group General --key PreviewImage "file://$WALLPAPER"
kwriteconfig6 --file /etc/xdg/kdeglobals --group General --key AccentColor 47,227,155

# Put our "coming from Windows or Mac" page first in the welcome portal.
python3 /ctx/build_files/patch-portal.py \
    /usr/share/yafti/yafti.yml /usr/share/switchkit/portal/switching.yml "$DISTRO_NAME"

# Our own welcome window opens at login and shows Bazzite's tools too, so their
# separate window leaves the start menu. Bazzite's announcements are about
# Bazzite, so they don't pop up.
rm -f /etc/xdg/autostart/bazzite-announcement.desktop /etc/skel/.config/autostart/bazzite-portal.desktop
python3 -c 'import gi; gi.require_version("Gtk", "4.0"); gi.require_version("Adw", "1")'
{ grep -rlZ "Bazzite Portal" /usr/share/applications || true; } |
    xargs -0r sed -i -e "s/Bazzite Portal/All Tools/g" -e '/^NoDisplay=/d' -e '/^\[Desktop Entry\]/a NoDisplay=true'

# Once the welcome window is closed, people look for it on the desktop. These sit
# on the desktop itself: inside a folder, KDE asks whether to launch an icon or
# open it as text.
install -D -m 0755 /usr/share/applications/switchkit-welcome.desktop /etc/skel/Desktop/Welcome.desktop
install -m 0755 /usr/share/applications/switchkit-apps.desktop "/etc/skel/Desktop/Get your Windows apps.desktop"
# Our Updates window does the same job, and two update icons are confusing.
{ grep -rlZ '^Name=System Update' /usr/share/applications || true; } |
    xargs -0r sed -i -e '/^NoDisplay=/d' -e '/^\[Desktop Entry\]/a NoDisplay=true'
# The window behind it says "Updates" too, with an icon that looks like one.
updater=/usr/share/applications/io.github.rfrench3.bazzite-updater.desktop
sed -i -e 's/^Name=.*/Name=Updates/' -e 's/^Icon=.*/Icon=switchkit-update/' "$updater"
for key in systemUpdateCommand systemRollbackCommand enabled; do
    grep -q "^$key=" /usr/share/bazzite-updater/config.ini || { echo "The updater's settings changed: $key" >&2; exit 1; }
done
test -x /usr/libexec/uupd-update
# Says what it is, next to GNOME Boxes and WinBoat.
grep -q '^Name=Virtual Machine Manager$' /usr/share/applications/virt-manager.desktop
sed -i 's/^Name=Virtual Machine Manager$/Name=Virtual Machine Manager (KVM)/' /usr/share/applications/virt-manager.desktop

# One Help: ours. KDE's own book is about KDE, and most of it isn't installed.
{ grep -rlZ '^Exec=khelpcenter' /usr/share/applications || true; } |
    xargs -0r sed -i -e '/^NoDisplay=/d' -e '/^\[Desktop Entry\]/a NoDisplay=true'
# The Power button also says when Num Lock or Caps Lock changes. That needs this part of KDE.
test -e /usr/lib64/qt6/qml/org/kde/plasma/private/keyboardindicator/qmldir
# The side panel is drawn. Without this part of conky, people would get the plain one with text.
conky -v | grep -i 'cairo' || { echo "This conky can't draw. The panel would fall back to text." >&2; exit 1; }
# The rounded icons of the Mac layout, and KDE's program that switches between icon themes.
sed -i "s/@DISTRO@/$DISTRO_NAME/" /usr/share/icons/switchkit-mac/index.theme
gtk-update-icon-cache --force /usr/share/icons/switchkit-mac
command -v /usr/libexec/plasma-changeicons kreadconfig6
# Messages like "Display Detected" came from "KDED", KDE's helper in the background.
kded=/usr/share/applications/org.kde.kded6.desktop
[[ "$(grep -cx -e 'Name=KDED' -e 'Icon=.*' "$kded")" == 2 ]] || { echo "KDE's helper changed its name upstream." >&2; exit 1; }
sed -i -e '/^Name\[/d' -e "s/^Name=KDED$/Name=$DISTRO_NAME/" -e 's/^Icon=.*/Icon=\/usr\/share\/switchkit\/art\/logo-f.svg/' "$kded"
# "Files" says what it does. The name in its title bar comes from names.py below.
files=/usr/share/applications/org.kde.dolphin.desktop
grep -q '^Name=Dolphin$' "$files"
sed -i -e '/^Name\[/d' -e 's/^Name=Dolphin$/Name=Files/' "$files"
# "Terminal", like in Windows. Searching for Konsole still finds it. Only the first
# part of the file: the rest are its actions.
konsole=/usr/share/applications/org.kde.konsole.desktop
grep -q '^Name=Konsole$' "$konsole"
sed -i -e '1,/^\[Desktop Action/{/^Name\[/d;/^GenericName/d;/^Keywords/d;s/^Name=Konsole$/Name=Terminal\nGenericName=Command line\nKeywords=konsole;terminal;shell;prompt;command;cmd;powershell;/}' "$konsole"
[[ "$(grep -c '^Name=Terminal$' "$konsole")" == 1 && "$(grep -c '^Keywords=' "$konsole")" == 1 ]]
desktop-file-validate "$konsole" || true
# Its look: colors, letters and margins of our own. Someone who picked a profile keeps it.
sed -i "s/@DISTRO@/$DISTRO_NAME/g" /usr/share/konsole/switchkit.{profile,colorscheme}
fc-list ':family=DejaVu Sans Mono' | grep . > /dev/null || sed -i 's/^Font=DejaVu Sans Mono/Font=Noto Sans Mono/' /usr/share/konsole/switchkit.profile
kwriteconfig6 --file /etc/xdg/konsolerc --group "Desktop Entry" --key DefaultProfile switchkit.profile
bash -n /etc/profile.d/zz-switchkit-terminal.sh
# The name in their title bars: "Home - Files" and "Terminal". KDE looks the name up in its
# translations, so two tiny ones from English to English do it, without changing a program.
# The session asks for them, see switchkit-names.sh.
python3 /ctx/build_files/names.py /usr/share/locale/en_US@switchkit/LC_MESSAGES
# Screenshots: Print and Windows + Shift + S capture an area without opening a window.
# Spectacle itself stays in the start menu, with its other keys.
shot=/usr/share/applications/org.kde.spectacle.desktop
grep -qx 'X-KDE-Shortcuts=Print,Meta+Shift+S' "$shot" || { echo "Spectacle's keys changed upstream." >&2; exit 1; }
sed -i '/^X-KDE-Shortcuts=Print,Meta+Shift+S$/d' "$shot"
ln -s ../applications/switchkit-screenshot.desktop /usr/share/kglobalaccel/switchkit-screenshot.desktop
for option in new-instance background region release-capture copy-image output; do
    QT_QPA_PLATFORM=offscreen spectacle --help 2> /dev/null | grep -e "--$option" > /dev/null || { echo "Spectacle has no --$option anymore." >&2; exit 1; }
done
# When someone opens Spectacle itself: copied right away, and no old box on the next one.
kwriteconfig6 --file /etc/xdg/spectaclerc --group General --key clipboardGroup PostScreenshotCopyImage
kwriteconfig6 --file /etc/xdg/spectaclerc --group General --key useReleaseToCapture true
kwriteconfig6 --file /etc/xdg/spectaclerc --group General --key rememberSelectionRect Never
# A box drawn on a screenshot is a red line around something. KDE's starts as a solid red
# block, which hides what's under it. Colors someone picked themselves stay.
kwriteconfig6 --file /etc/xdg/spectaclerc --group Annotations --key rectangleFillColor 0,0,0,0
kwriteconfig6 --file /etc/xdg/spectaclerc --group Annotations --key rectangleStrokeColor 255,0,0,255
kwriteconfig6 --file /etc/xdg/spectaclerc --group Annotations --key rectangleStrokeWidth 4
# The holidays in the clock, and the program that keeps the power settings.
find /usr/lib64/qt6/plugins/plasmacalendarplugins -name 'holidaysevents*' | grep .
# What the Power button in the taskbar is made of.
test -d /usr/lib64/qt6/qml/org/kde/plasma/plasma5support
systemctl cat tuned-ppd.service > /dev/null
# Bazzite's message about Windows drives says "Unsupported filesystem", as if something
# were broken. The files on them work, only games don't belong there.
nag=/usr/libexec/ntfs-exfat-monitor-script
for old in 'sender="Bazzite"' 'header=("Unsupported filesystem")' 'documentation="https://docs.bazzite.gg' 'warning=("You have mounted'; do
    grep -qF "$old" "$nag" || { echo "The message about Windows drives changed upstream: $old" >&2; exit 1; }
done
sed -i -e "s/sender=\"Bazzite\"/sender=\"$DISTRO_NAME\"/" \
    -e 's|^documentation=.*|documentation="https://framewraith.com/windows-drives"|' \
    -e 's/header=("Unsupported filesystem")/header=("This drive uses the Windows format")/' \
    -e "s/warning=(\"You have mounted.*/warning=(\"Your files on it work. Just don't install or play games from it: some won't start, and it can damage files over time.\")/" \
    -e 's/firstbutton=("I understand")/firstbutton=("OK")/' -e 's/notify-send -u critical/notify-send -u normal/' "$nag"
# Once per person is enough, and never for the drives that open by themselves at sign-in.
[[ "$(grep -c '^        # send notification$' "$nag")" == 1 ]] || { echo "The message about Windows drives changed upstream." >&2; exit 1; }
# shellcheck disable=SC2016
sed -i '/^        # send notification$/i\
        told="${XDG_CONFIG_HOME:-$HOME/.config}/switchkit/told-windows-format"\
        if [ -e "$told" ] || [ -e "$XDG_RUNTIME_DIR/switchkit-opening" ]; then exfat=$new_exfat; ntfs=$new_ntfs; continue; fi\
        mkdir -p "${told%/*}" \&\& touch "$told"' "$nag"
bash -n "$nag"
grep -A12 '^  \*)' "$nag"
# The app store gets our own picture. The icon theme comes before the one the app brings.
store=0
for folder in /usr/share/icons/breeze{,-dark}/apps/48; do
    if [[ -d "$folder" ]]; then
        rm -f "$folder/io.github.kolunmi.Bazaar.svg"
        install -m 0644 /usr/share/switchkit/art/app-store.svg "$folder/io.github.kolunmi.Bazaar.svg"
        store=$((store + 1))
    fi
done
(( store > 0 )) || { echo "The icon folders moved. Upstream changed." >&2; ls /usr/share/icons/breeze* >&2; exit 1; }
# The store makes a restore point before it installs something. Its own list of things to do
# before an install comes from Bazzite, and ours goes first. See libexec/switchkit/points.
hooks=/usr/share/ublue-os/bazaar/main.yaml
[[ "$(grep -c '^hooks:$' "$hooks")" == 1 ]] || { echo "The store's settings look different. Upstream changed." >&2; exit 1; }
sed -i '/^hooks:$/a\
  - id: switchkit-restore-point\
    when: before-transaction\
    shell: exec /usr/libexec/switchkit/points bazaar' "$hooks"
python3 -c 'import sys, yaml; hooks = yaml.safe_load(open(sys.argv[1]))["hooks"]; assert hooks[0]["id"] == "switchkit-restore-point" and len(hooks) > 1' "$hooks"
# The Desktop folder had a pink picture between green ones.
for folder in /usr/share/icons/breeze{,-dark}/places/*/folder.svg; do
    desk="${folder%folder.svg}user-desktop.svg"
    if [[ -f "$folder" && -f "$desk" && ! -L "$desk" ]]; then cat "$folder" > "$desk"; fi
done
# Our own pictures for what people see every day: the desktop, the taskbar and the folders.
# Only the larger ones. KDE's small ones are plain lines, and fit the lists they're in.
# Everything we didn't draw stays KDE's, so nothing is ever blank.
for ours in /usr/share/switchkit/art/icons/*.svg; do
    places=0
    for old in /usr/share/icons/breeze{,-dark}/{apps,places,devices}/{32,48,64,96}/"${ours##*/}"; do
        if [[ -e "$old" || -L "$old" ]]; then rm -f "$old"; install -m 0644 "$ours" "$old"; places=$((places + 1)); fi
    done
    (( places > 0 )) || { echo "KDE has no icon called ${ours##*/} anymore." >&2; exit 1; }
done
# The signs on the title bars that apps draw themselves, like our Hub: a line, a square and
# an X. KDE's are two arrows and an X. Other windows get them from our own window frame.
for sign in minimize maximize restore close; do
    places=0
    for old in /usr/share/icons/breeze{,-dark}/actions/*/"window-$sign-symbolic.svg"; do
        if [[ -e "$old" || -L "$old" ]]; then rm -f "$old"; install -m 0644 "/usr/share/switchkit/art/signs/window-$sign-symbolic.svg" "$old"; places=$((places + 1)); fi
    done
    (( places > 0 )) || { echo "KDE has no icon called window-$sign-symbolic anymore." >&2; exit 1; }
done
# Our window frame, and the part of KDE that draws it. Without that part, windows have no title bar.
sed -i "s/@DISTRO@/$DISTRO_NAME/" /usr/share/aurorae/themes/switchkit/metadata.desktop
ls /usr/lib64/qt6/plugins/org.kde.kdecoration3/org.kde.kwin.aurorae.v2.so
# A PDF file gets a red sheet that says PDF. KDE's own small one looks like Adobe's loop.
large=0 small=0
for old in /usr/share/icons/breeze{,-dark}/mimetypes/*/application-pdf.svg; do
    size="$(basename "$(dirname "$old")")"
    case "$size" in
        16) ours=16; small=$((small + 1)) ;;
        22 | 24) ours=22; small=$((small + 1)) ;;
        *) ours=large; large=$((large + 1)) ;;
    esac
    rm -f "$old"
    install -m 0644 "/usr/share/switchkit/art/pdf/$ours.svg" "$old"
done
(( large > 0 && small > 0 )) || { echo "KDE's icons for a PDF moved." >&2; exit 1; }
# Files shows that icon instead of the first page, so a PDF looks like one. This is only the
# start value: Files > Configure > Previews turns the pages on again, and that choice stays.
previews="$(find /usr/lib64/qt6/plugins/kf6/thumbcreator -name '*.so' -printf '%f\n' | sed 's/\.so$//' | sort)"
grep -qx gsthumbnail <<< "$previews" || { echo "KDE's preview of a PDF has another name now." >&2; echo "$previews" >&2; exit 1; }
kwriteconfig6 --file /etc/xdg/dolphinrc --group PreviewSettings --key Plugins \
    "$(grep -vxE 'gsthumbnail|textthumbnail' <<< "$previews" | paste -sd,)"
grep '^Plugins=' /etc/xdg/dolphinrc
sed -i 's/^Icon=.*/Icon=system-file-manager/' /usr/share/applications/org.kde.dolphin.desktop
sed -i 's/^Icon=.*/Icon=utilities-terminal/' /usr/share/applications/org.kde.konsole.desktop
sed -i 's/^Icon=.*/Icon=spectacle/' /usr/share/applications/org.kde.spectacle.desktop
for theme in /usr/share/icons/breeze{,-dark}; do
    if [[ -f "$theme/icon-theme.cache" ]]; then gtk-update-icon-cache --force "$theme"; fi
done

# KDE reads a program's shortcut from the program's own file. The other ones from
# Windows are KDE's own already: Windows + Shift + S and Windows + I.
ln -s ../applications/switchkit-lockdown.desktop /usr/share/kglobalaccel/switchkit-lockdown.desktop
# Windows + Pause opens About this PC, like in Windows. Nothing of KDE's may have that key too.
for f in /usr/share/{applications,kglobalaccel}/*.desktop; do
    if [[ "$f" != */switchkit-about.desktop && -f "$f" ]] && grep -q '^X-KDE-Shortcuts=.*Meta+Pause' "$f"; then
        sed -i '/^X-KDE-Shortcuts=/{s/,Meta+Pause//;s/Meta+Pause,*//}' "$f"
    fi
done
ln -s ../applications/switchkit-about.desktop /usr/share/kglobalaccel/switchkit-about.desktop
for f in /usr/share/{applications,kglobalaccel}/org.kde.plasma-systemmonitor.desktop; do
    if [[ -f "$f" && ! -L "$f" ]]; then sed -i 's/^X-KDE-Shortcuts=Meta+Esc$/X-KDE-Shortcuts=Meta+Esc,Ctrl+Shift+Esc/' "$f"; fi
    grep -qx 'X-KDE-Shortcuts=Meta+Esc,Ctrl+Shift+Esc' "$f"
done

# The apps' own pictures for the cards in the Welcome window. A new PC doesn't have
# Flathub's list yet, and the card shows a plain sign when a picture is missing.
mkdir -p /usr/share/switchkit/welcome/apps
# Also the ones the Hub names for Bazzite's own tools (FLATHUB in switchkit-welcome).
tool_apps="$(sed -n '/^FLATHUB = {/,/^}/p' /usr/bin/switchkit-welcome | grep -oE '": "[^"]+"' | cut -d'"' -f3)"
test "$(wc -w <<< "$tool_apps")" -ge 5
for app in $( (/usr/libexec/switchkit/install-flatpaks --list; echo "$tool_apps") | sort -u); do
    picture="/usr/share/switchkit/welcome/apps/$app.png"
    curl -fsS --retry 3 --max-time 30 -o "$picture" "https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/$app.png" ||
        { rm -f "$picture"; echo "No picture for $app"; }
done
find /usr/share/switchkit/welcome/apps -name "*.png" | wc -l
# The same for the cards that open a website. Google's icon service hands out each
# site's own icon in a good size. Only this build asks it, never someone's PC.
mkdir -p /usr/share/switchkit/welcome/sites
for site in $(jq -r '.. | .site? // empty' /usr/share/switchkit/welcome/pages.json | sort -u); do
    picture="/usr/share/switchkit/welcome/sites/$site.png"
    curl -fsSL --retry 3 --max-time 30 -o "$picture" "https://www.google.com/s2/favicons?domain=$site&sz=128" || true
    # A tiny one looks blurry on a card. Then the card shows what the site is for.
    python3 - "$picture" <<'PY' || { rm -f "$picture"; echo "No logo for $site"; }
import sys
data = open(sys.argv[1], "rb").read(24)
sys.exit(not (data.startswith(b"\x89PNG") and int.from_bytes(data[16:20], "big") >= 48))
PY
done
ls -l /usr/share/switchkit/welcome/sites

# --- Name and identity -----------------------------------------------------
bash /ctx/build_files/branding.sh
DISTRO_NAME="$DISTRO_NAME" bash -x /ctx/build_files/debrand.sh

# Loading screen. It lives in the initramfs, which has to be built again.
# Same options as Bazzite's build-initramfs.sh. The live image skips this: the
# ISO build makes its own.
bash /ctx/build_files/boot-screen.sh
# The PC loads the whole startup file on the black "Booting" screen, so smaller
# is quicker. These are for server storage and network drives. They stay on the
# system and still load from the disk, a gaming PC just never starts from them.
echo 'omit_drivers+=" lpfc qla2xxx qla4xxx bfa bnx2fc bnx2i csiostor cxgb3i cxgb4i cxgb3 cxgb4 qed qede qedf qedi ocfs2 ceph cifs kafs rxrpc "' \
    > /usr/lib/dracut/dracut.conf.d/99-switchkit.conf
if [[ "$BOTH_DRIVERS" == yes ]]; then
    kver="$(rpm -q --qf '%{evr}.%{arch}' kernel)"
    cp /usr/lib/os-release /tmp/os-release
    sed -Ei '/^((OSTREE_)?(IMAGE_)?VERSION|PRETTY_NAME|BUILD_ID|BOOTLOADER_NAME|IMAGE_ID)=/d' /usr/lib/os-release
    # The startup file held every Nvidia driver and its firmware, which is the
    # largest part and loads just as well from the disk a moment later. The PC
    # has to read and unpack all of this file before anything shows on screen.
    ls -l "/usr/lib/modules/$kver/initramfs.img"
    cat /usr/lib/dracut/dracut.conf.d/99-nvidia.conf || true
    echo 'omit_drivers+=" nvidia nvidia_drm nvidia_modeset nvidia_uvm nvidia_peermem nouveau nova_core "' \
        > /usr/lib/dracut/dracut.conf.d/99-nvidia.conf
    DRACUT_NO_XATTR=1 dracut --no-hostonly --kver "$kver" --reproducible \
        --add fido2 -f "/usr/lib/modules/$kver/initramfs.img"
    cat /tmp/os-release > /usr/lib/os-release
    chmod 0600 "/usr/lib/modules/$kver/initramfs.img"
    ls -l "/usr/lib/modules/$kver/initramfs.img"
    lsinitrd "/usr/lib/modules/$kver/initramfs.img" | sort -rnk5 | sed -n 1,40p  # the largest files in it
    # And how much each kind of file takes, to see what is worth trimming next.
    lsinitrd "/usr/lib/modules/$kver/initramfs.img" | awk '$5 ~ /^[0-9]+$/ { n = split($9, p, "/"); k = p[1]
        for (i = 2; i <= 7 && i < n; i++) k = k "/" p[i]; size[k] += $5 } END { for (k in size) print size[k], k }' |
        sort -rn | sed -n 1,25p
    # Without this a system can't find its own files and never starts.
    lsinitrd "/usr/lib/modules/$kver/initramfs.img" | grep ostree-prepare-root > /dev/null
    lsinitrd "/usr/lib/modules/$kver/initramfs.img" | grep spinner/throbber-0045.png > /dev/null  # our pulsing logo
fi

# The terminal is barely see-through. The owner likes it that way: keep it. It
# was 0.9, where text from the window behind mixed with the commands.
grep -rn '^Opacity=' /usr/share/konsole /etc/xdg/konsolerc || true
find /usr/share/konsole -name '*.colorscheme' -exec sed -i 's/^Opacity=.*/Opacity=0.95/' {} +
grep -rq '^Opacity=0.95$' /usr/share/konsole

update-desktop-database /usr/share/applications || true

# The desktop looks icons up in a ready-made list. On an installed system every
# file has the same date, so an old list is never noticed, and a new icon stays
# blank. That hid the privacy shield in 0.4.
gtk-update-icon-cache --force /usr/share/icons/hicolor
for icon in /usr/share/icons/hicolor/scalable/status/switchkit-*.svg; do
    grep -q "$(basename "$icon" .svg)" /usr/share/icons/hicolor/icon-theme.cache
done

# --- Checks: fail the build here, not on someone's PC -----------------------
# Every picture on the Hub's page about icons has to exist, or it shows an empty spot.
for icon in $(jq -r '.pages[] | select(.name == "Icons") | .groups[].cards[].app' /usr/share/switchkit/welcome/pages.json); do
    find /usr/share/icons/breeze{,-dark} /usr/share/icons/hicolor -name "$icon.svg" | grep . > /dev/null || { echo "No icon called $icon" >&2; exit 1; }
done
for cmd in dolphin systemsettings xdg-user-dir scp virt-manager distrobox flatpak kdialog konsole busctl inxi conky ark systemd-run plasma-apply-wallpaperimage brh bazzite-updater bazzite-rollback-helper efibootmgr grub2-script-check losetup chronyc notify-send curl spectacle tuned-adm udisksctl lsblk ktrash6 kinfocenter ntfslabel exfatlabel fatlabel; do
    command -v "$cmd" > /dev/null || { echo "Missing command: $cmd" >&2; exit 1; }
done
if [[ "$BOTH_DRIVERS" == yes ]]; then
    # AMD and Intel: Mesa's Vulkan drivers. Nvidia: the kernel module and tools.
    ls /usr/share/vulkan/icd.d/radeon_icd.*.json /usr/share/vulkan/icd.d/intel_icd.*.json
    rpm -q nvidia-driver || rpm -qa | grep -i '^nvidia'
    find /usr/lib/modules -name 'nvidia.ko*' | grep .
    find /usr/lib/modules -name 'amdgpu.ko*' | grep .
fi
# No AI unless someone asks for it. Our own opt-in installers are scripts and
# icons that download when clicked, so nothing here should match.
if rpm -qa --qf '%{NAME}\n' | grep -Ei 'claude|chatgpt|copilot|ollama|lm-?studio|alpaca|antigravity|gemini'; then
    echo "An AI app is installed by default. Stopping." >&2
    exit 1
fi
if grep -rliE 'claude|chatgpt|copilot|ollama|gemini' /usr/share/applications /etc/xdg/autostart /etc/skel/.config/autostart; then
    echo "An AI app shows in the menu or starts by itself. Stopping." >&2
    exit 1
fi
ujust --show openrgb > /dev/null
ujust --show check-anticheat > /dev/null  # the Fortnite button
test -f /usr/share/applications/kcm_disks.desktop  # "Is my drive failing?" opens it
python3 -c "import yaml"  # the welcome window reads the tools with it
