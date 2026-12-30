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
grep PRETTY_NAME /etc/os-release; uname -r
check "Signed in, with a desktop" pgrep -u tester plasmashell
check "Windows can be drawn" pgrep -u tester kwin_wayland
check "Internet" internet
check "The system files are locked" bash -c '! touch /usr/switchkit-test'
check "SELinux is on" bash -c '[[ "$(getenforce)" == Enforcing ]]'
check "The firewall keeps others out" bash -c '[[ "$(/usr/libexec/switchkit/firewall status)" == closed ]]'
check "It knows where updates come from" bash -c 'bootc status --format=json | jq -e .status.booted.image'
check "Framewraith Hub opens" hub
check "Sound" person pactl info
check "Graphics drivers are there" bash -c 'find /usr/lib/modules -name "nvidia.ko*" | grep . && find /usr/lib/modules -name "amdgpu.ko*" | grep .'
# What decides is above. Nothing after this line can hold an update back.
if [[ $bad == 0 ]]; then echo "TEST system-good"; fi
# New things, on the real system. These only say how it went and never stop an update.
look() { local words="$1"; shift; if "$@" > /tmp/look.log 2>&1; then echo "LOOK ok  $words"; else echo "LOOK NO  $words"; fi; tail -n 4 /tmp/look.log; }
settings=/home/tester/.config
panels=$settings/plasma-org.kde.plasma.desktop-appletsrc
app() { person systemd-run --quiet --user --collect "$@"; }
look "Power icon near the clock" grep -r 'shownItems=.*battery' "$panels"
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
inside() { app --wait --pipe "$@"; }   # as a program of the person who is signed in, like the Hub
look "Power, by hand" inside bash -c 'switchkit power performance && sleep 3 && grep throughput /etc/tuned/active_profile && switchkit power auto && sleep 3 && cat /etc/tuned/active_profile && grep balanced /etc/tuned/active_profile'
for shape in gaming work; do ls -lL "/usr/share/wallpapers/switchkit-$shape/contents/images"; done
look "The wallpaper in several shapes" person bash -c 'DISPLAY= switchkit use gaming; sleep 5; grep -r switchkit-gaming ~/.config/plasma-org.kde.plasma.desktop-appletsrc'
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
systemd-run --quiet --collect --wait --uid=tester -p RuntimeMaxSec=150 -p StandardOutput=file:/tmp/two/out -p StandardError=file:/tmp/two/out \
    -E XDG_RUNTIME_DIR=/tmp/two -E HOME=/tmp/two/home -E WAYLAND_DISPLAY=two -E QT_QPA_PLATFORM=wayland -E XDG_CURRENT_DESKTOP=KDE \
    -E LANG=en_US.UTF-8 -E SWITCHKIT_SCREENS=Virtual-0,Virtual-1,Virtual-2 dbus-run-session bash /tmp/two/go.sh < /dev/null
grep -v '^qt\|^kf' /tmp/two/out | cut -c1-400 | tail -n 40
# A screenshot, with the real keys and the mouse. The test outside presses them.
pkill dolphin; pkill konsole; pkill -f switchkit-welcome; sleep 2
echo "TEST press-print"; sleep 45
look "A screenshot is in Pictures" bash -c 'ls -l /home/tester/Pictures/Screenshots/*.png'
look "And on the clipboard" bash -c "runuser -u tester -- env XDG_RUNTIME_DIR=/run/user/1000 WAYLAND_DISPLAY=wayland-0 wl-paste --list-types | grep image/png"
echo "TEST press-print-again"; sleep 45
look "A second one right after" bash -c 'ls /home/tester/Pictures/Screenshots/*.png | wc -l; [[ "$(ls /home/tester/Pictures/Screenshots/*.png | wc -l)" == 2 ]]'
failed="$(systemctl --failed --no-legend --plain)"
echo "Services that failed: ${failed:-none}"
systemd-analyze
systemd-analyze blame --no-pager | grep -v '\.device$' | head -15
journalctl -b -p err --no-pager | tail -n 25
echo "TEST done"
systemctl poweroff
