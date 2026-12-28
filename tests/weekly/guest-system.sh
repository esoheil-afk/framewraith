#!/usr/bin/env bash
# shellcheck disable=SC2016
# Runs as root on a system made straight from the image, without an ISO. A person signs
# in with a password, and then the things have to work that would leave someone stuck.
exec > /dev/ttyS0 2>&1
echo "TEST system-up"
useradd --create-home --groups wheel tester
echo "tester:tester1" | chpasswd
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
failed="$(systemctl --failed --no-legend --plain)"
echo "Services that failed: ${failed:-none}"
systemd-analyze
systemd-analyze blame --no-pager | grep -v '\.device$' | head -15
journalctl -b -p err --no-pager | tail -n 25
if [[ $bad == 0 ]]; then echo "TEST system-good"; fi
echo "TEST done"
systemctl poweroff
