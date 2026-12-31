#!/usr/bin/env bash
# shellcheck disable=SC2009,SC2012
# Runs as root on the freshly installed system during the automatic test.
exec > /dev/ttyS0 2>&1
echo "TEST installed-system-up"
sleep 45; echo "TEST login"
sleep 150
set -x
cat /proc/cmdline
{ set +x; } 2> /dev/null
bash "$(dirname "$0")/drivers.sh"
set -x
# What the TPM measured on the way here. The startup file must not be in it.
measured=/sys/kernel/security/tpm0/binary_bios_measurements
ls -l $measured
strings -n 5 $measured | grep -iE 'rmmod|initr|vmlinuz|linux ' | cut -c1-160 | tail -n 12
if strings -n 5 $measured | grep -qE '^(\(.*\))?/.*(initrd|initramfs)[^ ]*$|^Linux initrd'; then echo "TEST tpm-measured-startup-file"; fi
cat /boot/grub2/custom.cfg
# What the signed startup menu can do by itself. A picture and our logo need all of these.
for part in gfxmenu gfxterm gfxterm_background font png jpeg progress; do
    find /boot/efi/EFI -iname 'grubx64.efi' -exec sh -c 'strings -n 3 "$1" | grep -qx "$2" && echo "GRUB has $2: $1" || echo "GRUB lacks $2: $1"' _ {} "$part" \;
done
grep -n 'custom.cfg\|load_video' /boot/grub2/grub.cfg
timedatectl show -p Timezone
cat /etc/adjtime
grep -rn '^Opacity=' /usr/share/konsole | head
head -8 /etc/os-release
bootc status --format=json | jq -c '.status.booted.image.image, .status.booted.image.version'
getenforce
systemd-analyze
systemd-analyze blame --no-pager | grep -v "\.device$" | head -25
systemd-analyze critical-chain --no-pager graphical.target plasmalogin.service | head -40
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
# New in 0.6
find /usr/share/switchkit/welcome/apps -name '*.png' | wc -l
udevadm info --export-db | grep -A40 'ID_FS_LABEL=bazzite_xboot' | grep UDISKS_IGNORE
/usr/libexec/switchkit/privacy-check --lines
grep -h -A2 'lockdown\|systemmonitor' /var/home/tester/.config/kglobalshortcutsrc
grep -n arrangement /var/home/tester/.config/plasma-org.kde.plasma.desktop-appletsrc
busctl call org.fedoraproject.FirewallD1 /org/fedoraproject/FirewallD1 org.fedoraproject.FirewallD1 getDefaultZone
# Our windows, as the person who is signed in. Before Lockdown locks the screen.
tester() { runuser -u tester -- env XDG_RUNTIME_DIR=/run/user/1000 DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus systemd-run --quiet --user --collect "$@"; }
tester switchkit addresses on
tester /usr/libexec/switchkit/firewall open
sleep 5; tester dolphin; sleep 25
grep -B3 -A6 'fstab/overlay' /var/home/tester/.local/share/user-places.xbel
ls -l /run/user/1000/switchkit-changed
tester switchkit-welcome --page "Your PC"; sleep 25
tester switchkit-welcome --page "Privacy & Security"; sleep 20
tester switchkit-welcome --page Apps; sleep 20
# New in 0.7.3: the first page, Updates and the search's font
tester switchkit-welcome --hello; sleep 20
tester switchkit-welcome --page Updates; sleep 45
tester switchkit-welcome --page Tweaks; sleep 15
# New in 0.7.4: About this PC, the options for updates, and the startup menu's look
tester switchkit-welcome --page "About this PC"; sleep 20
tester switchkit-welcome --page "Update history"; sleep 15
tester switchkit-welcome --page Streaming; sleep 15
runuser -u tester -- /usr/libexec/switchkit/about
/usr/libexec/switchkit/updates history
for way in pause resume off on; do systemctl start "switchkit-updates-set@$way.service"; echo "updates after $way: $(/usr/libexec/switchkit/updates options)"; done
ls -l /boot/grub2/switchkit-look
grep -A3 'Look: begin' /boot/grub2/custom.cfg
grep -H '^title' /boot/loader/entries/*.conf || true   # our names, without version numbers
find /usr/share/switchkit/welcome/apps -name '*VacuumTube*' -o -name '*PlexHTPC*' -o -name '*JellyfinDesktop*' -o -name '*OpenRGB*'
ls -l /var/home/tester/Desktop
/usr/libexec/switchkit/updates look
/usr/libexec/switchkit/updates apps
/usr/libexec/switchkit/windows faster status
systemctl start switchkit-faster-start-off.service; grep -c 'rmmod tpm' /boot/grub2/custom.cfg
systemctl start switchkit-faster-start-on.service; grep -c 'rmmod tpm' /boot/grub2/custom.cfg
runuser -u tester -- env XDG_RUNTIME_DIR=/run/user/1000 systemctl --user is-active switchkit-update-done.path
fc-match Inter
tester /usr/libexec/switchkit/ask-window io.github.switchkit.Lockdown "Turn the internet back on?" "This PC is still off the network." "Turn it on" "Not yet"; sleep 18
runuser -u tester -- env XDG_RUNTIME_DIR=/run/user/1000 systemctl --user --no-pager --plain list-units 'switchkit*'
/usr/libexec/switchkit/firewall closed
nmcli networking
# KDE locks the screen after 5 minutes without a key, and shortcuts do nothing behind the lock.
loginctl unlock-sessions; sleep 5
echo "TEST press-lockdown"; sleep 40
nmcli networking   # "disabled" means the shortcut works
nmcli networking on
# New in 0.7: Windows on the second drive
lsblk -o NAME,SIZE,FSTYPE,PARTTYPENAME,MODEL
journalctl -b -u switchkit-windows.service --no-pager
grep -n 'grep -vi' /etc/grub.d/30_os-prober
grep -c osprober /boot/grub2/grub.cfg
/usr/libexec/switchkit/windows status   # "menu-only": no line in the firmware yet
efibootmgr --create-only --disk /dev/sda --part 1 --label "Windows Boot Manager" --loader '\EFI\Microsoft\Boot\bootmgfw.efi'
systemctl restart switchkit-windows.service; sleep 20
/usr/libexec/switchkit/windows status   # "menu"
/usr/libexec/switchkit/windows drives
timedatectl show -p LocalRTC -p NTPSynchronized
grep -A20 'Windows: begin' /boot/grub2/custom.cfg
findmnt -no OPTIONS /boot
# The firewall's switch
for way in off on off-stay on; do
    systemctl start "switchkit-firewall-$way.service"
    echo "firewall after $way: $(/usr/libexec/switchkit/firewall status)"
done
# Files, and the logos of websites
cat /run/udev/rules.d/99-switchkit-disk.rules
udisksctl info -b "$(findmnt -no SOURCE /sysroot | cut -d[ -f1)" | grep -E 'HintName|MountPoints'
ls -l /usr/share/switchkit/welcome/sites
df -h / /boot /var/home
flatpak list --columns=application,size
ls -Z /var/lib/flatpak | head -3
cat /var/lib/flatpak/extension/org.mozilla.firefox.systemconfig/x86_64/stable/policies/policies.json
ls -R /var/home/tester/Desktop
ps -eo user,rss,pcpu,args --sort=-rss | grep -E "conky|yafti|plasmashell" | grep -v grep
journalctl -b -p err --no-pager | tail -n 40
# Setting Windows for the next start, and taking it back
systemctl start switchkit-boot-windows.service; efibootmgr | grep BootNext
systemctl start switchkit-stay-here.service; efibootmgr | grep BootNext || echo "windows taken back: yes"
loginctl unlock-sessions; sleep 5
set +x
echo "TEST done"
# The button itself, as the person who is signed in, with windows open. Ends in the
# pretend Windows, which says so and turns the PC off.
echo "TEST button $(date +%T)"
tester /usr/libexec/switchkit/restart-into-windows
sleep 60
echo "TEST button-still-here"; journalctl -b --no-pager -n 60
systemctl poweroff
