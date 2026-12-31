#!/usr/bin/env bash
# Runs as root on the installed system, started without the pretend Windows drive.
# Its line in the startup menu has to go away by itself.
exec > /dev/ttyS0 2>&1
echo "TEST without-the-windows-drive"
(systemctl is-system-running --wait; echo "Second start:"; systemd-analyze; systemd-analyze blame --no-pager | grep -v "\.device$" | head -15) 2>&1 | head -40
for _ in {1..30}; do
    systemctl is-active --quiet switchkit-windows.service || [[ ! -s /run/switchkit/windows ]] || break
    sleep 5
done
sleep 20
journalctl -b -u switchkit-windows.service --no-pager | tail -n 10
/usr/libexec/switchkit/windows status
cat /boot/grub2/custom.cfg
if [[ -s /boot/grub2/custom.cfg ]] && ! grep -q 'Windows: begin' /boot/grub2/custom.cfg; then echo "TEST windows-line-gone"; fi
systemctl poweroff
