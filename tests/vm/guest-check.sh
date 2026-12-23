#!/usr/bin/env bash
# shellcheck disable=SC2009,SC2012
# Runs as root on the freshly installed system during the automatic test.
exec > /dev/ttyS0 2>&1
echo "TEST installed-system-up"
sleep 45; echo "TEST login"
sleep 150
set -x
cat /proc/cmdline
cat /etc/os-release | head -8
bootc status --format=json | jq -c '.status.booted.image.image, .status.booted.image.version'
getenforce
systemd-analyze
systemctl --failed --no-legend --plain
df -h / /boot /var/home
flatpak list --columns=application,size
ls -Z /var/lib/flatpak | head -3
cat /var/lib/flatpak/extension/org.mozilla.firefox.systemconfig/x86_64/stable/policies/policies.json
ls -R /var/home/tester/Desktop
ps -eo user,rss,pcpu,args --sort=-rss | grep -E "conky|yafti|plasmashell" | grep -v grep
journalctl -b -p err --no-pager | tail -n 40
set +x
echo "TEST done"
systemctl poweroff
