#!/usr/bin/env bash
# shellcheck disable=SC2009,SC2012
# Runs as root on the freshly installed system during the automatic test.
exec > /dev/ttyS0 2>&1
echo "TEST installed-system-up"
sleep 45; echo "TEST login"
sleep 150
set -x
cat /proc/cmdline
cat /boot/grub2/custom.cfg
grep -n 'custom.cfg\|load_video' /boot/grub2/grub.cfg
timedatectl show -p Timezone
cat /etc/adjtime
grep -rn '^Opacity=' /usr/share/konsole | head
head -8 /etc/os-release
bootc status --format=json | jq -c '.status.booted.image.image, .status.booted.image.version'
getenforce
systemd-analyze
systemd-analyze blame --no-pager | head -15
journalctl -b -u bazzite-hardware-setup --no-pager | tail -20
ls -l /usr/lib/modules/*/initramfs.img
systemctl --failed --no-legend --plain
free -m
firewall-cmd --get-default-zone
firewall-cmd --list-all
/usr/libexec/switchkit/firewall status
systemctl cat uupd.service --no-pager | grep -E '^(#|Exec)'
systemd-analyze verify uupd.service
/usr/libexec/switchkit/update-wanted; echo "update-wanted: $?"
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
