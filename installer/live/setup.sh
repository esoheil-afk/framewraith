#!/usr/bin/env bash
# Runs inside the live system while the ISO is built, after Bazzite's own steps.
set -exo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
# shellcheck source=/dev/null
source "$here/names"   # DISTRO_NAME, VERSION_TEXT, SUPPORT_URL

# --- Fast install ------------------------------------------------------------
install -d /usr/libexec/switchkit-live
python3 -c 'import gi; gi.require_version("Gtk", "4.0"); gi.require_version("Adw", "1")'  # the first window needs these
install -m 0755 "$here"/libexec/* "$here/fastcopy" /usr/libexec/switchkit-live/
install -m 0644 "$here/names" /usr/libexec/switchkit-live/names
task="$(python3 -c 'import pyanaconda.modules.payloads.payload.rpm_ostree as m; print(m.__path__[0])')/installation.py"
clock="$(python3 -c 'import importlib.util as u; print(u.find_spec("pyanaconda.timezone").origin)')"
python3 "$here/patch-anaconda.py" "$task" "$clock"
cat > /usr/share/anaconda/post-scripts/install-flatpaks.ks <<'KS'
%post --erroronfail --nochroot --log=/tmp/anacoda_custom_logs/install-flatpaks.log
/usr/libexec/switchkit-live/copy-apps
/usr/libexec/switchkit-live/boot-message /mnt/sysroot/boot/grub2
%end
KS
sed -i 's|^restorecon -R /var/lib/flatpak|restorecon -T 0 -R /var/lib/flatpak|' /usr/share/anaconda/post-scripts/restore-selinux-labels.ks

# --- Install screen ----------------------------------------------------------
web=/usr/share/cockpit/anaconda-webui
cp "$here"/webui/switchkit.{css,js} "$web/"
cp /usr/share/switchkit/art/logo-f.svg "$web/switchkit-logo.svg"
sed -i -e "s/@DISTRO@/$DISTRO_NAME/g" -e "s/@VERSION@/$VERSION_TEXT/g" "$web"/switchkit.{css,js}
/usr/libexec/switchkit-live/phase waiting || printf '%-200s\n' '{"phase":"waiting"}' > "$web/switchkit-progress.json"
if [[ -f "$web/index.html.gz" ]]; then gunzip "$web/index.html.gz"; fi
sed -i 's|</head>|<link rel="stylesheet" href="switchkit.css"><script src="switchkit.js" defer></script></head>|' "$web/index.html"
grep -q switchkit.js "$web/index.html"
# The last page asks for feedback with a QR code to Fedora's forum. Problems with
# our installer are ours, so it goes to our own issues page.
fedora=https://discussion.fedoraproject.org/tag/anaconda
if [[ -f "$web/index.js.gz" ]]; then gunzip "$web/index.js.gz"; fi
grep -q "$fedora" "$web/index.js"
sed -i "s|$fedora|$SUPPORT_URL|g" "$web/index.js"
[[ -f "$web/qr-code-feedback.svg" ]]
qrencode -t SVG -m 1 -o "$web/qr-code-feedback.svg" "$SUPPORT_URL"
install -m 0644 "$here/art/logo.png" /usr/share/cockpit/branding/fedora/logo.png
sed -i -e 's/#0047ab/#0e1216/' -e 's/#8a2be2/#0b7d50/' /usr/share/cockpit/branding/fedora/branding.css

# The installer runs in Firefox, and its theme hides the title bar. KDE draws a normal
# one here, so the window can be moved and minimized. It opens in the top left corner, so
# the panel with heat and speed stays in sight, and the taskbar shows our icon for it. It can't be closed: that would
# leave a half finished install behind. (webui-desktop calls the window "liveinst".)
opener=/usr/libexec/anaconda/webui-desktop
theme=/usr/share/anaconda/firefox-theme/live/user.js
[[ "$(grep -c 'MOZ_GTK_TITLEBAR_DECORATION=client' "$opener")" == 1 && "$(grep -c 'MOZ_APP_REMOTINGNAME="liveinst"' "$opener")" == 1 ]] ||
    { echo "The installer's window is made differently now. Upstream changed." >&2; exit 1; }
sed -i 's/MOZ_GTK_TITLEBAR_DECORATION=client/MOZ_GTK_TITLEBAR_DECORATION=system/' "$opener"
test -f "$theme"
echo 'user_pref("browser.tabs.inTitlebar", 0);' >> "$theme"
kwriteconfig6 --file /etc/xdg/kwinrulesrc --group General --key count 1
kwriteconfig6 --file /etc/xdg/kwinrulesrc --group General --key rules 1
while read -r key value; do
    kwriteconfig6 --file /etc/xdg/kwinrulesrc --group 1 --key "$key" "$value"
done <<'RULE'
Description Installer
closeable false
closeablerule 2
position 0,0
positionrule 3
desktopfile liveinst
desktopfilerule 2
wmclass liveinst
wmclassmatch 1
RULE

# The live desktop's clock follows the time zone the installer finds.
python3 -c 'from pyanaconda.modules.common.constants.services import RUNTIME, TIMEZONE
from pyanaconda.modules.common.structures.reboot import RebootData
from pyanaconda.modules.common.structures.timezone import GeolocationData
from pyanaconda.core.constants import ANACONDA_BUS_ADDR_FILE as f
assert f == "/run/anaconda/bus.address", f'
cat > /usr/lib/systemd/system/switchkit-watch-installer.service <<'UNIT'
[Unit]
Description=Set the live desktop's clock from the installer
[Service]
ExecStart=/usr/libexec/switchkit-live/watch-installer
[Install]
WantedBy=multi-user.target
UNIT
# Before that, it goes by the PC's own clock.
cat > /usr/lib/systemd/system/switchkit-guess-zone.service <<'UNIT'
[Unit]
Description=Set the live desktop's clock from the PC's clock
[Service]
ExecStart=/usr/libexec/switchkit-live/guess-zone
[Install]
WantedBy=multi-user.target
UNIT
# Which drive has Windows on it, for the installer's pages. It only reads, and it's
# done long before someone opens the installer.
cat > /usr/lib/systemd/system/switchkit-drives.service <<'UNIT'
[Unit]
Description=Look at the drives for the installer
[Service]
ExecStart=/usr/bin/bash -c '/usr/libexec/switchkit/windows drives > /run/switchkit-drives.json && install -m 0644 /run/switchkit-drives.json /usr/share/cockpit/anaconda-webui/switchkit-drives.json'
PrivateMounts=yes
[Install]
WantedBy=multi-user.target
UNIT
command -v chronyc dmesg losetup lsblk
systemctl enable switchkit-watch-installer.service switchkit-guess-zone.service switchkit-drives.service
systemctl disable switchkit-windows.service   # there's no startup menu to change here

# --- Live desktop ------------------------------------------------------------
echo "$VERSION_TEXT, live" > /etc/switchkit-iso-version
[[ "$(readlink /usr/libexec/ublue-motd)" == switchkit/greeting ]]   # the terminal greets like an installed one
# These belong on an installed system. Here they hide the install window.
rm -f /etc/xdg/autostart/switchkit-welcome.desktop /etc/skel/.config/autostart/bazzite-portal.desktop /etc/xdg/autostart/bazzite-announcement.desktop
rm /etc/skel/Desktop/{"Get your Windows apps",Welcome,"This PC",Network,"Recycle Bin",Documents,Settings}.desktop
icon=/usr/share/switchkit/art/logo-f.svg
for f in /usr/share/applications/liveinst.desktop /usr/share/applications/anaconda.desktop; do
    if [[ -f "$f" ]]; then
        sed -i -e "/^Name\(\[.*\]\)\?=/d" -e "/^Icon=/d" "$f"
        sed -i "/^\[Desktop Entry\]/a Name=Install $DISTRO_NAME\nIcon=$icon" "$f"
    fi
done
# Steam and the app store aren't on the ISO's desktop, which left blank icons.
layout=/usr/share/plasma/layout-templates/org.kde.plasma.desktop.defaultPanel/contents/layout.js
grep -q '^tasks.writeConfig("launchers"' "$layout"
sed -i 's|^tasks.writeConfig("launchers".*|tasks.writeConfig("launchers", ["preferred://filemanager", "preferred://browser", "applications:org.kde.konsole.desktop"])|' "$layout"

# Loading screen, for the ISO only. The initramfs was built earlier, so this
# has to happen before it: see prepare.sh, which copies the picture in place.
cmp "$here/art/boot-logo.png" /usr/share/plymouth/themes/spinner/watermark.png
