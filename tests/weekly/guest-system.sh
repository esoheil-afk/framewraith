#!/usr/bin/env bash
# shellcheck disable=SC2016
# Runs as root on a system made straight from the image, without an ISO. A person signs
# in with a password, and then the things have to work that would leave someone stuck.
exec > /dev/ttyS0 2>&1
echo "TEST system-up"
useradd --create-home --groups wheel tester
echo "tester:tester1" | chpasswd
# Like an installed PC in the US. An image without the installer has no language yet.
localectl set-locale LANG=en_US.UTF-8
# The sign-in page only knows the accounts from when it opened.
systemctl restart plasmalogin.service
sleep 40; echo "TEST login"
sleep 100
bad=0
check() { # words, command...
    local words="$1"; shift
    if "$@" > /tmp/check.log 2>&1; then echo "OK   $words"; else echo "FAIL $words"; tail -n 5 /tmp/check.log; bad=1; fi
}
person() { runuser -u tester -- env XDG_RUNTIME_DIR=/run/user/1000 DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus "$@"; }
internet() { for _ in 1 2 3 4 5 6; do curl -fsSI --max-time 10 https://flathub.org && return; sleep 5; done; return 1; }
hub() { person systemd-run --quiet --user --collect switchkit-welcome --page Updates; sleep 25; pgrep -u tester -f switchkit-welcome; }
# One mistake in the code of a page, and it stays empty. This happened to Your PC on January 1, 2027, before a build.
pages() {
    while read -r page; do person systemd-run --quiet --user --collect switchkit-welcome --page "$page"; sleep 4; done < <(jq -r '.pages[].name' /usr/share/switchkit/welcome/pages.json)
    ! person journalctl --user -b --no-pager -o cat | grep 'switchkit-welcome", line'
}
grep PRETTY_NAME /etc/os-release; uname -r
check "Signed in, with a desktop" pgrep -u tester plasmashell
check "Windows can be drawn" pgrep -u tester kwin_wayland
check "Internet" internet
check "The system files are locked" bash -c '! touch /usr/switchkit-test'
check "SELinux is on" bash -c '[[ "$(getenforce)" == Enforcing ]]'
check "The firewall keeps others out" bash -c '[[ "$(/usr/libexec/switchkit/firewall status)" == closed ]]'
check "It knows where updates come from" bash -c 'bootc status --format=json | jq -e .status.booted.image'
check "Framewraith Hub opens" hub
check "Every page of it opens" pages
check "Sound" person pactl info
check "Graphics drivers are there" bash -c 'find /usr/lib/modules -name "nvidia.ko*" | grep . && find /usr/lib/modules -name "amdgpu.ko*" | grep .'
# What decides is above. Nothing after this line can hold an update back.
if [[ $bad == 0 ]]; then echo "TEST system-good"; fi
# New things, on the real system. These only say how it went and never stop an update.
look() { local words="$1"; shift; if "$@" > /tmp/look.log 2>&1; then echo "LOOK ok  $words"; else echo "LOOK NO  $words"; fi; tail -n 4 /tmp/look.log; }
settings=/home/tester/.config
panels=$settings/plasma-org.kde.plasma.desktop-appletsrc
app() { person systemd-run --quiet --user --collect "$@"; }
inside() { app --wait --pipe "$@"; }   # as a program of the person who is signed in, like the Hub
# KDE locks the screen after 5 minutes, and this takes longer. On 0.9 Print Screen was pressed on a locked screen.
person kwriteconfig6 --file kscreenlockerrc --group Daemon --key Autolock --type bool false
person busctl --user call org.kde.screensaver /ScreenSaver org.kde.screensaver configure || true
look "Power icon near the clock" grep -r 'shownItems=.*battery' "$panels"
look "The Power button in the taskbar" grep -r "plugin=io.github.switchkit.power" "$panels"
person journalctl --user -b --no-pager -o cat | grep -i "switchkit.power" | head -8
# Undo a mistake (0.9.6). A new account has it on, and this is a real drive.
look "Undo a mistake is on for a new account" grep -x on "$settings/switchkit/versions"
look "Its clock runs" person systemctl --user is-active switchkit-versions.timer
cat > /tmp/undo.sh <<'END'
set -e
tool=/usr/libexec/switchkit/versions; file=~/Documents/letter.txt; mkdir -p ~/Documents
findmnt -no FSTYPE --target ~
echo good > "$file"; $tool save; sleep 1; echo broken > "$file"; $tool save
$tool restore "$($tool list "$file" | jq '.versions[0].id')"; grep -x good "$file"
rm "$file"; $tool save; $tool restore "$($tool gone | jq '.[0].id')"; grep -x good "$file"
$tool status
systemctl --user start switchkit-versions.service; systemctl --user show -P Result switchkit-versions.service | grep -x success
END
chmod 755 /tmp/undo.sh; look "A changed and a deleted file come back" inside bash /tmp/undo.sh
look "The right-click in Files" bash -c 'desktop-file-validate /usr/share/kio/servicemenus/switchkit-versions.desktop; test -x /usr/share/kio/servicemenus/switchkit-versions.desktop'
# System settings on the Restore page (0.9.7). First what a PC nobody touched shows: all of that is noise for a person.
tool=/usr/libexec/switchkit/settings
echo "TEST settings-list"; inside "$tool" list | jq -r '.different[] | "SETTING \(.how) \(.path)"'
cat > /tmp/settings.sh <<'END'
set -e
tool=/usr/libexec/switchkit/settings; has() { $tool list | jq -e --arg p "$1" 'any(.different[]; .path == $p)' > /dev/null; }
cp -a /etc/hosts /tmp/hosts.before; label="$(stat -c %C /etc/hosts)"; rule=/etc/udev/rules.d/60-test.rules
$tool list | jq -e .possible
echo "0.0.0.0 example.com" >> /etc/hosts; echo "# test" > $rule; has hosts; has udev/rules.d/60-test.rules
id="$($tool back hosts udev/rules.d/60-test.rules)"; cmp /etc/hosts /usr/etc/hosts; test ! -e $rule; stat -c %C /etc/hosts; test "$(stat -c %C /etc/hosts)" = "$label"
$tool undo "$id"; grep -x "0.0.0.0 example.com" /etc/hosts; test -e $rule
rm $rule; cp -a /tmp/hosts.before /etc/hosts
# A broken administrator file gets repaired, and Undo refuses to break it again.
echo "nonsense here" >> /etc/sudoers; id="$($tool back sudoers)"; visudo -c; if $tool undo "$id"; then exit 1; fi; visudo -c
END
look "System settings go back, and back again" bash /tmp/settings.sh
# Restore points (0.9.7): made by the person who is signed in, and the system's part without a password.
cat > /tmp/point.sh <<'END'
set -e
id="$(/usr/libexec/switchkit/points make hand)"; echo "$id"; /usr/libexec/switchkit/points compare "$id"
/usr/libexec/switchkit/points list | jq -e '.[0].system'
END
chmod 755 /tmp/point.sh; look "A restore point, with the system's settings" inside bash /tmp/point.sh
cat > /tmp/point-back.sh <<'END'
set -e
tool=/usr/libexec/switchkit/settings; id=20270101-000000; cp -a /etc/hosts /tmp/hosts.before
$tool point $id; echo "0.0.0.0 example.com" >> /etc/hosts; $tool point-back $id; cmp /etc/hosts /tmp/hosts.before; $tool since $id | jq -e 'length == 0'
END
look "Back to a restore point" bash /tmp/point-back.sh
look "The store asks us first" python3 -c 'import yaml; one = yaml.safe_load(open("/usr/share/ublue-os/bazaar/main.yaml"))["hooks"][0]; print(one); assert one["id"] == "switchkit-restore-point"'
look "Its password question is known" bash -c 'pkaction --verbose --action-id io.github.switchkit.settings | grep "implicit active: *auth_admin$"'
app switchkit-welcome --versions /home/tester/Documents/letter.txt; sleep 8; echo "TEST show-versions"; sleep 6; pkill -f "welcome --versions"
app switchkit-welcome --page Restore; sleep 10; echo "TEST show-undo"; sleep 6
app switchkit-welcome --page Games; sleep 6; echo "TEST show-games"; sleep 6; pkill -f switchkit-welcome
look "Our own window frame" grep -A9 "org.kde.kdecoration2" "$settings/kwinrc"
look "KDE could load it" bash -c '! journalctl -b --no-pager -o cat | grep -iE "aurorae|kdecoration" | grep -iE "fail|not|error|could"'
look "Holidays in the clock" grep -r 'enabledCalendarPlugins=holidaysevents' "$panels"
look "The desk program runs" person systemctl --user is-active switchkit-desk.service
person journalctl --user -u switchkit-desk --no-pager -o cat | tail -n 12
app dolphin; app konsole; sleep 12
titles() { person busctl --user --json=short call org.kde.KWin /WindowsRunner org.kde.krunner1 Match s "$1" | tee /dev/stderr | grep -i "$1"; }
look "The title says Files" titles Files
look "The title says Terminal" titles Terminal
person systemctl --user show-environment | grep -E '^LANG'
cat /etc/xdg/kcminputrc
game() { app python3 -c 'import time; time.sleep(45)' SteamLaunch AppId=1; sleep 14; cat /etc/tuned/active_profile; grep throughput-performance-bazzite /etc/tuned/active_profile; }
look "Full speed while a game runs" game
sleep 45; look "Balanced after it" grep balanced-bazzite /etc/tuned/active_profile
look "Power, by hand" inside bash -c 'switchkit power track && sleep 3 && grep throughput /etc/tuned/active_profile && switchkit power auto && sleep 3 && cat /etc/tuned/active_profile && grep balanced /etc/tuned/active_profile'
for shape in gaming work; do ls -lL "/usr/share/wallpapers/switchkit-$shape/contents/images"; done
look "The wallpaper in several shapes" person bash -c 'DISPLAY= switchkit use gaming; sleep 5; grep -rE "art/wallpaper-gaming(-wide|-tall)?.jpg" ~/.config/plasma-org.kde.plasma.desktop-appletsrc'
# The drives. A second one, with someone's games and the part Windows repairs itself from.
second=/dev/disk/by-id/ata-QEMU_HARDDISK_windows
printf 'label: gpt\n,3G,EBD0A0A2-B9E5-4433-87C0-68B6B72699C7\n,600M,DE94BBA4-06D1-4D40-A16A-BFD50179D6AC\n' | sfdisk --quiet "$second"
udevadm settle; mkfs.ntfs -Q -L Games "$second-part1" > /dev/null; mkfs.ntfs -Q -L "Windows RE tools" "$second-part2" > /dev/null
udevadm trigger --settle --action=change --subsystem-match=block
systemctl restart switchkit-windows.service; sleep 3; cat /run/udev/rules.d/99-switchkit-disk.rules /run/switchkit/drives.json; echo
look "Files leaves out the repair part" bash -c "udevadm info --query=property $(readlink -f "$second-part2") | grep UDISKS_IGNORE=1"
look "The second drive has our picture" bash -c "udevadm info --query=property $(readlink -f "$second-part1") | grep switchkit-drive-windows"
look "It opens at sign-in, without a password" inside bash -c '/usr/libexec/switchkit/drives open-all; sleep 2; findmnt -t ntfs,ntfs3,fuseblk && touch "/run/media/$USER/Games/works"'
look "The typed command shows every drive" inside bash -c 'space; space | grep -c free | grep -x 2; ! space | grep -i "RE tools"'
look "Our own place in Files" grep -c "This PC (" /home/tester/.local/share/user-places.xbel
look "It closes and opens again" inside bash -c 'part="$(findmnt -no SOURCE "/run/media/$USER/Games")"; udisksctl unmount -b "$part" --no-user-interaction && udisksctl mount -b "$part" --no-user-interaction'
app switchkit-pc; sleep 9; look "This PC opens" pgrep -u tester -f switchkit-pc
echo "TEST show-this-pc"; sleep 6; pkill -f switchkit-pc; sleep 1
app switchkit-pc --properties; sleep 7; echo "TEST show-properties"; sleep 6; pkill -f switchkit-pc
# KDE's window about the icon gets swapped for ours, see kwin/scripts/switchkit-properties.
look "KDE runs our script for it" bash -c 'runuser -u tester -- env DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus busctl --user call org.kde.KWin /Scripting org.kde.kwin.Scripting isScriptLoaded s switchkit-properties | grep true'
app kioclient openProperties "file:///home/tester/Desktop/This%20PC.desktop"; sleep 10
look "Properties on the icon opens ours" pgrep -af "switchkit-pc --properties"
echo "TEST show-swapped"; sleep 6; pkill -f switchkit-pc; pkill -f "kioclient openProp"
person journalctl --user -b --no-pager -o cat | grep -A12 "Traceback" | head -40
# Two monitors: a second desktop inside this one, that nobody sees.
install -d -m 700 -o tester -g tester /tmp/two /tmp/two/home
cat > /tmp/two/go.sh <<'END'
kwin_wayland --virtual --output-count 2 --width 1600 --height 900 --socket two > /tmp/two/kwin.log 2>&1 &
sleep 10
plasmashell > /tmp/two/plasma.log 2>&1 &
sleep 30
show() { busctl --user --json=short call org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell evaluateScript s \
    'panels().forEach(function (p) { print(p.screen + " " + p.location + " " + p.height + " " + p.widgets().length + ", ") }); print(screenCount + " screens")'; }
show; switchkit taskbars; switchkit taskbars; show
switchkit layout mac; sleep 3; show
switchkit layout windows; sleep 3; show
cat ~/.config/switchkit/taskbars; tail -n 3 /tmp/two/kwin.log
END
# With a time limit for everything it starts. The first try of this waited forever.
# What it says goes to the journal: writing to a file in /tmp gave nothing at all on December 29.
systemd-run --quiet --unit=two-monitors --wait --uid=tester -p RuntimeMaxSec=150 \
    -E XDG_RUNTIME_DIR=/tmp/two -E HOME=/tmp/two/home -E WAYLAND_DISPLAY=two -E QT_QPA_PLATFORM=wayland -E XDG_CURRENT_DESKTOP=KDE \
    -E LANG=en_US.UTF-8 -E SWITCHKIT_SCREENS=Virtual-0,Virtual-1,Virtual-2 dbus-run-session bash /tmp/two/go.sh < /dev/null
journalctl -u two-monitors --no-pager -o cat | grep -v '^qt\|^kf' | cut -c1-400 | tail -n 40
# A screenshot, with the real keys and the mouse. The test outside presses them.
pkill dolphin; pkill konsole; pkill -f switchkit-welcome; sleep 2
loginctl unlock-sessions; sleep 2
echo "TEST press-print"; sleep 45
look "A screenshot is in Pictures" bash -c 'ls -l /home/tester/Pictures/Screenshots/*.png'
look "And on the clipboard" inside bash -c 'wl-paste --list-types | grep image/png'
echo "TEST press-print-again"; sleep 45
look "A second one right after" bash -c 'ls /home/tester/Pictures/Screenshots/*.png | wc -l; [[ "$(ls /home/tester/Pictures/Screenshots/*.png | wc -l)" == 2 ]]'
failed="$(systemctl --failed --no-legend --plain)"
echo "Services that failed: ${failed:-none}"
# Sam's laptop, December 31: the startup screen crashed, and the only trace was here
crashed="$(coredumpctl list --no-legend --no-pager 2>/dev/null | awk '{print $(NF-1)}' | sort | uniq -c | paste -sd ';')"
echo "Programs that crashed: ${crashed:-none}"
systemd-analyze
systemd-analyze blame --no-pager | grep -v '\.device$' | head -15
journalctl -b -p err --no-pager | tail -n 25
echo "TEST done"
systemctl poweroff
